# ML System Design — Detection & Recommendation Pipeline

## Overview

Three-layer system that detects plant performance deviations, attributes them to specific equipment issues, and recommends corrective set point changes based on historical evidence.

```
Layer 1: KPI Monitoring     →  "Something is wrong"
Layer 2: Issue Attribution   →  "This equipment is causing it"
Layer 3: Recommendations     →  "Change these set points to fix it"
```

---

## Layer 1 — KPI Monitoring

**Goal:** Continuously classify plant and circuit performance into good/bad periods across the full time series.

### KPIs

| KPI | Plant-level | Per-circuit | Source |
|-----|-------------|-------------|--------|
| Throughput | ✅ RCV301 weightometer | ✅ Per-circuit weightometers | EPIC-03 |
| Recovery | ✅ Product / Feed weight | ✅ Adam's per-circuit formulas | EPIC-04 |
| Ash distance from target | ✅ Predicted vs target | ✅ Per-circuit predictions | EPIC-05, EPIC-06 |
| Uptime | ✅ Plant running vs off/delay | ✅ Per-circuit | AMPLA delay data |

### Bucket Classification

Thresholds derived from historical data analysis:
- Calculate min, max, mean, percentiles across the 6-month dataset
- Define asymmetric buckets around the mean (small improvement = good, same-sized drop = poor)
- Buckets: Best / High / Average / Below Average / Low / Off
- Requires domain feedback from process engineering (Adam) to validate and adjust

**A KPI deviation is the trigger for Layer 2** — when any KPI moves into Below Average or worse at plant or circuit level.

### Circuits

- DMC Coarse Circuit 1
- DMC Coarse Circuit 2
- Fine Spiral Circuit
- Ultra Fine Flotation Circuit

---

## Layer 2 — Issue Attribution

**Goal:** When a KPI deviation is detected, identify which specific equipment is causing it.

### Approach

Two parallel strategies, starting with unsupervised:

#### 2a. Unsupervised — Discover Common Issue Patterns

- Cluster equipment tag behaviour during KPI deviation periods vs normal periods
- Identify recurring patterns that correlate with poor performance
- No labels needed — let the data surface what "abnormal" looks like for each equipment group
- Similar equipment types (e.g. all pumps) likely share the same tag structure and failure modes — train shared models across instances of the same type

#### 2b. Supervised — Known Issue Models

- Where we have known examples of specific issues (from domain knowledge or AMPLA delay data), build targeted models
- Per-issue models using related tags as features
- These can be applied across similar equipment — e.g. a "pump cavitation" model trained on one pump can be tested on all pumps with the same tag set

### Equipment Similarity

- Equipment of the same type (pumps, cyclones, screens) generally have the same set points and PV tags
- Models trained on one instance can be applied across the fleet
- The data dictionary (EPIC-02) provides the equipment-to-tag mapping needed for this

### Output

Each detected issue is a structured record:
- Which equipment
- Which tags are anomalous and how
- Which KPI deviation it's linked to (Layer 1)
- Confidence / severity
- Time window

---

## Layer 3 — Recommendations

**Goal:** For each detected issue, recommend set point changes that historically resolved similar issues.

### Approach

#### Phase 1 — Naive (All Set Points)

- Don't scope to specific equipment initially
- When an issue is detected, look at all historical occurrences of that same issue pattern
- Find what set point changes happened across the plant during or shortly after those periods
- Identify which changes correlated with KPI improvement (recovery of the deviation)
- Rank by frequency and strength of correlation

This is intentionally broad — cast a wide net first, then narrow.

#### Phase 2 — Equipment-Scoped

- Once we have enough data and confidence, scope recommendations to set points on the specific equipment and its upstream/downstream neighbours (using the equipment graph from EPIC-02)
- Weight recommendations by how often they worked for this specific equipment vs plant-wide

### Historical Pattern Matching

For a given issue:
1. Find past occurrences of the same issue (same equipment or same issue type)
2. Look at set point tags in a window around each occurrence
3. Identify which set points changed during the recovery period (KPI returning to normal)
4. Aggregate across occurrences — which changes appear most consistently
5. Present as recommendation with evidence (how many times this worked, average improvement)

### Output

```
Issue: Cyclone pump CPU007 — abnormal pressure differential
Recommendation: Reduce medium density set point by 0.02
Evidence: This change resolved similar issues 4/5 times in the last 3 months
Affected KPI: Circuit 1 recovery improved by avg 2.3% within 2 hours
```

---

## Data Dependencies

```
Silver Layer (EPIC-01)
  ├── KPI Calculations (Layer 1)
  │     ├── Throughput (EPIC-03)
  │     ├── Recovery (EPIC-04)
  │     ├── Ash prediction (EPIC-05) → Ash distance (EPIC-06)
  │     └── Uptime (AMPLA delays)
  │
  ├── Issue Attribution (Layer 2)
  │     ├── Equipment graph + tag mapping (EPIC-02)
  │     ├── Delay classification (EPIC-07)
  │     └── Gold layer training data (EPIC-08)
  │
  └── Recommendations (Layer 3)
        ├── Set point tag identification (from data dictionary)
        ├── Historical issue occurrences (Layer 2 output)
        └── Set point change detection (silver layer queries)
```

---

## Open Questions

- [ ] What statistical method for set point change detection? (simple delta threshold vs change-point detection)
- [ ] How large is the window around an issue to look for corrective set point changes?
- [ ] How do we handle multiple simultaneous issues — overlapping recommendations?
- [ ] Minimum number of historical occurrences before we trust a recommendation?
- [ ] How to handle set point changes that correlate with improvement but aren't causal?
- [ ] Unsupervised clustering method — start with isolation forest / DBSCAN on tag residuals?
- [ ] Per-circuit vs plant-level issue attribution — do we always drill to circuit first, or can plant-level issues skip straight to equipment?
