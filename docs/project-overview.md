# ML System Plan: Processing Plant Setpoint Optimisation

## 1. Overview

This document outlines the architecture and development plan for an ML system that recommends setpoint changes to control room operators in a processing plant. Recommendations are tied directly to improvements in one or more key KPIs, with sufficient observability — affected tags, predicted impact, historical context — for operators to evaluate and act with confidence. The system is designed to be built iteratively, with each development cycle refining scope, model quality, and operator integration.

---

## 2. Key KPIs

The system targets four KPIs. Each recommendation must be traceable back to an expected improvement in at least one of these.

| KPI | Definition |
|-----|------------|
| **Recovery** | Ratio of valuable product output to total feed input. Expressed as a percentage. |
| **Throughput** | Rate of tonnes of feed processed by the plant over a given time period. |
| **Ash Distance from Target** | Absolute deviation of actual product ash content from the target ash value. Lower is better. |
| **Downtime** | Time periods where the plant is experiencing delays or is offline. Measured as duration or frequency. |

---

## 3. System Architecture Overview

The system is structured as a sequential pipeline. Each stage is a dependency for the next.

Issue Specific Recommendations
```
KPI Period Classification
     │
     ▼
Issue Library
     │
     ▼
Issue–KPI Correlation
     │
     ▼
Issue Detection Model
     │
     ▼
Leading Indicator Model
     │
     ▼
Recommendation Model + Validation
     │
     ▼
Operator Feedback Loop
```

Plant Wide Recommendations
```
KPI Period Classification
     │
     ▼
Identify Good Operators/ Shifts
     │
     ▼
Identify critical SetPoints
     │
     ▼
SetPoint Recommendations
     │
     ▼
Operator Feedback Loop
```

**Stage descriptions:**

1. **KPI Period Classification** — historical plant data is labelled into bucketed performance periods for each KPI. These labels are the foundation for all downstream modelling.

2. **Issue Library** — a catalogue of known equipment and process issues. Defines what problems the system is looking for.

3. **Issue–KPI Correlation** — for each issue in the library, determine whether it statistically co-occurs with poor KPI periods. Issues that do not demonstrate a meaningful relationship with any KPI are deprioritised.

4. **Issue Detection Model** — for each confirmed issue, train a model to detect when that issue is actively occurring in real-time process data.

5. **Leading Indicator Model** — extend detection to prediction. Identify process signals that precede the issue onset and build a model to flag the issue before it fully manifests.

6. **Recommendation Model + Validation** — given a detected or predicted issue, recommend the setpoint change most likely to resolve or prevent it. Recommendations are validated against known operating constraints before being surfaced to operators.

7. **Operator Feedback Loop** — operators confirm, reject, or modify recommendations. This signal is captured and used to improve future recommendations over time.

---

## 4. Issue Library

Use the following document to kickstart the library.
https://drive.google.com/file/d/1jO9w1PQY3C0TKRDb9FYjAU8vYGp12vQd/view?usp=sharing

---

## 5. ML Problem Definitions

### 5.1 KPI Period Classification

| | |
|---|---|
| **Problem type** | Bucket Calculations (great, good, avg, poor) per KPI |
| **Inputs** | Historical KPI time series |
| **Outputs** | Classified time periods |
| **Notes** | Threshold definition for "poor" period is an open question — see Section 8. May differ per KPI. |

### 5.2 Issue–KPI Correlation

| | |
|---|---|
| **Problem type** | Statistical analysis / rule-based filtering |
| **Inputs** | Issue occurrence timestamps, KPI period labels |
| **Outputs** | Confirmed list of issues that materially affect each KPI |
| **Notes** | Not a learned model — loose rules and statistical co-occurrence checks. Confounding variables are a known risk. |

### 5.3 Issue Detection Model

| | |
|---|---|
| **Problem type** | Binary classification or anomaly detection, per issue |
| **Inputs** | Process tag time series (historian data) |
| **Outputs** | Real-time flag: issue active / not active |
| **Notes** | One model per issue. Likely a mix of rule-based and learned models depending on issue complexity. |

### 5.4 Leading Indicator Model

| | |
|---|---|
| **Problem type** | Binary classification or regression (time-to-onset) |
| **Inputs** | Process tag time series prior to confirmed issue onset |
| **Outputs** | Predicted issue onset within a future time horizon |
| **Notes** | Prediction horizon is an open question — see Section 8. Features are restricted to tags available before the issue manifests. |

