# SQLite Tag Index — Build Plan

## Goal

Local SQLite database an AI agent can query to find PI tags by plant area, equipment type, stream, device, signal type, etc. Two scripts: one to create the DB, one to ingest tags from a folder.

## Scripts

```
whitehaven/
├── scripts/
│   ├── create_tag_db.py      # Creates tags.db with schema + lookup tables
│   └── ingest_tags.py        # Parses CSV filenames from a given folder, inserts into tags.db
└── tags.db                   # Output
```

### Usage

```bash
# Step 1 — create the database (run once)
python scripts/create_tag_db.py

# Step 2 — ingest folders one at a time (run per folder, re-runnable)
python scripts/ingest_tags.py data/
python scripts/ingest_tags.py 1000-2001/
python scripts/ingest_tags.py some-future-batch/
```

`ingest_tags.py` uses `INSERT OR IGNORE` so re-running against the same folder is safe — no duplicates.

---

## Schema

### `tags` table — one row per CSV file

```sql
CREATE TABLE IF NOT EXISTS tags (
    tag_name        TEXT PRIMARY KEY,   -- BMABWM.PLC.BW_CCY101PT01_PV01
    short_tag       TEXT NOT NULL,      -- CCY101PT01_PV01
    plant_area      TEXT,               -- C
    plant_area_desc TEXT,               -- Coal Preparation Plant
    equip_type      TEXT,               -- CY
    equip_type_desc TEXT,               -- Classifying Cyclones
    area_number     TEXT,               -- 101
    equipment_id    TEXT,               -- CCY101
    stream          TEXT,               -- 1
    stream_desc     TEXT,               -- Raw coal — Product
    module          TEXT,               -- Module 1
    device          TEXT,               -- PT01
    device_desc     TEXT,               -- Pressure Transmitter 1
    signal_type     TEXT,               -- PV
    signal_desc     TEXT,               -- Process Variable
    instance        TEXT,               -- 01
    unit_hint       TEXT,               -- kPa
    csv_path        TEXT NOT NULL,      -- data/BMABWM.PLC.BW_CCY101PT01_PV01.csv maybe remove?
    source_folder   TEXT NOT NULL       -- data maybe remove?
);

CREATE INDEX IF NOT EXISTS idx_plant_area ON tags(plant_area);
CREATE INDEX IF NOT EXISTS idx_equip_type ON tags(equip_type);
CREATE INDEX IF NOT EXISTS idx_equipment_id ON tags(equipment_id);
CREATE INDEX IF NOT EXISTS idx_area_number ON tags(area_number);
CREATE INDEX IF NOT EXISTS idx_stream ON tags(stream);
CREATE INDEX IF NOT EXISTS idx_module ON tags(module);
CREATE INDEX IF NOT EXISTS idx_signal_type ON tags(signal_type);
CREATE INDEX IF NOT EXISTS idx_device ON tags(device);
```

### `unclassified` table — tags the parser couldn't confidently parse

```sql
CREATE TABLE IF NOT EXISTS unclassified (
    tag_name      TEXT PRIMARY KEY,   -- BMABWM.PLC.BW_SOMETAG_XY01
    short_tag     TEXT NOT NULL,      -- SOMETAG_XY01
    reason        TEXT,               -- why parsing failed
    csv_path      TEXT NOT NULL,
    source_folder TEXT NOT NULL
);
```

Tags land here instead of `tags` when the parser can't extract a valid structure. Review with:

```sql
-- What's failing and how often?
SELECT reason, COUNT(*) FROM unclassified GROUP BY reason;

-- Look at examples for a specific failure
SELECT short_tag, reason FROM unclassified WHERE reason = 'unknown_plant_area';
```

#### Reason codes

| Reason | Meaning |
|--------|---------|
| `unknown_plant_area` | First char not in R/C/P/T/W/D |
| `no_area_number` | Expected 3 digits after equip_type, didn't find them |
| `no_signal_split` | No `_` found to split device from signal |
| `parse_error` | Catch-all for anything else unexpected |

#### Iteration workflow

1. Run ingest
2. Query `unclassified` to see what's failing
3. Add/adjust parsing rules to handle the new patterns
4. Re-run ingest — fixed tags now land in `tags` (old `unclassified` rows remain until cleaned up)
5. Optionally: `DELETE FROM unclassified WHERE tag_name IN (SELECT tag_name FROM tags)` to tidy up

