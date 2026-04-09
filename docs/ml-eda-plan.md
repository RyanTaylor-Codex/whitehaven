# ML EDA Plan — KPI Analysis & Performance Period Classification

**Scope:** ML exploratory data analysis workstream, starting from raw silver layer data.
**Goal:** Produce labelled performance periods (good / average / bad) for each KPI, and surface initial hypotheses about what drives performance differences.
**Tracker:** file_backlog — epics tracked here, tasks are subtasks within each epic.
**Dependencies:** EPIC-01 (silver layer data available locally or in S3), tags.db (tag index), AMPLA data loaded.

---

## How these epics relate to the ML pipeline

```
EPIC-EDA-01: KPI Time Series Construction
        │
        ▼
EPIC-EDA-02: KPI Period Classification   ← this is the "good / bad period" labelling
        │
        ├──► EPIC-EDA-03: Contrastive Setpoint Analysis   (what differs between good and bad?)
        │
        └──► EPIC-EDA-04: Issue Library Validation        (do known issues appear in bad periods?)
```

EPICs EDA-03 and EDA-04 are the analytical outputs that feed into the full ML pipeline (issue attribution, recommendations). They can start as soon as EDA-02 produces labels.

---

## EPIC-EDA-01 — KPI Time Series Construction

> **Story:** Before we can say anything about good or bad performance, we need to know what the KPIs actually were at every point in the historical dataset. This epic is about computing all four KPIs from raw tag data, validating the results, and understanding the data quality well enough to trust what comes next.

### Why this first

Every downstream step — labelling, issue attribution, recommendations — depends on having accurate, clean KPI values. Surprises in data quality (sensor faults, gaps, unit issues) are much cheaper to find here than mid-modelling.

### Inputs

- Silver layer time series data (IoT CSVs / parquet)
- `tags.db` — tag index for identifying source tags
- AMPLA delay/downtime CSVs
- Domain input from Adam (process engineer) on known good/bad periods for sanity-checking

### Outputs

| Output | Description |
|--------|-------------|
| `notebooks/01_kpi_construction.ipynb` | Reproducible notebook computing all 4 KPIs |
| KPI time series | Throughput, Recovery, Uptime at 30-min or 1-hour aggregation |
| Statistical profile | Min, max, mean, percentiles, gap analysis per KPI |
| Data quality log | Known sensor faults, gaps, outliers, imputation decisions |
| Ash tag identification | Tags identified, stub for EPIC-05 — not computed here |

### Acceptance criteria

- All 4 KPI time series are computed and plotted over the full 6-month window.
- Data gaps and known sensor issues are documented.
- Results pass a sanity check against at least one known good period and one known bad period (validated with Adam).
- Notebook is reproducible end-to-end from raw data.

### Tasks

| ID | Task | Notes |
|----|------|-------|
| T01 | Identify throughput source tags in `tags.db` | Target: RCV301 weightometer (`signal_type = PV`, equipment near RCV301) |
| T02 | Load and aggregate throughput time series | Resample to 30-min intervals, handle gaps |
| T03 | Identify feed and product weightometer tags for recovery | Query `tags.db` for weightometer tags per circuit |
| T04 | Calculate plant-level recovery (product / feed by weight) | Start simple — no moisture/density correction yet |
| T05 | Obtain per-circuit recovery formulas from Adam | Dependency: Adam's input. Block if not available. |
| T06 | Implement per-circuit recovery calculations | Circuits: DMC Coarse 1 & 2, Fine Spiral, Ultra Fine Flotation |
| T07 | Load AMPLA delay data and derive Uptime KPI | Uptime = plant running; downtime = delay or offline periods |
| T08 | Profile all KPI series — distributions, gap frequency, spike anomalies | Output: summary stats table + plots |
| T09 | Identify ash-related tags (defer computation to EPIC-05) | Just log which tags exist; no model here |
| T10 | Sanity check with Adam — do the numbers make sense? | Validate against known events or AMPLA reports |

### Flags

- **Recovery formula dependency:** Adam's per-circuit formulas are needed for T05. Get these before starting T06 or build plant-level only first and add circuit-level later.
- **Uptime definition:** AMPLA records delays, but not all delay types mean the plant was fully offline. Need to agree on which delay categories count as "downtime".
- **Ash KPI is deferred:** Ash distance from target requires a prediction model (EPIC-05). EDA-01 only identifies the relevant tags — it does not compute ash KPI.

---

## EPIC-EDA-02 — KPI Period Classification

> **Story:** With clean KPI values in hand, we need to label every period of the historical record as good, average, or bad. These labels are the ground truth the entire ML system depends on — if they're wrong, everything downstream is wrong. This epic is about making those labels defensible: statistically grounded, domain-validated, and documented.

### Why this matters

The bucket thresholds are not obvious from the data alone. A 5% improvement in recovery might be significant or noise depending on the context. Getting Adam's sign-off on thresholds before modelling starts prevents expensive re-labelling later.

