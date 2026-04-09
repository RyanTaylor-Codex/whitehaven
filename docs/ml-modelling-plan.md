# ML Modelling Plan — Phase 2: Detection, Prediction & Recommendations

**Scope:** ML model development workstream, building on the labelled periods and validated hypotheses from the EDA phase (ml-eda-plan.md).
**Goal:** Build the three-layer ML pipeline — KPI monitoring (Layer 1), issue attribution (Layer 2), recommendation mining (Layer 3) — as validated, deployable models backed by the EDA evidence.
**Dependencies:** ml-eda-plan.md Phase 1 complete — labelled KPI periods, validated setpoint hypotheses, prioritised issue list.

---

## How Phase 2 connects to Phase 1

```
Phase 1 outputs:
  kpi_period_labels.parquet       ──► EPIC-ML-02 (unsupervised anomaly discovery)
  kpi_period_labels.parquet       ──► EPIC-ML-03 (supervised issue models)
  kpi_period_labels.parquet       ──► EPIC-ML-04 (KPI monitoring pipeline)
  setpoint hypothesis document    ──► EPIC-ML-05 (recommendation mining)
  issue priority list             ──► EPIC-ML-03 (which issues to model first)
  ash tag identification          ──► EPIC-ML-01 (ash prediction)

Phase 2 pipeline flow:
  EPIC-ML-01 (Ash Prediction)
        │
        ▼
  EPIC-ML-04 (KPI Deviation Monitoring — Layer 1)
        │ fires KPI_EVENTs
        ▼
  EPIC-ML-02 (Unsupervised Anomaly Discovery)  ──┐
  EPIC-ML-03 (Supervised Issue Models)         ──┤  Layer 2 — Issue Attribution
                                                  │
                                                  ▼
                                         EPIC-ML-05 (Recommendation Pattern Mining — Layer 3)
```

---

## EPIC-ML-01 — Ash Content Prediction

> **Story:** The ash distance from target KPI is one of our four core performance signals, but lab samples only arrive every 4 hours (plant-level) and 12 hours (per-circuit). That's too slow to be useful for real-time monitoring. This epic closes that gap — building supervised models that predict ash content continuously from the tag data already being collected, so the KPI can be computed at the same granularity as throughput and recovery.

### Why this matters

Without ash predictions, we're running the monitoring pipeline with a blind spot. Circuit-level quality deviations that don't show up in throughput or recovery will go undetected until the next lab sample arrives. The ash model makes Layer 1 complete.

### Inputs

- Silver layer IoT time series (setpoint + PV tags for all circuits)
- AMPLA lab readings: 4-hour plant-level ash, 12-hour per-circuit ash
- `tags.db` — ash-relevant tag identification from EDA-01 (T09)
- 6-month training window, 1-month holdout

### Outputs

| Output | Description |
|--------|-------------|
| `notebooks/05_ash_prediction.ipynb` | Feature engineering, model training, evaluation across all models |
| Plant-level ash prediction model | Trained model with evaluation metrics vs baseline |
| Per-circuit ash prediction models | One model per circuit (DMC Coarse 1 & 2, Fine Spiral, Ultra Fine Flotation) |
| Ash prediction time series | `data/ash_predictions.parquet` — continuous predictions over the 6-month window |
| Model card | Per-model: features used, error metrics, known failure modes, accuracy vs baseline |
| Feature importance report | Which tags drive ash predictions — for domain review |

### Acceptance criteria

- A last-known-value interpolation baseline is built first — ML models must beat it meaningfully.
- Plant-level model evaluated against 4-hour lab readings on held-out data.
- Per-circuit models evaluated against 12-hour circuit lab readings on held-out data.
- Predictions over the 6-month window are plausible (no physically impossible values, no runaway predictions during normal operation).
- Feature importance reviewed with Adam — top features are operationally interpretable.
- 1-month holdout evaluation scheduled and documented (to be run when holdout data is available).

### Tasks