---

## Parsing Rules

All rules derived from:
1. **PI Tag Reference Guide** (5,000-tag decode guide)
2. **QM44303 Tag Naming Convention** (Blackwater Mine CHPP specification)

### Rule 1 — Strip prefix

Remove `BMABWM.PLC.BW_` to get the short tag.

### Rule 2 — Classify tag family

Detect in this order:

| Family | Detection | Examples |
|--------|-----------|----------|
| **APC** | Starts with `APC_` | `APC_CC05_CPV01`, `APC_DMC_PRD_YLD_PV01` |
| **Sequence/Control** | Matches a known sequence keyword | `PLANTSEQ_ST01`, `Coal_SEL02`, `CHPPWSTNKLC_PV01` |
| **Standard** | Everything else | `CCY101PT01_PV01`, `CPU020_MPR_FL01`, `RCV101_PW01` |

#### Sequence/Control keywords

```
PLANTSEQ, PLANTAIRSEQ, PLANTWATERSEQ, PLANTYIELD,
FLOTSEQ, FLOCSEQ, CTSEQ, PFSEQ,
CSRRECSEQ, CSRFEEDSEQ, CSRCOALCHG,
FILTDF, Coal, CHPPWSTNKLC,
CCM1SEQ, CCM2SEQ, FCM1SEQ, FCM2SEQ, MFM1SEQ, MFM2SEQ
```

### Rule 3 — Parse APC tags

Pattern: `APC_<CONTROLLER>_<SIGNAL><INSTANCE>`

Signal is always the final `_`-delimited segment. Everything between `APC_` and the final segment is the controller ID.

```
APC_CC05_CPV01       → equipment_id=APC_CC05,      signal=CPV, instance=01
APC_AR01_02_FSP01    → equipment_id=APC_AR01_02,   signal=FSP, instance=01
APC_DMC_PRD_YLD_PV01 → equipment_id=APC_DMC_PRD_YLD, signal=PV, instance=01
```

Fields:
- `plant_area` = `C`
- `equip_type` = `APC`
- `area_number`, `stream`, `module` = NULL

### Rule 4 — Parse Sequence/Control tags

Pattern: `<KEYWORD>_<SIGNAL><INSTANCE>`

```
PLANTSEQ_ST01     → equipment_id=PLANTSEQ, signal=ST, instance=01
Coal_SEL02        → equipment_id=Coal, signal=SEL, instance=02
CCM1SEQ_PV01      → equipment_id=CCM1SEQ, signal=PV, instance=01
```

Fields:
- `plant_area` = `C` (default)
- `equip_type` = keyword
- `area_number`, `stream`, `module` = NULL

### Rule 5 — Parse standard tags

Per QM44303, the equipment number is 6 characters structured as:

```
C  CY  101
│  │   │
│  │   └── Area number (3 digits — stream digit + unit)
│  └────── Equipment type (2+ chars within that plant area)
└───────── Plant area code (1 char: R/C/P/T/W)
```

**Step 5a — Extract plant area**: First character of the short tag.

```
CCY101PT01_PV01  → plant_area = C
RCV101_PW01      → plant_area = R
PCV401WT01_PV01  → plant_area = P
```

**Step 5b — Extract equip_type**: Remaining alpha characters after plant area, before digits start.

```
CCY101...  → equip_type = CY
CPU003...  → equip_type = PU
RCV101...  → equip_type = CV
PCV401...  → equip_type = CV
CFP001...  → equip_type = FP
CSU001...  → equip_type = SU
```

**Step 5c — Extract area_number**: Next 3 digits after equip_type.

```
CCY101PT01_PV01  → area_number = 101
CPU003DT01_PV01  → area_number = 003
PCV401WT01_PV01  → area_number = 401
```

**Step 5d — equipment_id**: `plant_area` + `equip_type` + `area_number`.

```
CCY101, CPU003, PCV401, RCV101
```

**Step 5e — Remainder after equipment_id**: Split into device + signal.

The tag structure per QM44303 is: `<equipment_id><device>_<signal>` or `<equipment_id>_<device>_<signal>`.

The signal is always the final `_`-delimited segment. The device is everything between equipment_id and the last `_`.

