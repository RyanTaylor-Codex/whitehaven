# ML System Requirements: Processing Plant Setpoint Optimisation

## 1. Purpose

Requirements for the ML system that recommends setpoint changes to control room operators. Structured by UCID. Only UCIDs directly modelled by the ML pipeline are included.

---

## 2. Shared Requirements

### Data Sources

| Source | Description | Latency |
|--------|-------------|---------|
| PI Historian | Process tag time series | Real-time (30-sec samples for Phase 1) |
| AMPLA | Production reporting (ash, yield, moisture) | 1–12 hrs |
| AMPLA | Delay reporting (downtime events) | Event-driven |

### Output Standards

- Display `short_tag` format unless full tag requested
- Include `device_desc`, `signal_desc`, and `unit_hint` (for PV tags)
- Confidence level on every recommendation
- All recommendations validated before surfacing: within operating limits, within step-change bounds, no conflicting active recommendations

### Pipeline Stages

| Stage | Description |
|-------|-------------|
| KPI Period Classification | Label historical periods as great/good/average/poor per KPI |
| Issue Detection | Detect when a specific issue is actively occurring |
| Leading Indicator | Predict issue onset before it manifests |
| Recommendation | Suggest setpoint changes to resolve or prevent the issue |
| Feedback Loop | Capture operator response to improve future recommendations |

---

## 3. UCID Requirements

### UCID-01: Recovery Variability Reduction & Early Loss Prevention

**Problem:** Recovery degradation is identified after loss has occurred. Controllers react to delayed lab feedback rather than early process signals.

**KPIs:** Recovery, Ash Distance from Target

**Stages:** KPI Classification → Issue Detection → Leading Indicator → Recommendation → Feedback Loop

**Data Requirements**

Target: DMC Mod 1 & 2 and Flotation circuits.

| Tag Group | Selection Criteria | Purpose |
|-----------|--------------------|---------|
| Cyclone pressures | equip_type='CY', device LIKE 'PT%', signal_type='PV' | Separation efficiency |
| Cyclone densities | equip_type='CY', device LIKE 'DT%', signal_type='PV' | Cutpoint tracking |
| DMC flows | equip_type='CY', device LIKE 'FIT%' or 'FC%', signal_type='PV' | Mass balance |
| Screen loadings | equip_type='SC', device LIKE 'WT%', signal_type='PV' | Feed distribution |
| Pump currents | equip_type='PU', device LIKE '%C0%', signal_type='PV' | Indirect load indicators |
| AMPLA | Production reporting | Ash/yield labels (delayed) |

Minimum history: 12 months.

**Models**

| Component | Type |
|-----------|------|
| KPI classification | Threshold/percentile bucketing — shift-level yield vs target |
| Issue detection | Binary classification — recovery loss active/not |
| Leading indicator | Binary classification — 15–30 min horizon |
| Recommendation | Historical rectification mining — setpoint changes preceding recovery |

**Acceptance Criteria**
- Phase 1: Model makes recommendations consistent with what operators would do
- Steady state: Measurable reduction in shift-level recovery variance

**Phase:** 1 (priority)

**Dependencies:** KPI classification first. AMPLA integration for labels. Interacts with UCID-07, UCID-12.

---

### UCID-07: Cross-Circuit Drift

**Problem:** Drift in one circuit propagates to others. Controllers monitor circuits individually and identify cross-circuit interactions late.

**KPIs:** Recovery, Throughput

**Stages:** KPI Classification → Issue Detection → Leading Indicator → Recommendation → Feedback Loop

**Data Requirements**

| Tag Group | Selection Criteria | Purpose |
|-----------|--------------------|---------|
| PV signals across circuits | signal_type='PV' across multiple equip_types | Cross-correlation and drift detection |
| Sump levels | equip_type='SU', device LIKE 'LT%', signal_type='PV' | Buffer state between circuits |
| Flow rates | device LIKE 'FIT%' or 'FC%', signal_type='PV' | Mass balance across boundaries |
| Core circuit PVs | equip_type IN ('CY','SC','CE'), signal_type='PV' | Separation circuit state |
| Setpoints | signal_type='SP' | Controllable variables |

Minimum history: 12 months across diverse operating conditions.

**Models**

| Component | Type |
|-----------|------|
| Issue detection | Multivariate anomaly detection — correlation breakdown |
| Leading indicator | Classification/sequence model — 10–30 min horizon |
| Recommendation | Historical rectification + contrastive analysis |

Retraining: monthly (Pilot), quarterly (steady state).

**Acceptance Criteria**
- Phase 1: Identifies ≥50% of historically labelled cross-circuit instability events
- Phase 2: Drift origin attribution validated by process engineers
- Steady state: Reduction in multi-circuit upset duration

**Phase:** 1 (detection), Phase 2 (leading indicator refinement)

**Dependencies:** Broad tag coverage across circuits. KPI classification first. Interacts with UCID-01, UCID-11, UCID-12.

---

### UCID-11: Emerging Bottleneck Detection

**Problem:** Downstream bottlenecks are managed reactively. Feed rate is cut after the constraint hits, then slowly recovered — reducing effective throughput.

**KPIs:** Throughput

**Stages:** KPI Classification → Issue Detection → Leading Indicator → Recommendation → Feedback Loop

**Data Requirements**

