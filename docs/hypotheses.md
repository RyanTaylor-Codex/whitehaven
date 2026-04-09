# EDA Hypotheses — What We Are Testing

This document records the concrete hypotheses that drive the EDA and early ML work. Each hypothesis is stated as a testable claim, with the data we need, the test we'll run, and what a pass or fail means for the plan.

These are the questions we are answering before committing to full model development.

---

## H1 — Recovery Can Be Predicted from Tag Settings and Feed Ash

**Claim:** Plant recovery at any point in time can be predicted with acceptable accuracy using the current values of operator-controlled setpoint tags and the most recent feed ash reading.

**Why this matters:**
AMPLA gives us one recovery snapshot every 4 hours. That is too infrequent to detect and respond to performance deterioration in real-time. If we can build a reliable recovery predictor from continuously available tags, we can estimate recovery between those snapshots — giving operators a near-continuous signal rather than a 4-hour lag.

**What we need:**
- Recovery values from AMPLA (4-hourly plant-level readings)
- Setpoint tag time series from the silver layer (30s intervals)
- Most recent feed ash reading as a carry-forward feature (same approach as ash prediction model)
- AMPLA delay data to mask non-steady-state periods (see H3)

**How we test it:**
1. Build a training dataset: one row per 4-hourly AMPLA reading, features = average setpoint values over the 30-min window before the reading + last known feed ash
2. Train a predictive model (gradient boosting as starting point)
3. Evaluate on held-out time periods with time-series-aware cross-validation
4. Compare against a naive baseline (last known recovery, carry-forward)
5. Apply trained model to generate continuous recovery estimates at 30-min intervals between AMPLA readings

**Pass condition:** Model meaningfully outperforms the carry-forward baseline on held-out data. Predictions are plausible (no physically impossible values, monotone during known stable periods).

**Fail condition:** Model accuracy is poor or comparable to the baseline. This likely means recovery is driven by factors not captured in setpoint tags alone (e.g. feed quality variability, unlogged manual interventions). Indicates we need additional features or a different formulation.

**Dependency:** H3 (steady-state mask) and H4 (feed ash characterisation) should both be resolved before training — H4 tells us whether feed ash is stable enough to use as a carry-forward feature or whether it is a major source of unexplained variance.

---

## H2 — Known Issues Can Be Fingerprinted from Tags and Verified Against Delay Data

**Claim:** Equipment issues recorded in AMPLA delay data leave a detectable signal in the tag time series. For each category of delay, we can identify which tags behave abnormally and characterise what that abnormal behaviour looks like.

**Why this matters:**
The ML pipeline needs to detect issues in real-time from tag data alone — without waiting for an operator to log a delay. Before building detection models, we need to confirm that each issue type has a tag-level fingerprint. If a known issue shows no distinguishable tag behaviour, we cannot detect it automatically.

**What we need:**
- AMPLA delay data: event records with start/end times and delay category/description
- Silver layer tag time series aligned to those time windows
- `tags.db` to identify which tags are associated with the equipment mentioned in each delay type
- KPI period labels (from EPIC-EDA-02) to confirm issue periods correlate with bad performance

**How we test it:**
1. Group AMPLA delay records by delay category (equipment type + issue type)
2. For each category, extract tag behaviour during the delay window vs matched non-delay windows (same time of day, same circuit, good KPI periods)
3. Identify tags that show statistically significant differences between the two regimes (KS-test or Mann-Whitney U)
4. Visualise the tag signature: what does the tag do before, during, and after the delay?
5. Score each issue category: does it have a clear, consistent tag signature? (detectable = yes / partial / no)
6. Confirm co-occurrence: do these delay periods overlap with bad KPI periods at a meaningful rate?

**Pass condition:** At least 3–5 delay categories have clear, consistent tag signatures that distinguish them from normal operation. Co-occurrence with bad KPI periods is confirmed for those categories.