```
CCY101PT01_PV01       → device=PT01,    signal_raw=PV01
CPU020_MPR_FL01       → device=MPR,     signal_raw=FL01
CPU020_AU01           → device=NULL,    signal_raw=AU01
CFP001AGT001_PV02     → device=AGT001,  signal_raw=PV02
CSU001FIT01TOT_PV01   → device=FIT01TOT, signal_raw=PV01
CFI001_VSD_FL02       → device=VSD,     signal_raw=FL02
```

**Step 5f — Split signal_raw**: Trailing digits = instance, leading alpha = signal_type.

```
PV01  → signal_type=PV,  instance=01
FL02  → signal_type=FL,  instance=02
CAS01 → signal_type=CAS, instance=01
```

### Rule 6 — Stream from area number

First digit of area_number (per QM44303):

| First digit | Stream | Description |
|------------|--------|-------------|
| 0 | 0 | Common |
| 1 | 1 | Raw coal — Product |
| 2 | 2 | Raw coal — Bypass |
| 3 | 3 | Product Stockpile stacking and CPP feed |
| 4 | 4 | Product conveyor out to product area |
| 5 | 5 | Bypass conveyor out to product area |
| 6 | 6 | Train loadout feed conveyor |
| 7 | 7 | CPP Rejects |

### Rule 7 — Module from area number

| Area range | Module |
|-----------|--------|
| 001–010 | Common |
| 011–099 | Extended Common |
| 100–199 | Module 1 |
| 200–299 | Module 2 |
| 300–399 | Product Stockpile |
| 400–499 | Product Conveyor |
| 500–599 | Secondary Product / Bypass |
| 600–699 | Train Loadout |
| 700–799 | CPP Rejects |

---

## Lookup Tables (inline in scripts)

### Plant area descriptions

| Code | Description |
|------|-------------|
| R | ROM and Raw Coal Handling System |
| C | Coal Preparation Plant |
| P | Product Handling and Stacking |
| T | Product Reclaim and Train Loadout |
| W | Waste Disposal (Rejects and Tailings) |

### Equipment type descriptions

| plant_area | equip_type | Description |
|-----------|-----------|-------------|
| R | CR | ROM Crushers |
| R | CV | ROM Conveyors |
| R | BN | ROM Bins |
| R | CS | ROM Coal Screens |
| R | ST | Reclaimer |
| C | PU | CPP Pumps |
| C | CE | Centrifuges |
| C | FC | Flotation Circuit |
| C | FI | Flotation Instrumentation |
| C | CO | CPP Conveyors |
| C | FE | Feeder |
| C | VP | Vacuum Pumps |
| C | MS | Magnetic Separator |
| C | FP | Filter Press |
| C | MC | Medium Circuit (DMC) |
| C | CY | Classifying Cyclones |
| C | FA | Feed Agitators |
| C | BX | Box (bypass valves) |
| C | AR | Online Analysers |
| C | BN | Bins/Hoppers |
| C | CM | Circuit Mode |
| C | DB | Distribution Board |
| C | SU | Sizing Sumps |
| C | SC | Sizing Screens |
| C | SB | Sizing Bins |
| C | SL | Sizing Sluice/Valves |
| C | SA | Size Analysers |
| C | TH | Thickeners |
| C | TK | Tanks |
| C | UP | Utility Pumps |
| P | CV | Product Conveyors |
| P | ST | Stacker |
| P | MC | Power Main Circuit |
| P | MG | Power Main Generator |
| D | SU | Dust Suppression |

### Device descriptions

| Code pattern | Description | Typical unit |
|-------------|-------------|-------------|
| ME1–ME4 | Motor 1–4 | |
| C01, C02 | Current channel 1, 2 | A |
| ACB | Air Circuit Breaker | |
| MPR | Motor Protection Relay | |
| VSD | Variable Speed Drive | |
| SEQ | Sequence controller | |
| SH | Shuttle Head | |
| BRK | Brake | |
| MM01, MM02 | Moisture Meter 1, 2 | |
| FSV01+ | Flow Switching Valve | |
| FCV01+ | Flow Control Valve | |
| SV01+ | Solenoid Valve | |
| SOV01–SOV05 | Solenoid Operated Valve | |
| SCV01 | Sample Cut Valve | |
| PT01+ | Pressure Transmitter | kPa |
| LT01–LT06 | Level Transmitter | % |
| DT01 | Density Transmitter | SG |
| TT01–TT08 | Temperature Transmitter | °C |
| WT01, WT02 | Weight Transmitter | TPH, T |
| PDT01 | Pressure Differential Transmitter | kPa |
| WC01 | Weightometer / Conveyor scale | T |
| TOT, TOT1, TOT2 | Totaliser | T, m3 |
| FIT01 | Flow Indicating Transmitter | m3/hr |
| QI01, QV01 | Quality Indicator / Variable | % |
| KC01 | Settling Time Controller | sec |
| YT01 | Vibration Transmitter | % |
| FC01 | Flow Controller | m3/hr |
| PC01 | Pressure Controller | kPa |
| LC01, LCL01 | Level Controller | % |
| DC01 | Density Controller | SG |
| AGT001 | Agitator | |
| FAN001 | Fan | |
| FDR001 | Feeder | |
| FLT001 | Filter element | |
| VIB001 | Vibrator | |
| BC01 | Blocked Chute | |
| BCS01 | Blocked Chute Switch | |
| BD01–BD03 | Belt Drift | |
| BR01 | Belt Rip | |
| BRS01 | Belt Rip Switch | |