### 5.5 Recommendation Model

| | |
|---|---|
| **Problem type** | Supervised or retrieval-based, per issue |
| **Inputs** | Current process state, detected/predicted issue, relevant tags |
| **Outputs** | Recommended setpoint change(s) with predicted KPI impact |
| **Notes** | Two approaches described in Section 6. Requires a validation step before output is surfaced to operators. |

---

## 6. Recommendation System

Two complementary approaches are planned. Both feed into the same validation and presentation layer.

### 6.1 Issue-Specific: Historical Rectification Mining

For each issue, mine the historical record for periods where the issue was active and subsequently resolved. The approach:

- Identify time windows where the issue tag crossed from active back to resolved
- Look at setpoint changes that occurred in the window prior to resolution
- Use frequency analysis to identify which setpoint changes most consistently preceded resolution
- Use this as a labelled training signal: "when this issue occurred, this setpoint change was associated with recovery"

This grounds recommendations in what operators have actually done historically, rather than purely model-derived suggestions.

### 6.2 Unsupervised: Contrastive Setpoint Analysis

A parallel, more exploratory track that does not rely on the issue library. The approach:

- Classify historical periods as good or poor for a given KPI
- Compare the distributions of process tags — specifically controllable setpoints — across good and poor periods
- Identify setpoints that are consistently different between the two regimes
- Surface these as candidate recommendations

This approach may surface issues or relationships not captured in the existing issue library, and can feed back into expanding it. The gap between "this tag looks different in good periods" and a concrete actionable recommendation needs further development — see Section 8.

### 6.3 Validation Step

Before any recommendation is surfaced to an operator, it must pass a validation step:

- Recommended setpoint value is within documented operating limits
- Change magnitude is within acceptable step-change bounds
- No conflicting recommendations are active for the same tag

The validation rules will be documented separately per plant and issue type.

---

## 7. Hypotheses to Test

The following assumptions underpin the plan. Each needs to be validated during early development cycles.

**H1 — Issues are detectable from historian data**
Process issues in the issue library can be reliably identified from available tag data, without requiring manual operator labelling beyond an initial seed set.

**H2 — Issues co-occur with poor KPI periods at a meaningful rate**
A sufficient proportion of poor KPI periods can be explained by one or more issues in the issue library. If most poor periods have no identifiable issue, the issue-based pipeline has limited coverage.

**H3 — Historical rectifications are consistent enough to learn from**
Operators have historically resolved the same issues in similar ways. If rectification behaviour is highly variable across operators or shifts, the historical mining approach will not yield a reliable signal.

**H4 — Leading indicators exist with sufficient prediction horizon**
There are process signals that reliably precede issue onset with enough lead time to be actionable. If issues onset too rapidly or without precursor signals, the leading indicator model is not viable.

**H5 — Setpoint changes are the primary controllable lever**
The dominant driver of KPI improvement is setpoint adjustment, and those setpoints are captured in the historian. If significant KPI variance is driven by feed quality, external factors, or unlogged manual interventions, model accuracy will be limited.

**H6 — Issue models generalise across plants**
Models trained on one plant's data can be transferred or fine-tuned for a similar plant with minimal rework, given that the underlying process physics are shared.

---

## 8. Open Questions

The following items are unresolved and require further definition before or during development.

- **Bad period threshold definition** — how is a "poor KPI period" defined quantitatively? Absolute threshold, rolling percentile, deviation from a moving average? This decision materially affects all downstream labelling.

- **Leading indicator prediction horizon** — what time horizon is required for a leading indicator to be operationally useful? This needs input from control room operators.

- **Unsupervised-to-recommendation gap** — the contrastive setpoint analysis approach identifies tag differences between good and bad periods but does not yet have a defined method for translating these into a concrete, causal recommendation. Needs further design.

- **Feedback loop mechanics** — how operator feedback is captured (structured vs freeform), when it is captured, and how it feeds back into model improvement is not yet defined.

- **Plant generalisability** — the system is intended to work across multiple plants. The degree to which issue models, tag mappings, and KPI definitions can be standardised vs must be configured per-site needs to be established.

- **Issue library completeness** — the existing issue document captures known issues, but the coverage of that library relative to the actual drivers of poor KPI performance is unknown until H2 is tested.