**Fail condition:** Delays show no consistent tag-level signal — either because the tags don't capture the phenomenon, or because operator delay logging is too inconsistent to use as reliable labels. In this case, supervised detection is not viable for those issue types; unsupervised anomaly discovery becomes the primary path.

**Output:** An issue scoring matrix: each delay category scored on detectability (tag evidence) and KPI impact (co-occurrence). This feeds directly into EPIC-EDA-04 and the priority list for issue detection model development.

---

## H3 — AMPLA Delay Data Can Reliably Identify Non-Steady-State Periods

**Claim:** AMPLA delay records contain sufficient information to identify all time periods when the plant was not running in steady state, and these periods can be used as a mask to exclude non-representative data from analysis and model training.

**Why this matters:**
Tag readings during plant startups, shutdowns, bypasses, and major equipment failures are outliers relative to normal operating conditions. Including these periods in analysis skews distributions and adds noise to model training. A reliable steady-state mask is a prerequisite for every downstream hypothesis — it needs to be resolved first.

**What we need:**
- AMPLA delay data: all delay records over the 6-month window with category, start, and end timestamps
- Domain input from Adam: which delay categories represent full or partial plant-off vs minor operational disturbances
- Tag time series to cross-validate the mask (e.g., throughput near zero should correspond to plant-off periods)

**How we test it:**
1. Profile all AMPLA delay categories — what categories exist, how frequent, how long?
2. With Adam, classify each delay category into: `plant_off` / `partial_operation` / `normal_with_issue`
3. Build the mask: generate a time-indexed flag for each 30-min interval — `steady_state=True/False`
4. Cross-validate against throughput: throughput should be near zero during `plant_off` periods
5. Check for gaps — are there periods where throughput drops to near zero but no delay is recorded? (indicates incomplete AMPLA logging)
6. Document the final masking rules and any known gaps

**Pass condition:** Mask covers all clearly identifiable plant-off periods. Cross-validation against throughput confirms high overlap. Gaps are understood and documented.

**Fail condition:** AMPLA delay logging is too inconsistent or incomplete to reliably identify plant-off periods. In this case, we fall back to a throughput-threshold approach: tag periods with throughput below X tph as non-steady-state. This is less precise but does not depend on AMPLA coverage.

**Output:** `data/steady_state_mask.parquet` — a time-indexed boolean mask applied upstream of all analysis and model training. This is a shared dependency for H1, H2, H4, H5, and all classification work in EPIC-EDA-02.

---

## H4 — Feed Ash Variability and Feed Type Grouping

**Claim:** The 4-hourly feed ash readings contain enough signal to characterise feed quality variability, determine how much it changes between consecutive readings, and identify whether distinct feed types or blend groups exist in the 6-month window.

**Why this matters:**
We currently have no mine plan data. Feed ash is our only proxy for incoming feed quality. Before using it as a feature in any model (H1 in particular), we need to understand its behaviour: does it change slowly and predictably between 4-hour readings (safe to carry forward), or does it jump significantly (a major source of unexplained variance)? If distinct feed types exist — different blends, source seams, or product targets — the plant may be operating in fundamentally different regimes that should be handled separately. Understanding this also sets a baseline: if and when mine plan data arrives, we know what additional explanatory power it would add.

**What we need:**
- Feed ash time series from AMPLA 4-hourly readings over the full 6-month window
- Steady-state mask from H3 (exclude plant-off periods from the analysis)
- Domain input from Adam on whether known blend changes or feed source switches occurred during the period

**How we test it:**

*Variability analysis:*
1. Plot feed ash over the full 6-month window — identify trends, step changes, and drift
2. Calculate reading-to-reading delta distribution: how much does feed ash change between consecutive 4-hour samples?
3. Calculate rolling variance over daily and weekly windows — are there periods of stable feed quality vs high variability?
4. Identify outlier readings — sensor faults vs genuine quality excursions