### Inputs

- KPI time series from EPIC-EDA-01
- Domain input from Adam for threshold validation
- AMPLA delay data (to exclude downtime from performance classification)

### Outputs

| Output | Description |
|--------|-------------|
| `notebooks/02_kpi_classification.ipynb` | Reproducible notebook showing threshold derivation and labelling |
| Threshold decision log | Per-KPI bucket boundaries with justification |
| `data/kpi_period_labels.parquet` | Labelled dataset: timestamp, KPI values, bucket per KPI |
| Visualisation | Timeline plots with colour-coded bucket overlays per KPI |
| Adam sign-off | Written confirmation that thresholds are operationally meaningful |

### Acceptance criteria

- Buckets defined for all KPIs where data is available (Throughput, Recovery, Uptime; Ash deferred).
- Thresholds are asymmetric around the mean where appropriate (consistent with EPIC-03/04 design).
- Labelled dataset covers the full 6-month window with no unlabelled periods (downtime periods are labelled "Off").
- At least one known good period and one known bad period are correctly classified.
- Adam has reviewed and accepted the thresholds.

### Tasks

| ID | Task | Notes |
|----|------|-------|
| T01 | Calculate min, max, mean, percentile profile per KPI | From EPIC-EDA-01 output |
| T02 | Propose initial bucket thresholds per KPI | Buckets: Best / High / Average / Below Average / Low / Off |
| T03 | Workshop with Adam — validate and adjust thresholds | Thresholds are asymmetric: small gain above avg = good, similar drop = poor |
| T04 | Implement `classify_period(kpi_value, kpi_name) -> bucket` function | Unit testable, per-KPI |
| T05 | Apply classification across full 6-month dataset | Handle edge cases: nulls, plant-off periods |
| T06 | Validate labelled periods against known events | Cross-check with AMPLA shutdowns, operator logs if available |
| T07 | Write labelled dataset to parquet | Schema: `timestamp, throughput_bucket, recovery_bucket, uptime_bucket` |
| T08 | Plot labelled time series for each KPI | Visual QA — does the labelling look right across the full window? |

### Flags

- **Threshold decision is high-stakes:** Downstream ML accuracy depends on how well good and bad periods are separated. Don't skip Adam's review.
- **Ash KPI is deferred:** Ash distance requires EPIC-05 (prediction model). Ash labels will be added to the dataset after EPIC-EDA-01 is complete in a later iteration.
- **Off/downtime handling:** Periods where the plant is off should be explicitly labelled "Off" not classified as "Low" — this matters for training data quality later.

---

## EPIC-EDA-03 — Contrastive Setpoint Analysis

> **Story:** Now that we know which periods were good and which were bad, we can ask: what was the plant doing differently during good periods? This epic compares the distribution of operator-controlled setpoints across good and bad periods for each KPI, surfacing the setpoints most statistically associated with performance differences. This is not causal — but it gives the recommendation system its first candidate hypotheses to evaluate.

### Why this matters

This is the data-driven equivalent of asking an experienced operator "what do you do differently when things are going well?" We let the data surface patterns before imposing assumptions, which reduces the risk of building a recommendation system on wrong priors.

### Inputs

- `data/kpi_period_labels.parquet` from EPIC-EDA-02
- `tags.db` — setpoint tag identification (`signal_type = 'SP'`)
- Silver layer time series for setpoint tags

### Outputs

| Output | Description |
|--------|-------------|
| `notebooks/03_contrastive_setpoints.ipynb` | Reproducible analysis notebook |
| Setpoint comparison report | Per-setpoint: distribution in good vs bad periods, effect size, p-value |
| Ranked setpoint list | Top N setpoints most associated with KPI performance differences |
| Hypothesis document | Candidate setpoint relationships flagged for domain review |
| Domain review notes | Adam's assessment of which candidates are plausible / already known |

### Acceptance criteria

- All setpoint tags identified in `tags.db` are included in the analysis.
- Per-setpoint statistics calculated for at least one KPI (Throughput or Recovery) in good vs bad periods.
- Statistical test applied (KS-test or Mann-Whitney U) per setpoint — results documented.
- Top N setpoints presented visually with distribution plots.
- Domain review completed — candidates classified as: plausible / already known / implausible.

### Tasks

| ID | Task | Notes |
|----|------|-------|
| T01 | Query `tags.db` for all setpoint tags | `signal_type = 'SP'` — check coverage across plant areas |
| T02 | Load setpoint time series for the 6-month window | Align to same time index as KPI labels |
| T03 | Split setpoint data by KPI bucket: good periods vs bad periods | Use labels from EPIC-EDA-02 |
| T04 | Calculate distribution statistics per setpoint in each regime | Mean, std, median, IQR per group |
| T05 | Run statistical tests per setpoint per KPI | KS-test first; supplement with Mann-Whitney U for effect size |
| T06 | Rank setpoints by effect size and significance | Produce ranked table: setpoint, KPI, effect size, p-value |
| T07 | Generate comparison plots for top N setpoints | Box plots or violin plots: good vs bad distribution side by side |
| T08 | Domain review session with Adam | Walk through top candidates — which are actionable? Which are known? |
| T09 | Document final hypothesis set | List of setpoints with plausible causal story for downstream recommendation work |