### Signal type descriptions

#### Process Values & Control (analogue mnemonics from QM44303)

| Code | Description |
|------|-------------|
| PV | Process Variable |
| OP | Output (controller output 0–100%) |
| SP | Setpoint |
| CAS | Cascade control mode |
| sPV | String Process Variable |
| MV | Manipulated Variable |
| KP | Proportional Gain |
| TI | Integral Gain |
| TD | Derivative Gain |
| UR | Upper Range |
| LR | Lower Range |
| CA | Cascade mode |

#### Alarm Setpoints (analogue mnemonics from QM44303)

| Code | Description |
|------|-------------|
| HH | High-High Alarm setpoint |
| H | High Alarm setpoint |
| L | Low Alarm setpoint |
| LL | Low-Low Alarm setpoint |
| HHA | High-High Alarm status |
| HA | High Alarm status |
| LA | Low Alarm status |
| LLA | Low-Low Alarm status |

#### Drive & Valve (from QM44303 §1.1.1)

| Code | Description |
|------|-------------|
| AU | Automatic |
| BC | Blocked Chute |
| BD | Belt Drift |
| BF | Blocked Filter |
| BR | Belt Ripped Detector |
| BY | Bypass or Override |
| C | Command Output |
| CB | Circuit Breaker |
| CL | Closed |
| ELR | Earth Leakage Relay |
| ES | E/Stop |
| ESR | E/Stop Relay |
| FC | Fluid Coupling |
| FL | Fault |
| FTR | Fail to Run |
| FTS | Fail to Stop |
| HR | Hours |
| IL | Interlock |
| IS | Main Isolator |
| LI | Local Isolator |
| LP | Lamp/Indication |
| MC | Main Contactor |
| MD | Metal Detected |
| OP | Open |
| PB | Pushbutton |
| PU | Pulse |
| PW | Pull Wire Switch |
| R | Remote |
| RT | Reset |
| RN | Running |
| SA | Control Supply |
| SE | Speed |
| SI | Siren |
| ST | Start |
| STP | Stop |
| SV | Solenoid Valve |
| THR | Thermistor |
| TOL | Thermal Overload |
| TU | Take Up Tower Limit |
| US | Underspeed |

#### MPR sub-signals (from QM44303 §1.1.2)

| Code | Description |
|------|-------------|
| GF | Ground Fault |
| CF | Internal/Communications Fault |
| MJ | Motor Jammed |
| MT | Magnetic Fault |
| PH | Phase Balance Fault |
| SC | Short Circuit Fault |
| SH | Shunt Fault |
| SD | Start Duration |
| TOL02 | Thermal Overload |
| UL | Under Load Fault |

#### VSD sub-signals (from QM44303 §1.1.3)

| Code | Description |
|------|-------------|
| ASP | At Setpoint |
| COM | Communications Fault |
| EL | Earth Leakage Fault |
| HLY | Healthy |
| OC | Over Current Fault |
| OF | Over Frequency Fault |
| OT | Drive Over Temperature |
| OV | DC Link Over Voltage |
| MPL | Motor Phase Loss |
| MST | Motor Stalled |
| RN02 | VSD Running |
| SC02 | Short Circuit Fault |
| SPL | Supply Phase Loss |
| THR02 | Thermistor Fault |
| TM | Time |
| TR02 | Trip |
| UL02 | Under Load Fault |

#### APC-specific signals (from reference guide)