*Feed type and blend clustering:*
1. Plot the distribution of feed ash values — is it unimodal (one operating regime) or multimodal (distinct feed types)?
2. Apply clustering (k-means or GMM) across feed ash values and any correlated tags (e.g. feed rate, feed density if available) — do natural groups emerge?
3. Label candidate clusters and review with Adam — do they correspond to known blend changes, product type switches, or seasonal variation in supply?
4. If groups are confirmed, test whether each group is associated with systematically different recovery or setpoint patterns

**Pass condition — variability:** Feed ash changes slowly between consecutive readings (median delta is small relative to the overall range). Carry-forward is a valid approximation between samples. Last known feed ash can be used as a feature in H1 with confidence.

**Pass condition — clustering:** Distinct feed groups are identifiable and domain-validated. These groups can be used as a regime variable in downstream models — either as a feature or as a stratification variable for training separate models per feed type.

**Fail condition — variability:** Feed ash jumps significantly between readings. The carry-forward assumption in H1 is weak. We either need to find in-process proxies for feed ash in the tag data (e.g. belt load, density measurements) or accept that feed quality is an unobserved confound that limits recovery prediction accuracy.

**Fail condition — clustering:** No distinct groups emerge — feed ash is continuously variable with no natural breakpoints. Not a blocker; it means feed type stratification is not a useful modelling lever.

**Output:** Feed ash characterisation report — variability statistics, identified groups or regimes (if any), domain validation from Adam, and a recommendation on how feed ash should be treated in H1 and downstream models.

---

## H5 — Operator and Shift Performance Effects on Recovery

**Claim:** There are systematic, measurable differences in recovery performance between operators and shifts that cannot be explained by feed conditions or equipment state alone. Operators who consistently achieve better recovery do so through identifiable, consistent differences in how they set and maintain process setpoints.

**Why this matters:**
This was flagged early as a priority investigation. If some operators consistently outperform others under equivalent conditions, the gap represents a recoverable opportunity — the best operating practices can be identified and encoded into the recommendation system. The plant-wide recommendation pathway in the system design (identify good operators → identify critical setpoints → recommend) depends on this hypothesis being true. If it fails, the recommendation system must focus entirely on issue detection and response rather than baseline operating style.

**What we need:**
- Shift schedule data — which operator or shift ID was active at each time period
- Recovery values from AMPLA 4-hourly readings
- Setpoint tag time series for the 6-month window
- Steady-state mask from H3 (exclude plant-off periods)
- Feed ash characterisation from H4 (to control for feed quality differences across shifts)

**How we test it:**

*Performance differences by shift:*
1. Assign each AMPLA recovery reading to a shift ID
2. Calculate average recovery per shift, controlling for feed ash (bucket feed ash into low/medium/high bands and compare within each band)
3. Test whether shift-level recovery differences are statistically significant after controlling for feed quality (ANOVA or mixed-effects model with feed ash as covariate)
4. Identify high-performing and low-performing shifts — are the differences consistent over time or driven by a few outlier periods?

*Setpoint fingerprinting by operator group:*
1. Group shifts into high-performing and low-performing clusters based on the recovery analysis above
2. Compare setpoint distributions between the two groups — which setpoints are consistently different?
3. Apply the same statistical approach as EPIC-EDA-03 (contrastive setpoint analysis): KS-test or Mann-Whitney U per setpoint, ranked by effect size
4. Identify the setpoints that most strongly distinguish high-performing from low-performing operators
5. Check for setpoint stability differences: do high-performing operators also maintain more stable setpoints (lower variance), or is it purely about the level they set them at?

*Operator clustering:*
1. Represent each shift as a feature vector of mean setpoint values during that shift
2. Cluster shifts — do natural operating style groups emerge?
3. Check whether cluster membership predicts recovery performance
4. Review the defining setpoints of each cluster with Adam — are these recognisable operating styles?

**Pass condition:** Statistically significant recovery differences exist between shift groups after controlling for feed conditions. High-performing shifts have identifiable, consistent setpoint patterns that differ from low-performing shifts. Adam can recognise these patterns as real operating styles.