| ID | Task | Notes |
|----|------|-------|
| T01 | Join IoT tag data with AMPLA 4-hour lab readings to create plant-level training dataset | Time-aligned join — nearest lab reading label per 30-min window |
| T02 | Join IoT tag data with 12-hour circuit ash readings to create per-circuit training datasets | Four separate datasets, one per circuit |
| T03 | Implement last-known-value interpolation baseline | This is the benchmark — ML must exceed this |
| T04 | Feature selection — identify setpoint and PV tags most correlated with ash content | Start with setpoint tags; add PV tags if needed |
| T05 | Train and evaluate plant-level ash prediction model | Gradient boosting (XGBoost/LightGBM) as starting point |
| T06 | Train and evaluate per-circuit models (x4) | Same architecture, separate datasets per circuit |
| T07 | Define time-series-aware cross-validation splits | Walk-forward validation on 6-month window — do not leak future data |
| T08 | Review feature importance with Adam | Are the top features operationally sensible? |
| T09 | Run batch inference over full 6-month window | Output: `data/ash_predictions.parquet` |
| T10 | Validate predictions against lab readings — sanity check distribution and edge cases | Flag implausible predictions for investigation |
| T11 | Document model cards for each trained model | Error metrics, feature list, known issues |

### Flags

- **Baseline first:** A naive interpolation baseline is not optional — without it, we cannot justify ML complexity.
- **Label sparsity:** 4-hour and 12-hour labels mean many training rows share the same label. The time-series split must be careful not to leak.
- **Event-driven trigger (deferred):** The eventual system will re-predict ash on significant tag changes rather than on a fixed schedule. That trigger logic is deferred to the production pipeline (EPIC-ML-04). This epic produces batch predictions only.
- **Drift detection:** Once ash predictions are consumed by Layer 1 monitoring, drift detection will matter. Note it in the model card; implement in EPIC-ML-04.

---

## EPIC-ML-02 — Unsupervised Anomaly Discovery

> **Story:** Bad KPI periods happen — but we don't always know why. This epic teaches the system what normal equipment tag behaviour looks like, and then has it identify the tag patterns that consistently deviate during bad performance periods. We're not labelling issues here — we're letting the data surface recurring abnormal patterns that the team can then name, validate, and eventually turn into targeted detectors.

### Why this matters

EPIC-ML-03 (supervised models) can only detect what we already know to look for. This epic is how we find the unknown unknowns — recurring equipment behaviours that correlate with poor performance but haven't been codified in the issue library yet. It's the discovery engine for Layer 2.

### Inputs

- `data/kpi_period_labels.parquet` — good/bad period labels from EDA-02
- Silver layer time series for all equipment tag groups
- `tags.db` — equipment-to-tag mapping (grouped by equipment type)
- Issue library priority list from EDA-04 (to distinguish "already known" from "newly discovered" patterns)

### Outputs

| Output | Description |
|--------|-------------|
| `notebooks/06_unsupervised_anomaly.ipynb` | Clustering, pattern extraction, and characterisation |
| Normal behaviour baselines | Per-equipment-group: statistical baselines for each tag during good periods |
| Anomaly pattern library | Catalogue of discovered recurring patterns during bad KPI periods |
| Pattern-to-KPI mapping | Which patterns correlate with which KPI deviations (Throughput, Recovery, etc.) |
| Domain review report | Patterns presented to Adam — named, validated, or discarded |

### Acceptance criteria

- Normal baselines established for at least the top 5 equipment groups by number of associated bad KPI periods.
- At least 3 statistically distinct anomaly patterns discovered and characterised.
- Each discovered pattern has: affected equipment group, anomalous tags, directionality, frequency of occurrence in bad periods, KPI correlation.
- Domain review completed — patterns classified as: named issue / known variant / noise / unknown (investigate).
- Patterns that match the EDA-04 issue library are linked back to the corresponding library entry.

### Tasks

| ID | Task | Notes |
|----|------|-------|
| T01 | Group equipment tags by equipment type using `tags.db` | E.g. all pumps, all cyclones, all screens — group by type not individual unit |
| T02 | Extract tag feature vectors for good periods per equipment group | Statistical features: mean, std, trend over rolling windows |
| T03 | Build per-group normal baseline: mean + covariance of tag features during good periods | This defines "normal" for each equipment type |
| T04 | Calculate residuals from baseline during bad KPI periods | How far from normal is each tag, per equipment, per bad period? |
| T05 | Cluster residual vectors across bad KPI periods — find recurring patterns | Isolation Forest for outlier scoring; DBSCAN for cluster discovery |
| T06 | Characterise each cluster: which tags are anomalous, in which direction, with what magnitude | Produce human-readable pattern descriptions |
| T07 | Map each pattern to KPI deviations: which KPIs are typically degraded when this pattern occurs? | Throughput-only patterns vs multi-KPI patterns are likely different severity |
| T08 | Check each pattern against EDA-04 issue library | Link matched patterns to library entries; flag genuinely new discoveries |
| T09 | Domain review with Adam — name, validate, or discard patterns | Are these real operating issues? Have they been seen before? |
| T10 | Update anomaly pattern library with reviewed results | Remove noise, add domain names to validated patterns |
| T11 | Document each pattern as a candidate for supervised model development (EPIC-ML-03) | Output: prioritised extension to the issue priority list from EDA-04 |

