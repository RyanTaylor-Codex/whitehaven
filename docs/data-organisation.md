# Data Organisation Plan

## Overview

- Medallion architecture (bronze → silver → gold) on SageMaker
- All data stored as Parquet for PySpark querying
- Multiple users will query this data

## S3 Path Structure

```
s3://<bucket>/whitehaven/
├── bronze/
│   ├── pi-tags/                        # Raw CSVs as-is
│   │   ├── Codex_PI_Tags.csv
│   └── ampla/
│       └── Ampla IQT BWM 1.csv          # excel pages as csv
│
├── silver/
│   ├── pi-tags/                        # Cleaned, stacked, partitioned parquet
│   │   └── date=<YYYY-MM-DD>/
│   │       └── *.parquet
│   ├── metadata/
│   │   └── tags.parquet                # Tag metadata — equipment, plant area, circuit
│   ├── ampla/
│   │   ├── plant-ash/                  # Validated 4h plant ash (BWM 2 vs 6 reconciled)
│   │   │   └── *.parquet
│   │   └── circuit-ash/                # Cleaned 12h circuit ash
│   │       └── *.parquet
│   └── operating-periods/
│       └── periods.parquet             # Flagged: normal / bypass / major delay
│
└── gold/
    ├── ash-prediction/
    │   ├── circuit-ash-training.parquet    # Wide format — one row per 12h reading
    │   └── plant-ash-training.parquet      # Wide format — one row per 4h reading
    ├── kpi-history/
    │   └── kpi-buckets.parquet             # KPI bucket classifications over time (Layer 1 output)
    ├── production-degradations/
    │   └── degradations.parquet            # Detected degradation events — KPI, circuit, bucket, time window
    ├── equipment-issues/
    │   └── issues.parquet                  # Attributed equipment issues linked to degradation events
    └── recommendation-evidence/
        └── evidence.parquet                # Historical set point changes cross-referenced with KPI recovery
```

## Layer Definitions

### Bronze (raw, untouched)

- **PI tags**: original CSVs stored as-is
- **Ampla**: original Excel file stored as-is
- No transformation — this is the immutable source of truth

### Silver (cleaned, queryable)

- **PI tags**:
  - All CSVs stacked into a single dataset
  - Schema: `tag (string), timestamp (timestamp, UTC), value (double), equipment_group (string)`
  - All values cast to double — booleans mapped to 0.0/1.0, ints to float
  - Tags that fail numeric conversion logged and investigated
  - Tag names shortened — strip `BMABWM.PLC.BW_` prefix (e.g. `CCE103ME1C01_HH01`)
  - Timestamps converted from QLD time (AEST, UTC+10) to UTC for storage
    - Enables future ingestion of NSW data which has daylight savings (AEDT)
    - All downstream queries and aggregations operate on UTC
  - Duplicates and nulls removed
  - **Partitioned by date** (`date=YYYY-MM-DD`) — primary partition for time-series queries and frontend display
  - Queryable by frontend to display time-series data for any tag/date range
- **Tag metadata** (`silver/metadata/tags.parquet`):
  - One row per PI tag
  - Schema: `tag (string), equipment_group (string), tag_suffix (string), data_type_original (string), description (string), plant_area (string), circuit (string)`
  - Describes what each tag measures, which equipment it belongs to, and where it sits in the plant
  - Used for tag discovery, filtering, and joining context into queries
- **Ampla**:
  - BWM 2 vs 6 validated and reconciled into single `plant-ash` table
  - Circuit ash cleaned into `circuit-ash` table
  - Feed ash column preserved for carry-forward use
- **Operating periods**:
  - Bypass and major delay periods identified and flagged
  - Used as a filter in gold dataset construction

### Gold (model-ready and ML outputs)

#### Ash Prediction (Layer 1 input)
- **One row per Ampla reading, one column per PI tag**
- Features: mean value of each PI tag over 30 minutes before the reading timestamp
- Target: ash value from that reading
- Additional features: last known feed ash (carry-forward)
- Filtered: bypass / major delay periods excluded
- Separate tables for circuit ash (12h) and plant ash (4h)

#### KPI History (Layer 1 output)
- One row per KPI evaluation window per circuit/plant
- Schema: `kpi_id, circuit, timestamp, value, bucket, target`
- Used for trend display and as input to degradation detection

#### Production Degradations (Layer 1 → Layer 2)
- One row per detected degradation event
- Schema: `degradation_id, kpi_id, circuit, bucket, value, target, start_time, end_time, status`
- A degradation is created when a KPI drops to Below Average or worse
- Consumed by Layer 2 (issue attribution) to trigger equipment analysis

#### Equipment Issues (Layer 2 → Layer 3)
- One row per attributed equipment issue
- Schema: `issue_id, degradation_id, equipment_id, equipment_group, circuit, anomalous_tags (array), confidence, start_time, end_time, status`
- Links back to the parent production degradation
- Multiple issues can be linked to a single degradation
- Consumed by Layer 3 (recommendations)

#### Recommendation Evidence (Layer 3 training)
- Historical record of set point changes that correlated with KPI recovery
- Schema: `evidence_id, issue_pattern, equipment_group, tag_changed, delta, kpi_recovered, kpi_improvement, time_to_recovery, observed_at`
- Built from resolved event history — grows over time as more degradations are resolved
- Used to rank and generate new recommendations

## Equipment Group Partitioning

- Parsed from PI tag name: `BMABWM.PLC.BW_<GROUP>_<suffix>`
- Examples:
  - `BMABWM.PLC.BW_CPU001_RN01` → `CPU001`
  - `BMABWM.PLC.BW_CFI002FSV01_OP02` → `CFI002`
  - `BMABWM.PLC.BW_CFC006LC01_SP01` → `CFC006`
- Full mapping to be documented in `docs/pi-tags.md`

## Processing Pipeline

```
1. Bronze ingestion
   ├── Stack all CSVs, parse equipment group, write partitioned parquet
   └── Export Ampla sheets to parquet

2. Silver cleaning
   ├── Cast types, normalise timestamps, deduplicate PI tags
   ├── Validate BWM 2 vs 6, produce reconciled Ampla tables
   └── Identify bypass / delay periods

3. Gold — ash prediction datasets
   ├── For each Ampla reading: aggregate PI tags (30-min mean)
   ├── Join feed ash carry-forward
   ├── Filter out non-normal operating periods
   └── Write circuit-ash-training and plant-ash-training

4. Gold — KPI history and degradation detection (Layer 1)
   ├── Calculate KPI values from silver layer at regular intervals
   ├── Classify each value into a bucket
   ├── Write kpi-buckets
   └── Detect Below Average or worse → write production-degradations

5. Gold — equipment issue attribution (Layer 2)
   ├── For each active degradation: analyse equipment tag behaviour
   ├── Compare degradation period vs normal baseline
   ├── Score and rank equipment by anomaly severity
   └── Write equipment-issues linked to degradation_id

6. Gold — recommendation evidence (Layer 3)
   ├── For each resolved degradation: identify set point changes in recovery window
   ├── Cross-reference with KPI improvement
   └── Append to recommendation-evidence
```

## Open Items

- [ ] Confirm S3 bucket name and access
- [ ] Define equipment group parsing rules (edge cases in tag naming)
- [ ] Determine how bypass / major delay is identified in the data
- [ ] Confirm Ampla sheet names for circuit-level data (MWM 2 / 6?)
- [ ] Decide if silver needs a wide-format PI tag table for exploration
- [ ] Define KPI evaluation cadence for Layer 1 (every 30s? every 5 min?)
- [ ] Define normal baseline window for Layer 2 anomaly comparison