**Fail condition:** Recovery differences between shifts disappear after controlling for feed quality and equipment state. This means individual operator style is not a material lever — the recommendation system should focus on issue detection and response.

**Output:** Ranked list of setpoints that distinguish high-performing from low-performing operators. Operator cluster profiles. Input into EPIC-EDA-03 as a validated warm-start prior for the contrastive setpoint analysis.

---

## Sequencing

```
H3 (Steady-State Mask)
        │
        ├──► H4 (Feed Ash Characterisation)
        │           │
        │           └──► H1 (Recovery Predictor)
        │
        ├──► H2 (Issue Fingerprinting)
        │           │
        │           └──► EPIC-EDA-04 (Issue Library Validation)
        │           └──► EPIC-ML-03 (Supervised Issue Detection Models)
        │
        └──► H5 (Operator / Shift Performance)
                    │
                    └──► EPIC-EDA-03 (Contrastive Setpoint Analysis — warm-start prior)
```

H3 is a blocking dependency for all other hypotheses. H4 should be resolved before finalising H1's feature set.

---

## Further Hypotheses — To Investigate Later

These are worth testing but are not blocking for the current EDA phase.

| ID | Claim | Why it matters | When to investigate |
|----|-------|----------------|---------------------|
| FH1 | **Throughput–Recovery Trade-off** | There may be a systematic operating trade-off between pushing more tonnes and achieving higher recovery. Recommendations that optimise one KPI in isolation could silently hurt the other. Must be understood before multi-KPI recommendation logic is designed. | After H1 recovery predictor is built — test whether throughput is a significant feature or confounder. |
| FH2 | **Setpoint vs PV Divergence as Issue Signal** | When equipment cannot hold its setpoint (large SP–PV gap), that gap may be an early indicator of a developing issue — a pump losing head, a valve sticking, a screen blinding. Fully derivable from existing tag data with no external labels required. | After H3 mask is in place. Quick to test; could surface issue fingerprints complementary to H2. |
| FH3 | **Leading Indicator Timing** | Before building a predictive leading indicator model (SH4 in the system design), we need to know empirically whether precursor signals exist in the tags and how far in advance they appear. If the average lead time before an issue is under 5 minutes, predictive intervention is not practically useful. | After H2 — only test issues that passed H2 with clear tag signatures. |
| FH4 | **Setpoint Regime Stability** | Periods of low setpoint variance (stable operating regime) may be associated with better KPI performance than periods of frequent adjustment. If true, the recommendation system should sometimes advise operators to hold current settings rather than change them. | After H5 operator analysis — stability differences between operator groups will give the first signal on whether this warrants a dedicated test. |

---

## Existing System-Level Hypotheses (from ml-system-design.md)

The following higher-level hypotheses are documented in the system design. The hypotheses above are the concrete EDA-phase tests that begin to answer them.

| ID | Claim | Addressed by |
|----|-------|--------------|
| SH1 | Issues are detectable from historian data | H2 |
| SH2 | Issues co-occur with poor KPI periods at a meaningful rate | H2 |
| SH3 | Historical rectifications are consistent enough to learn from | EPIC-EDA-03 (contrastive setpoint analysis) |
| SH4 | Leading indicators exist with sufficient prediction horizon | FH3 (later) |
| SH5 | Setpoint changes are the primary controllable lever | H1, H5, EPIC-EDA-03 |
| SH6 | Issue models generalise across plants | Future — out of scope for EDA phase |

---

## Open Questions

- Which AMPLA delay categories represent full plant-off vs partial operation? (H3 — needs Adam's input)
- Does shift schedule data exist as structured records, or does it need to be reconstructed? (H5)
- Does feed ash show step changes that correspond to known blend switches Adam can identify? (H4)
- Should the recovery predictor operate at plant level first, then extend to per-circuit? (H1 — yes, plant level first)
- What is the minimum number of AMPLA delay records per issue category to make fingerprinting statistically meaningful? (H2)