### Flags

- **Equipment grouping quality:** The grouping depends on EPIC-02 tag classification quality. If tag types are inconsistently classified in `tags.db`, groupings will be noisy — validate tag coverage before clustering.
- **Cluster interpretability:** Clustering produces patterns, not explanations. Domain review (T09) is mandatory before any pattern is treated as meaningful.
- **Start with equipment groups, not individual units:** Training on one pump and applying to all pumps only works if tag names are consistent across instances. Verify this before assuming model transfer.
- **Bad period granularity:** Using 1-hour bad periods will produce different patterns than 30-min windows. Match the granularity used in EDA-02 labels.

---

## EPIC-ML-03 — Supervised Issue Detection Models

> **Story:** The EDA-04 issue library validation gave us a prioritised list of known issues that are detectable in the tag data and co-occur with bad KPI periods. This epic turns those validated hypotheses into deployed models — per-issue classifiers that can be run across the fleet whenever a KPI deviation is detected. We start with the highest-confidence issues first, then work down the priority list.

### Why this matters

Unsupervised discovery (EPIC-ML-02) tells us *something is abnormal*. Supervised models tell us *which specific issue is occurring* — they provide the named, actionable output that the recommendation engine needs to look up historical resolutions. This is the backbone of Layer 2 attribution.

### Inputs

- Issue priority list from EDA-04 (ranked by: detectable + correlated + sufficient examples)
- `data/kpi_period_labels.parquet` — bad period windows as negative proxy when specific issue labels are unavailable
- AMPLA delay data — known issue periods as positive labels for supervised training
- Silver layer time series — tag features for each issue's candidate detection tags
- `tags.db` — equipment-to-tag mapping for feature extraction

### Outputs

| Output | Description |
|--------|-------------|
| `notebooks/07_supervised_issue_models.ipynb` | Per-issue model training, evaluation, calibration |
| Per-issue detection models | One binary classifier per issue type in the priority list |
| Model evaluation report | Per-issue: precision, recall, false positive rate — at multiple threshold settings |
| Equipment transfer validation | Evidence that models trained on one equipment instance generalise to same-type instances |
| Detection threshold recommendations | Per-issue: recommended operating threshold and its precision/recall trade-off |

### Acceptance criteria

- Models trained for the top 3 priority issues from EDA-04 at minimum.
- Each model evaluated with time-series-aware cross-validation on the 6-month window.
- Precision/recall reported at multiple thresholds — not just a single accuracy number.
- Equipment transfer tested: model trained on one instance, evaluated on a held-out same-type instance.
- Domain review with Adam — are the detected issues consistent with operational experience?
- Known false-positive failure modes documented per model.

### Tasks

| ID | Task | Notes |
|----|------|-------|
| T01 | Take top-N issues from EDA-04 priority list | Start with 3; expand if time allows |
| T02 | For each issue, extract labelled training windows | Positive: AMPLA delay records or known issue periods. Negative: known good periods from EDA-02 |
| T03 | Engineer features per issue from candidate detection tags | Window statistics: mean, std, rate of change, rolling min/max — per detection tag |
| T04 | Train binary classifier per issue | Gradient boosting first; simpler models (logistic, threshold rules) as interpretability baseline |
| T05 | Evaluate with time-series-aware cross-validation | Walk-forward splits — no leaking future data into training |
| T06 | Calibrate classifier outputs to produce meaningful probabilities | Platt scaling or isotonic regression |
| T07 | Test equipment transfer — apply model to held-out same-type equipment instances | Does a pump cavitation model trained on pump A detect cavitation on pump B? |
| T08 | Domain review with Adam — do detections match known events? | Walk through a sample of detections and misses |
| T09 | Document operating thresholds and precision/recall trade-offs per model | Input for EPIC-ML-04 production pipeline configuration |
| T10 | Package each model for inference: feature extraction + classifier + threshold | Standard interface: `detect_issue(equipment_id, tag_series) -> (issue_type, confidence)` |

