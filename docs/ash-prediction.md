# Ash Prediction — Exploratory ML

## Objective

- Current ash observability is low: 4h for plant product, 12h per circuit
- Predict ash at higher frequency to enable early identification of poor performance
- Use predictions for operator training and process optimisation

## Priority Order

1. **Circuit ash** (12h Ampla readings) — simplest, start here
2. **Plant product ash** (4h Ampla readings) — main target
3. **Feed ash** — least important, defer

## Data Sources

### Ampla IQT BWM (Excel)

- Sheets BWM 2 & BWM 6 contain the same data — validate they align, then pick one
- **Product ash**: single value every 4h (plant-level)
- **Circuit ash**: single value every 12h (per circuit)
- **Feed ash**: separate column, used as carry-forward feature (not a prediction target yet)
- Source file: `data/ampla/Ampla IQT BWM.xlsx`

### PI Tag Trend Data (CSVs)

- ~2000 tags, 30-second sample interval
- Columns: PIPoint, Timestamp, Value
- Source: `data/*.csv` (exported from PI / Codex)
- Tag naming and relevance documented separately (see `docs/pi-tags.md` — TBD)

### Mine Data (not yet received)

- Feed quality, source, blend information
- Will be used for feed ash prediction when available

## Dataset Construction

### One row per Ampla reading

- **Target**: ash value from that Ampla reading
- **Features**:
  - Average value of each PI tag over the 30 minutes before the Ampla timestamp
  - Last known feed ash value (carry-forward from previous Ampla reading)

### Applies to both targets

| Target | Ampla frequency | Lookback window | Tags |
|--------|----------------|-----------------|------|
| Circuit ash | 12h | 30 min before reading | Circuit-specific (TBD) |
| Plant product ash | 4h | 30 min before reading | Plant-wide (TBD) |

## Modelling Approach

- Treat plant as running in steady state — time-agnostic, shuffle dataset
- Scale all inputs
- Try multiple model types, compare performance
- No accuracy target yet — explore what's achievable

## Data Filtering

- Remove periods with major delays or running bypass (method TBD)

## Feed Ash Handling (Interim)

- No prediction model for now
- Use the most recent feed ash reading as a feature for product ash prediction
- Assume feed ash unchanged between readings

## Open Items

- [ ] Validate BWM 2 vs BWM 6 alignment
- [ ] Identify which PI tags are relevant per circuit vs plant-wide
- [ ] Define bypass / major delay filtering criteria
- [ ] Explore Ampla file structure (sheet columns, data quality)
- [ ] Receive mine data for future feed ash prediction
- [ ] Document PI tag naming and groupings (`docs/pi-tags.md`)