| Code | Description |
|------|-------------|
| FSP | Feed Setpoint |
| CPV | Controlled Process Variable |
| CLL | Control Lower Limit |
| CUL | Control Upper Limit |
| FCPV | Filtered Controlled PV |
| FPG | Filter Process Gain |
| FPV | Feed Process Variable |
| NCLL | Normalised Control Lower Limit |
| NCPV | Normalised Controlled PV |
| NCUL | Normalised Control Upper Limit |
| ENB | Enable |
| SEL | Select |

#### Sequence signals (from QM44303 §1.1.5)

| Code | Description |
|------|-------------|
| ABT | Sequence Abort |
| SEL | Selection |
| HLD | Sequence Hold |
| ST | Sequence Start |
| STP | Sequence Stop |
| STA | Sequence Status |
| SD | Sequence Step Description |
| AL | Sequence Alarm |

#### Field device signals (from QM44303 §1.1.8)

| Code | Description |
|------|-------------|
| FS | Flow Switch |
| LS | Limit Switch |
| PS | Pressure Switch |
| TS | Temperature Switch |
| VS | Vibration Switch |
| ZS | Position Switch |
| PSA | Sampler |

### Unit hint inference

| equip_type | Device pattern | Signal | Unit |
|-----------|---------------|--------|------|
| PU, CE, FC, FE, MS, MC, SC, CR, VP, FA, TH, CV | C01, C02 | PV | A |
| PU | DT* | PV | SG |
| PU, FC, SU, CO | FIT*, FC* | PV | m3/hr |
| FC, FI, CY, AR, SB, TH | PT* | PV | kPa |
| FE, CV (product) | WT* | PV | TPH |
| FE, CV (product/ROM) | TOT* | PV | T |
| SU | *TOT | PV | m3 |
| CV (product), PU | TT* | PV | °C |
| SA | (general) | PV | % |
| TH | KC* | PV | sec |
| BN (ROM) | (general) | PV | Min |
| Any | — | FL, AU, RN, CL, SEL, ENB | — (digital) |

---

## Example Queries

```sql
-- "get me all cyclone 401 tags"
SELECT short_tag, device_desc, signal_type, signal_desc, unit_hint
FROM tags WHERE equip_type = 'CY' AND area_number LIKE '4%';

-- "all centrifuge motor currents in Module 2"
SELECT short_tag, device, signal_desc, unit_hint
FROM tags WHERE equip_type = 'CE' AND module = 'Module 2'
  AND device LIKE 'ME%' AND device LIKE '%C0%' AND signal_type = 'PV';

-- "show me pump 003"
SELECT short_tag, device_desc, signal_type, signal_desc
FROM tags WHERE equipment_id = 'CPU003';

-- "all high-high alarms on flotation"
SELECT short_tag, equipment_id, device_desc
FROM tags WHERE equip_type IN ('FC', 'FI') AND signal_type = 'HH';

-- "what's running on stream 1?"
SELECT short_tag, equip_type_desc, equipment_id
FROM tags WHERE stream = '1' AND signal_type = 'RN';

-- "all ROM equipment"
SELECT DISTINCT equipment_id, equip_type_desc
FROM tags WHERE plant_area = 'R';

-- "how many tags per folder?"
SELECT source_folder, COUNT(*) FROM tags GROUP BY source_folder;
```

---

## Agent Reference File

Create `agents.md` (or `.kiro/agents/tag-lookup.md`) that an AI agent reads to understand how to query the database. This file should contain:

### Contents