### Flags

- **Label quality dependency:** AMPLA delay labels are imperfect — some delays are operator-attributed without sensor confirmation. Low label quality will cap model accuracy; document and quantify this.
- **Class imbalance:** Issue periods are typically rare relative to normal operation. Use appropriate techniques (class weights, SMOTE, threshold tuning) — accuracy alone is not a valid metric.
- **Same-type equipment variability:** Even same-type equipment may behave differently due to age or calibration. Test transfer explicitly; don't assume it works.
- **Scope to EDA-04 priority list:** Don't build models for issues that were not validated in EDA-04. That prior filtering step exists precisely to prevent wasted modelling effort.

---

## EPIC-ML-04 — KPI Deviation Monitoring (Layer 1 Production Pipeline)

> **Story:** The EDA phase validated our KPI calculations and bucket thresholds on historical data. This epic takes that validated work and makes it operational — a continuously running pipeline that watches all four KPIs in near-real-time, detects when performance drops below threshold, and fires structured KPI_EVENTs that trigger the attribution and recommendation pipeline downstream. This is Layer 1 going from notebook to production.

### Why this matters

Everything downstream — issue attribution, recommendations, event tracking — is triggered by KPI_EVENTs. Without a reliable, low-latency Layer 1 pipeline, the rest of the system never activates. This epic is the heartbeat of the production ML system.

### Inputs

- KPI calculation logic from EDA-01 and EDA-02 (throughput, recovery, uptime formulas)
- Bucket thresholds from EDA-02 (Adam-validated)
- Ash predictions from EPIC-ML-01 (for ash distance KPI)
- Silver layer time series (live feed from EPIC-01 ingestion pipeline)
- AMPLA delay data (for uptime KPI)
- DynamoDB (target store for KPI_EVENTs)

### Outputs

| Output | Description |
|--------|-------------|
| KPI monitoring pipeline | Deployed service computing all 4 KPIs on new data as it arrives |
| KPI_EVENT schema | Structured document: which KPI, which circuit, severity bucket, time window, KPI value |
| KPI_EVENT store | KPI_EVENTs written to DynamoDB — queryable by frontend and downstream pipeline |
| Backfill dataset | All KPI_EVENTs re-generated over the 6-month historical window for training Layer 2 |
| Pipeline monitoring | Alerting if KPI calculation fails or produces out-of-bounds values |

### Acceptance criteria

- All 4 KPIs computed continuously on new silver layer data.
- KPI_EVENT fired when any KPI drops to Below Average or worse at plant or circuit level.
- KPI_EVENT schema matches the agreed DynamoDB schema from EPIC-10 (frontend data contract).
- Backfill run over full 6-month historical window — Layer 2 training data is available.
- Pipeline produces no KPI_EVENTs during known good periods (false positive rate validated against EDA-02 labels).
- Pipeline correctly fires during all known bad periods from EDA-02 validation (recall check).

### Tasks

| ID | Task | Notes |
|----|------|-------|
| T01 | Refactor KPI calculation logic from EDA notebooks into production-ready functions | Clean, unit-tested, parameterised by date range |
| T02 | Implement ash distance KPI using EPIC-ML-01 predictions as input | Compute: `abs(ash_predicted - ash_target)`, classify into buckets |
| T03 | Implement KPI deviation detection: flag when any KPI crosses the Below Average threshold | Per-KPI, per-circuit and plant-level |
| T04 | Define KPI_EVENT document schema | Fields: `event_id, kpi_type, circuit, bucket, kpi_value, timestamp, time_window, severity` |
| T05 | Implement KPI_EVENT creation and write to DynamoDB | Include deduplication — do not create duplicate events for the same ongoing deviation |
| T06 | Build backfill pipeline: re-run over 6-month historical window | Produces historical KPI_EVENTs for Layer 2 training |
| T07 | Validate backfill output against EDA-02 labels | KPI_EVENTs should match the labelled bad periods with high overlap |
| T08 | Add event-driven ash re-prediction trigger | Re-run ash model when upstream tags change significantly (define threshold) |
| T09 | Implement pipeline monitoring: alert on calculation failures or implausible KPI values | Dead-man switch if pipeline stops producing events |
| T10 | End-to-end test: inject known bad data, verify KPI_EVENT is created and written | Smoke test for the production pipeline |