### Flags

- **Correlation is not causation:** A setpoint that looks different in good periods might be a consequence of good performance, not a driver. Domain review in T08 is the primary filter for this.
- **Per-KPI vs combined analysis:** Start by analysing one KPI at a time (Throughput, then Recovery). Combined multi-KPI analysis adds complexity and should come after single-KPI results are understood.
- **Setpoint coverage:** Some setpoints may be time-invariant (rarely changed). Filter these out — they add noise without signal.

---

## EPIC-EDA-04 — Issue Library Validation

> **Story:** The project has a library of known plant issues that cause poor performance. They have flagged the Floatation and DMC circuits as important. Before building detection models for each issue, we need to validate two things: can we actually see each issue in the tag data, and does it co-occur with bad KPI periods? This epic answers those questions systematically, giving us a prioritised and evidence-backed list of issues worth modelling.

### Why this matters

The issue library is built from domain knowledge, not data. Some issues may not be detectable from available tags. Others may be real but uncorrelated with the KPIs we're targeting. Building models for issues that fail these checks is wasted effort. This epic prevents that.

### Inputs

- Issue library document (Google Drive — see project-overview.md Section 4)
- `tags.db` — for identifying detection-relevant tags per issue
- `data/kpi_period_labels.parquet` from EPIC-EDA-02
- Silver layer time series for relevant tags

### Outputs

| Output | Description |
|--------|-------------|
| `notebooks/04_issue_library_validation.ipynb` | Reproducible validation notebook |
| Issue classification table | Per-issue: detectable (Y/N/partial), correlated with bad KPI (Y/N), evidence |
| Priority list | Issues classified as: model now / investigate further / deprioritise |
| Gap log | Issues with no detectable signal in available tags — flag for domain review |

### Acceptance criteria

- Every issue in the library is assessed for data detectability.
- Co-occurrence statistics calculated for detectable issues (overlap with bad KPI periods).
- At least 3 issues reach "model now" status with clear tag evidence.
- Gap log identifies issues that cannot be detected from available tags (so we're not waiting for data that isn't there).

### Tasks

| ID | Task | Notes |
|----|------|-------|
| T01 | Read and catalogue all issues from the issue library | Extract: issue name, affected equipment type, expected observable behaviour |
| T02 | Map each issue to candidate detection tags in `tags.db` | Use equipment type + signal type to identify relevant tags per issue |
| T03 | Spot-check: do those tags show abnormal behaviour during known issue periods? | Manual inspection for 3–5 priority issues with Adam's help |
| T04 | Calculate co-occurrence: do issue periods overlap with bad KPI periods? | Use AMPLA delay data as proxy for known issue periods where available |
| T05 | Score each issue: detectable (tag coverage) + correlated (KPI overlap) | Output: issue scoring matrix |
| T06 | Classify each issue: model now / investigate further / deprioritise | Decision rule: detectable AND correlated = model now |
| T07 | Document findings and hand off priority list to model development phase | Input for EPIC-15 (issue detection models) |

### Flags

- **Issue library access:** The issue library is on Google Drive. Download and store locally before starting — don't depend on live link access during analysis.
- **AMPLA delay data as proxy:** AMPLA delays are the best proxy for known issue periods but are not perfectly labelled. Some issues will have no AMPLA record. Manual inspection with Adam will be required for those.
- **Scope boundary:** This epic identifies which issues are worth modelling. It does not build models. The model development work is in later epics (EPIC-15 in the main plan).

---

## Sequencing Summary

| Epic | Can start when | Blocking for |
|------|----------------|--------------|
| EPIC-EDA-01 | Silver layer data available | EPIC-EDA-02 |
| EPIC-EDA-02 | EPIC-EDA-01 complete, Adam available | EPIC-EDA-03, EPIC-EDA-04 |
| EPIC-EDA-03 | EPIC-EDA-02 labels ready | Recommendation system design |
| EPIC-EDA-04 | EPIC-EDA-02 labels ready, issue library downloaded | Issue detection model development |

**Critical path:** EDA-01 → EDA-02 → (EDA-03 and EDA-04 in parallel)

## Open Questions (to resolve before or during EDA-02)

- What granularity should KPI periods be? (30-min, 1-hour, shift-level?) — affects label density for ML training.
- Which delay categories in AMPLA count as "plant off" vs "partial operation"?
- Are there known good and bad periods Adam can point to from memory, to use as a calibration check?
- Ash distance KPI: what is the realistic timeline for EPIC-05 (ash prediction)? Should we plan a retrofit of ash labels into the labelled dataset as a follow-up task?