| Tag Group | Selection Criteria | Purpose |
|-----------|--------------------|---------|
| Feed rate | device LIKE 'WT%' or 'FIT%', signal_type='PV' | Throughput tracking |
| Sump/tank levels | equip_type IN ('SU','TK'), device LIKE 'LT%', signal_type='PV' | Leading constraint indicator |
| Conveyor loadings | equip_type='CV', device LIKE 'WT%', signal_type='PV' | Material flow |
| Screen/centrifuge capacity | equip_type IN ('SC','CE'), signal_type='PV' | Downstream capacity |
| Bin levels | equip_type='BN', device LIKE 'LT%', signal_type='PV' | Storage buffer state |
| Running status | signal_type='RN' | Available capacity |

**Models**

| Component | Type |
|-----------|------|
| Issue detection | Classification / rule-based hybrid — bottleneck at [location] |
| Leading indicator | Regression (time-to-constraint) — 15–60 min horizon |
| Recommendation | Historical rectification — pre-emptive rate adjustments |

Retraining: monthly (Pilot), quarterly (steady state).

**Acceptance Criteria**
- Phase 1: Predicts ≥50% of bottleneck events with ≥15 min lead time, <25% false positive rate
- Steady state: Reduction in rate-cut frequency and duration

**Phase:** 1

**Dependencies:** Sump/tank level tag resolution. Mine plan integration for target rate. Interacts with UCID-07, UCID-12.

---

### UCID-12: Variable Feed Quality & Coal Characteristics

**Problem:** Feed quality changes propagate through the plant affecting separation efficiency, throughput, and product quality. Controllers adapt reactively based on delayed lab results.

**KPIs:** Recovery, Throughput, Ash Distance from Target

**Stages:** KPI Classification → Issue Detection → Leading Indicator → Recommendation → Feedback Loop

**Data Requirements**

| Tag Group | Selection Criteria | Purpose |
|-----------|--------------------|---------|
| ROM feed signals | plant_area='R', signal_type='PV' | Feed rate, sizing, moisture |
| Crusher performance | equip_type='CR', signal_type='PV' | Feed hardness proxy (power draw) |
| Cyclone densities/pressures | equip_type='CY', device LIKE 'DT%' or 'PT%', signal_type='PV' | Separation response |
| Screen performance | equip_type='SC', signal_type='PV' | Sizing distribution changes |
| Thickener state | equip_type='TH', signal_type='PV' | Fines circuit response |
| AMPLA | Production reporting | Ash/yield/moisture confirmation (delayed) |

**Models**

| Component | Type |
|-----------|------|
| Issue detection | Change-point detection — feed regime change from process response |
| Leading indicator | Classification — downstream impact within 15–45 min |
| Recommendation | Contrastive setpoint analysis + historical rectification |

Retraining: monthly (Pilot), quarterly (steady state).

**Acceptance Criteria**
- Phase 1: Detects ≥50% of significant feed changes before lab confirmation
- Phase 2: Recommendation accuracy validated against historical operator adjustments
- Steady state: Reduction in feed-change-induced recovery loss duration

**Phase:** 1 (detection), Phase 2 (recommendation refinement)

**Dependencies:** AMPLA integration for labelling. Blend plan data. Interacts with UCID-01, UCID-07, UCID-11.

---

### UCID-13: Shift Variability Reduction & Decision Consistency

**Problem:** Different operators achieve different outcomes under similar conditions. No systematic way to identify or transfer what high-performing shifts do differently.

**KPIs:** Recovery, Ash Distance from Target

**Stages:** KPI Classification → Recommendation → Feedback Loop

**Data Requirements**

| Tag Group | Selection Criteria | Purpose |
|-----------|--------------------|---------|
| Controllable setpoints | signal_type='SP' | Compare distributions across shifts |
| Key PV signals | signal_type='PV' across core equip_types | Process state during good/poor periods |
| Auto/manual status | signal_type='AU' | Manual intervention patterns |
| Shift metadata | External source (roster/log) | Map periods to operators |
| AMPLA | Production reporting | Shift-level yield, ash, throughput |

Minimum history: 12 months covering all shift rotations.

**Models**

| Component | Type |
|-----------|------|
| KPI classification | Shift-level performance bucketing vs target |
| Recommendation | Contrastive setpoint analysis — good vs poor shifts under similar feed |

Retraining: monthly.

**Acceptance Criteria**
- Phase 2: Statistically significant setpoint differences identified between top/bottom quartile shifts, validated by process engineers
- Steady state: Reduction in inter-shift KPI variance

**Phase:** 2

**Dependencies:** KPI classification first. Shift roster integration. Feed-condition normalisation to avoid confounding. Interacts with UCID-01.

---

## 4. Cross-UCID Dependencies

```
UCID-12 (Feed Quality)
  ├──► UCID-01 (Recovery Loss) ◄── UCID-07 (Cross-Circuit Drift)
  ├──► UCID-11 (Bottlenecks)   ◄── UCID-07
  └──► UCID-07

UCID-13 (Shift Variability)
  └──► UCID-01 (shares KPI classification and setpoint analysis)
```

---

## 5. Open Requirements

| Item | Impact | Resolution Path |
|------|--------|-----------------|
| Bad period threshold definition | Affects all KPI labelling | Define with process engineers in Phase 1 Wk 2–4 |
| Leading indicator prediction horizon | Determines if alerts are actionable | Controller workshops in Phase 1 |
| Contrastive-to-recommendation gap | UCID-13 identifies differences but not causal recommendations | Design work in Phase 2 |
| Feedback loop mechanics | How operator responses are captured | Define structured format in Phase 1 |
| Plant generalisability | Whether models transfer across CHPPs | Test after Phase 1 Pilot |