### Flags

- **Ash dependency:** Ash distance KPI is only available after EPIC-ML-01 models are deployed. Pipeline should run the other 3 KPIs first, then add ash when ready.
- **Deviation persistence:** A single Below Average reading should not fire an event. Define a minimum persistence window (e.g., Below Average for 30+ minutes) to avoid noisy, transient events.
- **Event deduplication:** A sustained performance drop lasting hours should produce one KPI_EVENT, not one per polling interval. Implement a state machine per KPI/circuit: `normal → deviating → resolved`.
- **Backfill is critical for Layer 2:** EPIC-ML-02 and ML-03 training both depend on having historical KPI_EVENTs to define their training windows. Don't skip the backfill step.

---

## EPIC-ML-05 — Recommendation Pattern Mining (Phase 1 — Naive)

> **Story:** The attribution pipeline now tells us that something specific is wrong with specific equipment. The next question is: what should the operator do? This epic mines the historical record for set point changes that correlated with KPI recovery after similar issues — deliberately casting a wide net across all plant set points before we have enough evidence to be more precise. The output is a ranked list of actionable recommendations backed by evidence from the historical record.

### Why this matters

This is what the operator sees. Everything from data ingestion to KPI monitoring to issue attribution exists to support this moment — surfacing a specific, evidence-backed recommendation at the right time. Phase 1 is intentionally broad: we do not try to be clever about causal inference yet. We rank by historical correlation and let the operator and domain expert refine from there.

### Inputs

- ISSUE records from EPIC-ML-02 and EPIC-ML-03 (detected issue type, equipment, time window)
- KPI_EVENTs from EPIC-ML-04 (parent event, which KPI recovered and when)
- Silver layer setpoint time series (all SP tags)
- `data/kpi_period_labels.parquet` — for identifying KPI recovery windows
- Setpoint hypothesis document from EDA-03 (candidate setpoints as a warm-start prior)

### Outputs

| Output | Description |
|--------|-------------|
| `notebooks/08_recommendation_mining.ipynb` | Historical pattern analysis, set point change detection, correlation scoring |
| Set point change detection pipeline | Detects when any SP tag value changed materially in the silver layer |
| Issue-to-recommendation mapping | For each detected issue type: ranked list of setpoint changes associated with recovery |
| RECOMMENDATION document schema | Structured record: issue, recommended change, supporting evidence |
| RECOMMENDATION store | Recommendations written to DynamoDB linked to parent ISSUE and KPI_EVENT |
| Evidence quality report | Per recommendation: number of historical occurrences, average KPI improvement, variance |

### Acceptance criteria

- Set point change detection covers all SP tags in `tags.db`.
- For each issue type from EPIC-ML-03 (top 3 minimum), at least one ranked recommendation is generated from historical evidence.
- Each recommendation includes: setpoint tag, direction of change, magnitude, number of historical supporting occurrences, average KPI improvement observed.
- Minimum evidence threshold defined and applied (e.g., must appear in at least N=3 historical occurrences).
- Domain review with Adam: top recommendations reviewed for plausibility — are these changes operators would actually make?
- Recommendations written to DynamoDB in the schema agreed in EPIC-10 (frontend data contract).

### Tasks

| ID | Task | Notes |
|----|------|-------|
| T01 | Implement set point change detection over the 6-month silver layer | Method: delta threshold (>X% change in Y-minute window). Document threshold choice. |
| T02 | Build change event log: timestamp, tag, old value, new value, delta | One row per detected change across all SP tags |
| T03 | Define issue occurrence windows from EPIC-ML-03 detections and EPIC-ML-04 KPI_EVENTs | `(issue_type, equipment, start_time, end_time, kpi_recovered_at)` |
| T04 | For each issue occurrence, extract set point changes in a window before and after | Window: T-2h to T+4h around issue detection. Tune based on results. |
| T05 | Identify which set point changes co-occur with KPI recovery | Recovery = KPI_EVENT resolved within the monitoring window |
| T06 | Aggregate across all occurrences of the same issue type | Which SP changes appear most consistently? Rank by: frequency, average KPI improvement |
| T07 | Apply minimum evidence threshold — filter out low-frequency correlations | Default: N≥3 occurrences. Make configurable. |
| T08 | Use EDA-03 setpoint hypothesis list as a prior — up-weight candidates that appeared there | Not a hard filter — just a soft signal for ranking |
| T09 | Generate RECOMMENDATION documents for each issue type | Schema: `issue_type, equipment_type, setpoint_tag, direction, magnitude, occurrences, avg_kpi_improvement` |
| T10 | Domain review with Adam: are the top recommendations operationally sensible? | Walk through top 5 per issue type |
| T11 | Write RECOMMENDATIONs to DynamoDB linked to ISSUE and KPI_EVENT | Match schema from EPIC-10 |
| T12 | Document known limitations — correlation vs causation, window size sensitivity, sparse issue types | Required before recommendations go to frontend users |

