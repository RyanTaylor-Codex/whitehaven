# Parquet Partitioning Strategy

## Overview

Convert ~6,700 PI tag CSV files (150-200GB) into partitioned Parquet on S3 for efficient querying via Athena.

## Why Parquet?

- Columnar format — Athena only reads the columns you need
- Compression — CSV to Parquet typically gives 5-10x reduction (150-200GB → ~15-30GB)
- Row group statistics — Athena can skip irrelevant row groups without scanning

## Partition Design

### Target file size: 128MB – 1GB

| Too small (<128MB) | Too large (>1GB) |
|---------------------|-------------------|
| S3 LIST overhead per file | Less parallelism for Athena |
| Per-file metadata overhead | Queries scan more data than needed |
| Thousands of tiny files kill performance | Higher cost per query ($5/TB scanned) |

### Chosen scheme: `month` + `equip_group`

```
s3://bucket/parquet/
  month=2025-07/
    equip_group=CPP-Sizing/
      data.parquet
    equip_group=CPP-Flotation/
      data.parquet
    ...
  month=2025-08/
    ...
```

6 months × 9 equipment groups = **54 partitions**, estimated **280MB–750MB each**.

## Equipment Groups

Tags are assigned to groups based on `plant_area` and `equip_type` from the tag database.

### CPP (plant_area = C) — ~3,460 tags

The coal prep plant contains the majority of tags, so it's split into process-based groups:

| Group | Equip Types | Description | Tags |
|-------|------------|-------------|------|
| CPP-Sizing | SC, SU, SB, SL, FE | Screens, sumps, bins, sluices, feeders | ~897 |
| CPP-Flotation | FC, FI, FA | Flotation cells, instrumentation, agitators | ~504 |
| CPP-Dewatering | CE, VP, FP, TH, TK | Centrifuges, vacuum pumps, filter press, thickeners, tanks | ~659 |
| CPP-Pumps | PU | All CPP pumps | 380 |
| CPP-APC | APC | Advanced process control tags | 285 |
| CPP-Other | CO, MS, CY, BN, AR, BX, MC, DB, SEQ tags, etc. | Conveyors, mag sep, cyclones, analysers, sequences | ~735 |

### Non-CPP plant areas

| Group | Plant Area | Equip Types | Description | Tags |
|-------|-----------|------------|-------------|------|
| ROM | R | CR, BN, CV, CS | Crushers, bins, conveyors, screens | 424 |
| Product | P | CV, ST, MC, MG | Product conveyors, stacker, power | 384 |
| Misc | D, F, L | All | Dust suppression, misc | 33 |

## Group Assignment Logic

```
if plant_area == 'R' → ROM
if plant_area == 'P' → Product
if plant_area in ('D', 'F', 'L') → Misc
if plant_area == 'C':
    if equip_type in (SC, SU, SB, SL, FE) → CPP-Sizing
    if equip_type in (FC, FI, FA) → CPP-Flotation
    if equip_type in (CE, VP, FP, TH, TK) → CPP-Dewatering
    if equip_type == 'PU' → CPP-Pumps
    if equip_type == 'APC' → CPP-APC
    else → CPP-Other
```

## Parquet File Contents

Each Parquet file contains only three data columns, plus two partition columns in the directory structure:

| Column | Type | Source | Purpose |
|--------|------|--------|---------|
| timestamp | TIMESTAMP | CSV `Timestamp`, converted to UTC | Time axis for queries |
| short_tag | STRING | Parsed from `PIPoint` (prefix stripped) | Human-readable tag identifier, e.g. `CCY101PT01_PV01` |
| value | DOUBLE | CSV `Value`, cleaned at ingestion | The sensor reading (see value cleaning below) |
| month | STRING (partition) | Derived from timestamp | Partition key, e.g. `2025-03` |
| equip_group | STRING (partition) | Derived from tag name | Partition key, e.g. `CPP-Sizing` |

### Value cleaning

All values are stored as float64 (DOUBLE). Cleaning is applied at ingestion:

- **Numeric strings** (e.g. `"101.3"`, `"-0.5"`) → parsed as float
- **Boolean PI states** (e.g. `Running`/`Stopped`, `On`/`Off`, `Auto`/`Manual`, `True`/`False`, `Open`/`Closed`, `Active`/`Inactive`, `Enabled`/`Disabled`) → mapped to `1.0`/`0.0`
- **PI error strings** (e.g. `Bad`, `I/O Timeout`, `Calc Failed`, `No Data`, `Digital State`) → `NaN`

This means downstream queries never need to cast or handle string values — everything is already numeric.

### Design decisions

- **Minimal columns**: Only `timestamp`, `short_tag`, and `value` are stored in the data files. Metadata like `equip_type`, `equipment_id`, `device`, `signal_type` etc. can all be re-derived from `short_tag` at query time using the tag naming convention (see AGENTS.md). This keeps the Parquet files lean and avoids redundant data.
- **No `tags.db` dependency**: The conversion notebook parses tag metadata (plant_area, equip_type, etc.) from the tag name using regex, purely to compute `equip_group` for partitioning. The database is not required.
- **Long (tall) format, not wide**: Each row is one (timestamp, tag, value) observation. This is the standard for time-series in Parquet. Parquet's columnar storage and predicate pushdown make single-tag queries over large time ranges fast without needing to pivot into wide format. Wide format (one column per tag) was rejected because: 6,700 columns is unwieldy, tags sample at different rates requiring resampling, and adding new tags would require rewriting the dataset.
- **Timestamps in UTC**: Source CSVs are in AEST (Australia/Brisbane, UTC+10, no daylight saving). Timestamps are converted to UTC during ingestion for consistency. Brisbane was chosen over a fixed +10 offset because it's semantically correct and handles any future timezone edge cases.

### Conversion notebook

`notebooks/sagemaker_csv_to_parquet_glue.ipynb` — runs on a SageMaker Glue PySpark kernel. PySpark was chosen over plain Python/pandas because it parallelises CSV reads and Parquet writes across the cluster, and Spark's native `partitionBy` replaces manual groupby loops.

## Athena Query Examples

Since metadata columns are no longer embedded, filter using `short_tag` patterns:

```sql
-- All pump pressures in CPP for January 2025
-- (short_tag like 'CPU%PT%' = CPP pumps with pressure transmitters)
SELECT short_tag, timestamp, value
FROM parquet_table
WHERE month = '2025-01'
  AND equip_group = 'CPP-Pumps'
  AND short_tag LIKE 'CPU%PT%'
  AND short_tag LIKE '%\_PV%' ESCAPE '\';

-- Centrifuge faults across all months
SELECT short_tag, timestamp
FROM parquet_table
WHERE equip_group = 'CPP-Dewatering'
  AND short_tag LIKE 'CCE%'
  AND short_tag LIKE '%\_FL%' ESCAPE '\';

-- ROM crusher motor currents for a specific week
SELECT short_tag, timestamp, value
FROM parquet_table
WHERE month = '2025-03'
  AND equip_group = 'ROM'
  AND short_tag LIKE 'RCR%C0%\_PV%' ESCAPE '\'
  AND timestamp BETWEEN TIMESTAMP '2025-03-10' AND TIMESTAMP '2025-03-17';

-- Single tag over a long period
SELECT timestamp, value
FROM parquet_table
WHERE short_tag = 'CCY101PT01_PV01'
  AND month BETWEEN '2025-01' AND '2025-12';
```

## Alternatives Considered

| Strategy | Partitions | File Size | Verdict |
|----------|-----------|-----------|---------|
| Date only (daily) | 180 | 80-170MB | ✅ OK but no equipment filtering |
| Date + equipment_id | 54-90K | <1MB | ❌ Way too granular |
| Date + equip_type | ~2,700 | 6-11MB | ⚠️ Too small |
| Week + plant_area | 156 | 100-200MB | ✅ Good but CPP is 4x larger |
| **Month + equip_group** | **54** | **280-750MB** | **✅ Best balance** |

Month + plant_area alone was rejected because CPP contains ~80% of all tags, creating very lopsided partition sizes.