1. **Database location** — `tags.db` at project root, SQLite
2. **Table schema** — column names, types, and what each column means in plain English
3. **How tags are structured** — the `plant_area` → `equip_type` → `area_number` → `device` → `signal_type` breakdown, with 2–3 worked examples showing how a human question maps to column values
4. **Vocabulary mapping** — a lookup table the agent uses to translate natural language to column filters:

   | User says | Column | Value |
   |-----------|--------|-------|
   | cyclone, cyclones | equip_type | CY |
   | pump, pumps | equip_type | PU |
   | centrifuge, centrifuges | equip_type | CE |
   | flotation | equip_type | FC or FI |
   | conveyor, conveyors | equip_type | CV (check plant_area for ROM vs Product vs CPP) |
   | crusher, crushers | equip_type | CR |
   | screen, screens | equip_type | SC |
   | thickener | equip_type | TH |
   | bin, bins, hopper | equip_type | BN |
   | sump, sumps | equip_type | SU |
   | tank, tanks | equip_type | TK |
   | filter press | equip_type | FP |
   | magnetic separator | equip_type | MS |
   | vacuum pump | equip_type | VP |
   | agitator | equip_type | FA |
   | APC, advanced process control | equip_type | APC |
   | ROM, raw coal | plant_area | R |
   | CPP, wash plant, coal prep | plant_area | C |
   | product | plant_area | P |
   | module 1, mod 1 | module | Module 1 |
   | module 2, mod 2 | module | Module 2 |
   | common | module | Common |
   | stream 1, stream 2, etc. | stream | 1, 2, etc. |
   | motor current, amps | device | LIKE '%C0%' with signal_type PV |
   | temperature | device | LIKE 'TT%' |
   | pressure | device | LIKE 'PT%' |
   | density | device | LIKE 'DT%' |
   | level | device | LIKE 'LT%' |
   | flow | device | LIKE 'FIT%' or LIKE 'FC%' |
   | weight, tonnage | device | LIKE 'WT%' |
   | running, is it on | signal_type | RN |
   | fault, faults | signal_type | FL |
   | alarm, alarms | signal_type | HH, LL, H, or L |
   | setpoint | signal_type | SP |
   | actual value, reading | signal_type | PV |
   | auto/manual | signal_type | AU |

5. **Query patterns** — 5–6 template queries the agent should use:

   ```sql
   -- Find tags for a specific piece of equipment
   SELECT short_tag, device_desc, signal_type, signal_desc, unit_hint
   FROM tags WHERE equipment_id = ?;

   -- Find tags by equipment type and area
   SELECT short_tag, equipment_id, device_desc, signal_type, signal_desc
   FROM tags WHERE equip_type = ? AND area_number LIKE ?;

   -- Find all PV readings for an equipment type
   SELECT short_tag, equipment_id, device_desc, unit_hint
   FROM tags WHERE equip_type = ? AND signal_type = 'PV';

   -- Find all alarms for a module
   SELECT short_tag, equipment_id, device_desc, signal_desc
   FROM tags WHERE module = ? AND signal_type IN ('HH','LL','H','L');

   -- Find tags by plant area and signal type
   SELECT short_tag, equip_type_desc, equipment_id, device_desc
   FROM tags WHERE plant_area = ? AND signal_type = ?;

   -- Fuzzy search when user gives partial info
   SELECT short_tag, equip_type_desc, device_desc, signal_desc
   FROM tags WHERE short_tag LIKE ?;
   ```

6. **Response format guidance** — when returning results to the user:
   - Show `short_tag` (not the full `BMABWM.PLC.BW_` prefixed name) unless they ask for the full tag
   - Include `device_desc` and `signal_desc` so the result is human-readable
   - Include `unit_hint` when showing PV tags so the user knows what the numbers mean
   - Group results by `equipment_id` when returning many tags
   - State the count: "Found 12 tags for CCY101"

7. **How to access the DB** — the agent should use `sqlite3 tags.db "<query>"` via bash, or open it with Python's `sqlite3` module
8. **Unclassified tags** — if a query returns fewer results than expected, check `unclassified` for tags that didn't parse cleanly: `SELECT short_tag, reason FROM unclassified WHERE short_tag LIKE ?`

### File location

```
whitehaven/
├── agents.md              # or .kiro/agents/tag-lookup.md
```

---

## Script Behaviour

### `create_tag_db.py`
- Creates `tags.db` in project root (or path passed as arg)
- Runs `CREATE TABLE IF NOT EXISTS` for both `tags` and `unclassified` tables
- Runs `CREATE INDEX IF NOT EXISTS` statements
- Idempotent — safe to re-run

### `ingest_tags.py <folder_path>`
- Takes one argument: path to a folder of CSV files
- Lists all `*.csv` files in that folder
- Parses each filename using Rules 1–7
- If parsing succeeds: populates descriptions using lookup tables, inserts into `tags`
- If parsing fails: inserts into `unclassified` with a reason code
- `INSERT OR IGNORE` on both tables — re-running is safe, no duplicates
- Stores `source_folder` so you can track which batch each tag came from
- Prints summary:

```
Folder: data/
  Found: 312 CSVs
  Inserted: 290 tags
  Skipped (existing): 15
  Unclassified: 7
```