### Flags

- **Correlation is not causation (critical):** Set point changes that co-occur with recovery may be responses to recovery, not causes of it. Domain review (T10) is the only filter we have for this in Phase 1. Be transparent with the operator about evidence basis.
- **Window size sensitivity:** Results will vary with the window used to look for set point changes. Experiment with multiple windows and document the chosen approach.
- **Sparse issue types:** Issues with fewer than 3–5 historical occurrences cannot produce reliable recommendations. These cases should return a "insufficient historical evidence" response, not a guess.
- **Phase 1 scope:** This epic does not scope recommendations to equipment graph neighbours. That is Phase 2 of the recommendation engine (equipment-scoped, after sufficient evidence accumulates). Keep the scope boundary explicit.

---

## Sequencing Summary

| Epic | Can start when | Parallel with | Blocking for |
|------|----------------|---------------|--------------|
| EPIC-ML-01 | EDA-01 tags identified | EDA-02 | EPIC-ML-04 (ash KPI) |
| EPIC-ML-02 | EDA-02 labels ready | EPIC-ML-03 | EPIC-ML-05 |
| EPIC-ML-03 | EDA-04 priority list ready | EPIC-ML-02 | EPIC-ML-05 |
| EPIC-ML-04 | EDA-02 thresholds done, EPIC-ML-01 complete | — | EPIC-ML-05 |
| EPIC-ML-05 | EPIC-ML-02 and ML-03 issues available, EPIC-ML-04 KPI_EVENTs backfilled | — | Phase 3 (event tracking) |

**Critical path:** EDA-02 → (ML-02 ‖ ML-03) → ML-05
**Parallel track:** EDA-01 → ML-01 → ML-04 (ash KPI addition)

---

## What comes after Phase 2 (Phase 3 preview)

These epics are not in scope here but are the direct continuation:

| Epic | Summary |
|------|---------|
| **EPIC-ML-06: Equipment-Scoped Recommendations** | Narrow Phase 1's broad recommendations using the equipment graph — target upstream/downstream neighbours only. Requires sufficient Phase 2 event history. |
| **EPIC-ML-07: Event Tracking & Outcome Monitoring** | Track the full KPI_EVENT → ISSUE → RECOMMENDATION lifecycle. Detect whether recommendations were acted on and whether KPIs recovered. This is the learning signal for Phase 4. |
| **EPIC-ML-08: Root Cause Analysis via Equipment Graph Traversal** | LLM-powered upstream graph walk from detected issue equipment to probable root cause. Requires mature equipment graph (EPIC-02) and attribution pipeline (ML-02/ML-03). |
| **EPIC-ML-09: Feedback Learning Loop** | Use event outcomes from ML-07 to retrain/re-rank issue models (ML-03) and recommendations (ML-05). Requires sufficient closed-event history. |

## Open Questions (to resolve during Phase 2)

- **Deviation persistence window:** How long must a KPI stay Below Average before firing a KPI_EVENT? (affects Layer 1 sensitivity vs noise)
- **Issue attribution scope:** For a given KPI_EVENT, do we run attribution on all equipment or only equipment in the affected circuit?
- **Recommendation window size:** How wide a window around an issue should we search for correlated set point changes? (affects recommendation quality and noise)
- **Minimum evidence threshold:** N≥3 occurrences for recommendations — is this the right floor given 6 months of history?
- **Parallel issue handling:** When multiple issues fire simultaneously, do we produce separate recommendations per issue, or do we correlate them and recommend a single root cause treatment?
