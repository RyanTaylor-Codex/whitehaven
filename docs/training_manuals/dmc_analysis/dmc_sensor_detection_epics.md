# DMC Circuit — Sensor-Detectable Issue Epics
**Project:** Whitehaven Plant KPI & Optimisation Platform
**Circuit:** Dense Medium Cyclone (DMC)
**Created:** 2026-04-10
**Method:** Witan — structured issue analysis with sensor detectability scoring

---

## Issue Screening Summary

Ten high-severity issues from the DMC severity register were evaluated against three criteria:
1. **Sensor coverage** — are the relevant signals already instrumented?
2. **Early detection potential** — can degradation be observed before it reaches a critical threshold?
3. **Bang for buck** — does early detection prevent outsized yield or cost consequences?

| # | Issue | Tier | Key Sensors | Early Detection? | Bang for Buck | Selected |
|---|-------|------|-------------|-----------------|---------------|----------|
| 1 | Cyclone surging | 2 | CCY-PIT01, CPU-DIT01 | Yes — pressure variance | Highest: central feedback loop node | ✓ |
| 2 | Medium density instability | 2 | CPU-DIT01, DIC01, FCV01 | Yes — density deviation trends | Affects 100% of feed; cut-point amplification | ✓ |
| 3 | Cyclone feed pressure collapse | 1 | CCY-PIT01 | Yes — trending before threshold | Tier 1 catastrophic; all product to reject | ✓ |
| 4 | Nuclear density gauge drift | 3 | CPU-DIT01 (self-defeating) | Yes — cross-validation vs lab | Silent; entire control loop built on this signal | ✓ |
| 5 | Desliming screen water carry-over | 2 | CSC-YS01, CPU-DIT01 | Yes — vibration + density correlation | Primary cause of density instability; Wing Tank gap | ✓ |
| 6 | Magnetite grade coarsening (high losses) | 3 | CSU103-LIC01, CSB112-LIT01 | Partial — no continuous grade sensor | $1M–$4M/yr cost range; feeds back into surging | — |
| 7 | Wing tank level collapse | 2 | None identified (gap) | No — instrumentation gap | High severity; detection depends on upstream signals | — |
| 8 | Feed pump wear | 3 | CCY-PIT01, VSD speed | Yes — trend VSD speed vs pressure | Masked by VSD compensation; progressive failure | — |
| 9 | Cyclone internal wear | 3 | CCY-PIT01 (indirect) | Poor — no direct geometry sensor | Long-cycle degradation; detected by inspection only | — |
| 10 | Desliming screen vibration anomaly | 1 | CSC-YS01 | Already alarmed (hard shutdowns) | Already covered by existing interlock logic | — |

**Issues 6–10 rationale for deferral:**
- Issue 6 (magnetite grade coarsening): high value but no continuous sensor — requires a separate sampling/analytics program rather than a sensor detection epic.
- Issue 7 (wing tank level): the instrumentation gap must be resolved before a detection epic is viable.
- Issue 8 (feed pump wear): valid candidate but is downstream of Issue 3; pump wear leads to the same pressure collapse signal.
- Issue 9 (cyclone internal wear): periodic inspection-based; cannot be sensed continuously with existing tags.
- Issue 10 (screen vibration): existing hard interlocks already cover this; incremental sensor value is low without additional analytics.

---

## Selected Epics

---

### EPIC-DMC-001: Cyclone Surging Early Detection

| Field | Value |
|-------|-------|
| **Type** | Epic |
| **Priority** | Critical |
| **Labels** | `dmc`, `cyclone`, `surging`, `sensor-detection`, `recovery` |
| **Complexity** | CX3 — multi-signal, cross-section causal chain |
| **Coupling** | CP2 — tightly coupled to magnetite recovery (EPIC-DMC-005) and medium density (EPIC-DMC-002) |
| **Risk Class** | RK3 — feedback loop; missed detection is self-amplifying |
| **Linked Sensors** | `CCY101-PIT01`, `CCY201-PIT01`, `CPU102-DIT01`, `CPU202-DIT01`, `CSU103-LIC01`, `CSU203-LIC01`, `CSB112-LIT01`, `CSB212-LIT01` |

**Description**

Cyclone surging is the central degradation mode of the DMC circuit. Near-gravity material accumulates inside the cyclone, constricts the air core until it collapses, and expels a slug of solids through the spigot. Each surge event simultaneously causes: (a) clean coal transferred to rejects (direct yield loss), and (b) heavy periodic loading on the reject screen that overwhelms rinse capacity, driving elevated magnetite carry-over. The circuit enters a self-reinforcing feedback loop: surging → elevated magnetite losses → medium grade coarsening → reduced medium stability → more surging.

The manual explicitly states: *"the impact on plant performance can be profound. Loss of plant yield can be significant along with heavy losses of magnetite."*

Surging is detectable via characteristic pressure patterns on `CCY101-PIT01` before it reaches a severity requiring operator intervention. Cyclic pressure variance at the cyclone inlet, combined with upstream density instability, constitutes a statistically distinguishable precursor signature.

**Business Value**
- Prevents entry into the surging feedback loop — the highest-leverage single intervention in the circuit.
- Magnetite consumption savings: avoiding >2 kg/t episodes limits consumption to target ~0.5 kg/t (~$1M/yr saving vs ~$4M/yr at 2x rate).
- Each 1% DMC yield improvement is equivalent to 4–5% flotation yield.

**Acceptance Criteria**
- A pressure variance metric derived from `CCY101-PIT01` is computed continuously and thresholded to detect pre-surge conditions with <5-minute lead time.
- An early-warning alert is triggered at least one surge event before separation efficiency measurably degrades (Ep increase detectable from density/ash trends).
- The detection model can distinguish genuine surge precursors from normal operating variance (false positive rate <10% in validation against labelled historical data).
- The feedback loop exit condition (pressure variance returning to normal) is also tracked to confirm recovery.

---

**Stories / Tasks**

#### DMC-001-T01: Tag inventory and signal availability audit for surging detection
**Type:** Task | **Priority:** High

Confirm availability and sampling rate of: `CCY101-PIT01`, `CCY201-PIT01`, `CPU102-DIT01`, `CPU202-DIT01`, `CSU103-LIC01`, `CSB112-LIT01`. Document any gaps in the silver layer tag index. Confirm the three-minute time-averaging behaviour of `CPU102-DIT01` is accounted for in feature engineering.

---

#### DMC-001-T02: Label surge events in historical time series
**Type:** Task | **Priority:** High

I don't think we will have records, work with WHC to identify time periods or rules to identify.
Using existing AMPLA downtime records and operator logs, identify and timestamp cyclone surge events across both modules. Label the 30 minutes preceding each event as the pre-surge window. Label confirmed stable periods as negative class. Produce a labelled dataset for feature development and model validation.

---

#### DMC-001-T03: Pressure variance feature development
**Type:** Story | **Priority:** High

Develop rolling statistical features from `CCY101-PIT01`: rolling standard deviation, range, autocorrelation at lag intervals. Evaluate whether cyclic patterns at known surge frequencies are detectable. Compare feature distributions across surge vs non-surge windows using the labelled dataset from DMC-001-T02.

---

#### DMC-001-T04: Multi-signal surge precursor model
**Type:** Story | **Priority:** High

Combine pressure variance features with `CPU102-DIT01` density deviation and `CSU103-LIC01` sump level trends into a composite early-warning model. Compare rule-based thresholding against a statistical anomaly detector (e.g. isolation forest or CUSUM). Validate against the labelled dataset. Document false-positive and lead-time performance.

---

#### DMC-001-T05: Feedback loop monitoring — grade coarsening signal
**Type:** Story | **Priority:** Medium

Define a composite "magnetite circuit stress" signal from `CSU103-LIC01`, `CSB112-LIT01`, and `CPU102-DIT01` trending. This signal tracks whether the surging feedback loop (surging → screen overload → magnetite losses → grade coarsening → more surging) is active. Alert when loop indicators are co-elevated.

---

#### DMC-001-T06: Alerting and operator display integration
**Type:** Task | **Priority:** Medium

Integrate early-warning output into the plant operator dashboard. Display pre-surge probability or variance score alongside the raw `CCY101-PIT01` trace. Define escalation thresholds. Document recommended operator response for each alert level.

---

---

### EPIC-DMC-002: Medium Density Control Stability Monitoring

| Field | Value |
|-------|-------|
| **Type** | Epic |
| **Priority** | Critical |
| **Labels** | `dmc`, `density-control`, `cut-point`, `sensor-detection`, `recovery` |
| **Complexity** | CX3 — at least seven distinct root causes feed a single symptom signal |
| **Coupling** | CP3 — directly coupled to EPIC-DMC-001 (surging), EPIC-DMC-003 (pressure), EPIC-DMC-004 (gauge drift) |
| **Risk Class** | RK3 — affects 100% of processed feed |
| **Linked Sensors** | `CPU102-DIT01`, `CPU202-DIT01`, `CPU102-DIC01`, `CPU202-DIC01`, `CPU102-FCV01`, `CPU202-FCV01`, `CSB110-ZSC01`, `CSB210-ZSC01`, `CSB101-LT01`, `CSB201-LT01` |

**Description**

The actual cyclone cut-point is substantially higher than the circulating medium density (e.g. medium 1.45 SG → cut-point ~1.55 SG). A density error of even 0.01 SG therefore shifts the cut-point by an amplified amount. Too low a density causes high-ash material to misplace into product; too high sends clean coal to rejects. Both degrade organic efficiency R.

The density control loop has at least seven independent root-cause failure paths (gauge drift, manual butterfly valve misposition, correct medium pump wear, splitter box limit switch fault, incorrect weir bar settings, magnetite addition failure, and surface water dilution), making the control signal `CPU102-DIT01` the most important single tag in the circuit.

Monitoring the *behaviour* of the density control loop — not just its setpoint deviation — provides a richer signal. Persistent controller output saturation (`CPU102-FCV01` position near limits), oscillation in density around setpoint, and splitter box position uncertainty (`CSB110-ZSC01`) are all observable secondary indicators.

**Business Value**
- Correct density at the cyclone is the primary lever for maximising recovery on 70% of plant feed.
- Density excursions compound: a controller compensating for a nonexistent error (from gauge drift) causes real density to drift in the wrong direction with no alarm.
- Detecting the root cause — not just the density deviation — enables targeted intervention rather than operator trial-and-error.

**Acceptance Criteria**
- Density deviation from setpoint is tracked continuously for both modules and alerted when sustained deviations exceed ±0.005 SG for >10 minutes.
- FCV01 valve position is monitored; alerts trigger when position is outside the effective operating band (15–30% open) for sustained periods, indicating loss of control authority.
- Splitter box position uncertainty (ZSC01 fault) is detected and linked to density stability state.
- A root-cause attribution matrix linking density deviation patterns to their most likely root causes is documented and integrated into the operator alert.

**Acceptance Criteria**
- All density control loop signals are available in the silver layer with confirmed sampling rates.
- Density stability classification (stable / drifting / oscillating / saturated) is computed per module per shift.
- Operator receives a diagnostic summary indicating which root cause pathway is most likely when a density deviation event occurs.

---

**Stories / Tasks**

#### DMC-002-T01: Density control loop signal audit
**Type:** Task | **Priority:** High

Confirm silver layer availability and data quality for: `CPU102-DIT01/DIC01`, `CPU102-FCV01`, `CSB110-ZSC01`, `CSB101-LT01`. Document the 3-minute averaging window on `DIT01` and its implications for anomaly detection lag. Identify any setpoint metadata available in the historian.

---

#### DMC-002-T02: Density excursion event labelling
**Type:** Task | **Priority:** High

Identify historical density excursion events from `CPU102-DIT01` records. Classify each as: (a) short spike, (b) sustained drift, (c) oscillation. Cross-reference with AMPLA events and operator logs to infer root cause where possible. This dataset is the ground truth for root-cause attribution model development.

---

#### DMC-002-T03: Controller authority monitoring — FCV01 saturation detection
**Type:** Story | **Priority:** High

Detect when `CPU102-FCV01` is operating near its limits (0–15% or >30% open) for sustained periods, indicating the controller has lost its effective operating range. This is an early indicator that one of the seven root causes (pump wear, gauge drift, manual valve misposition, etc.) is active. Build threshold-based alert.

---

#### DMC-002-T04: Multi-signal density instability classifier
**Type:** Story | **Priority:** Medium

Combine density deviation, FCV01 position, splitter box ZSC01 status, and correct medium sump level `CSB101-LT01` into a density stability classifier. Outputs: stable / drifting / oscillating / control-saturated. This state label feeds into the operator dashboard and root-cause attribution.

---

#### DMC-002-T05: Root-cause attribution matrix
**Type:** Story | **Priority:** Medium

Build a rule-based attribution layer that maps density instability state + secondary signal patterns to the most likely root cause from the seven-path chain (gauge drift, valve fault, pump wear, splitter fault, weir bar, magnetite failure, surface water dilution). This does not need to be a learned model — a structured decision tree from the manual's causal analysis is sufficient at this stage.

---

#### DMC-002-T06: Shift-level density stability reporting
**Type:** Task | **Priority:** Medium

Produce a per-shift, per-module density stability report showing: time spent stable vs drifting vs oscillating, number and duration of excursions, FCV01 saturation events. This is the baseline KPI against which future model improvements are measured.

---

---

### EPIC-DMC-003: Cyclone Feed Pressure Degradation Detection

| Field | Value |
|-------|-------|
| **Type** | Epic |
| **Priority** | Critical |
| **Labels** | `dmc`, `cyclone`, `feed-pressure`, `pump-wear`, `sensor-detection`, `tier-1` |
| **Complexity** | CX2 — single primary sensor; pump wear is the primary progressive failure mode |
| **Coupling** | CP2 — feeds into EPIC-DMC-001 (surging) and EPIC-DMC-002 (density instability) |
| **Risk Class** | RK3 — Tier 1 catastrophic; all material reports to reject on pressure collapse |
| **Linked Sensors** | `CCY101-PIT01`, `CCY201-PIT01` (primary); VSD speed register (secondary) |

**Description**

Insufficient cyclone feed pressure is the most severe single-point failure in the DMC circuit. The manual is explicit: *"all material will flow out the spigot and report to rejects… gross contamination of product with high ash material."* This occurs when pressure drops below the threshold needed to sustain the air core.

There are multiple root causes (pump impeller wear, partial blockage, belt slip, low wing tank level), but they share a single observable signal: `CCY101-PIT01`. The critical insight is that pump impeller wear degrades progressively — the VSD compensates by running at higher speed, masking the degradation until pressure can no longer be maintained. The VSD speed at a given pressure setpoint is therefore a *leading indicator* of pump wear state.

Early detection via pressure trending (is the VSD running harder than usual to maintain the same pressure?) gives a maintenance window before catastrophic failure rather than discovering the problem at the point of product loss.

**Business Value**
- Tier 1 catastrophic failure: recovery drops to near zero until air core is re-established.
- VSD speed trending identifies pump wear weeks before pressure can no longer be maintained.
- Avoids unplanned emergency maintenance; converts reactive to planned pump change-out.

**Acceptance Criteria**
- `CCY101-PIT01` is trended against a defined minimum pressure threshold with a graduated early-warning band (e.g., alert at 10% above minimum, critical at 5% above).
- VSD speed at setpoint pressure is tracked over time; a statistically significant upward trend in required VSD speed triggers a maintenance advisory.
- Belt slip events (VSD at setpoint but pressure not achieved) are distinguished from pump wear via the rate of pressure-speed divergence.
- Both modules are monitored independently with per-module alert states.

---

**Stories / Tasks**

#### DMC-003-T01: Pressure and VSD signal audit
**Type:** Task | **Priority:** High

Confirm availability of `CCY101-PIT01` and `CCY201-PIT01` in the silver layer. Identify whether VSD speed/frequency registers are available as historian tags for `CPU101` and `CPU201`. Document normal operating ranges and existing alarm setpoints.

---

#### DMC-003-T02: Pressure-to-VSD baseline model
**Type:** Story | **Priority:** High

Using historical clean-period data (confirmed normal pump condition), establish the expected VSD speed at each pressure setpoint level. This is the baseline curve. Deviation from this curve — VSD running higher than expected for a given pressure — is the wear indicator. Define the statistical threshold for a maintenance advisory trigger.

---

#### DMC-003-T03: Pressure variance pattern — distinguishing failure modes
**Type:** Story | **Priority:** Medium

Characterise the pressure signatures of the three main failure modes: (a) gradual pump wear (slow upward VSD trend, stable pressure), (b) partial blockage (pressure instability with recovery), (c) belt slip (sudden pressure drop with VSD at setpoint). Build a classifier using `CCY101-PIT01` signal patterns to distinguish these modes and route operator advice accordingly.

---

#### DMC-003-T04: Pre-trip pressure degradation alerting
**Type:** Task | **Priority:** High

Implement graduated alerting: advisory (VSD-pressure ratio trending upward), warning (pressure in early-warning band), critical (pressure approaching minimum). Link critical alert to existing interlock records to confirm current alarm coverage and document the gap addressed by this analytics layer.

---

#### DMC-003-T05: Post-restart pressure recovery monitoring
**Type:** Task | **Priority:** Low

Track pressure recovery time after module restarts. Slow recovery is indicative of partial blockage or impeller damage. Compare restart pressure profiles across time as an additional pump health signal complementing the VSD trend model.

---

---

### EPIC-DMC-004: Nuclear Density Gauge Drift Detection

| Field | Value |
|-------|-------|
| **Type** | Epic |
| **Priority** | High |
| **Labels** | `dmc`, `density-gauge`, `calibration`, `silent-failure`, `sensor-validation` |
| **Complexity** | CX2 — single sensor validation against lab/Marcy reference |
| **Coupling** | CP3 — underpins EPIC-DMC-002; gauge drift corrupts the entire density control loop |
| **Risk Class** | RK3 — silent failure; no alarm indicates the true cause |
| **Linked Sensors** | `CPU102-DIT01`, `CPU202-DIT01` (the sensor under validation), `CPU102-DIC01`, `CPU202-DIC01` |

**Description**

The nuclear density gauge (`CPU102-DIT01`) is the foundation of the entire density control loop. If it drifts, the controller compensates for a density error that does not exist, causing real density to deviate from setpoint in the *opposite* direction — with no process alarm indicating the true cause. The only reference point in current operation is a periodic Marcy gauge or laboratory check.

The manual identifies this as a Tier 3 "silent failure": *"the only detection method is comparison against a Marcy gauge or laboratory reading."*

The existing lab sample and Marcy gauge records, if digitised and timestamped, provide a periodic cross-validation signal. By tracking the signed difference between `CPU102-DIT01` and lab/Marcy readings over time, gauge drift can be detected trend-wise before it causes sustained control loop errors. Even infrequent validation data (once per shift) is sufficient to detect calibration drift if the series is systematically tracked.

**Business Value**
- Gauge drift silently undermines the entire density control loop — every other density-related epic depends on gauge accuracy.
- A calibration drift of even 0.01–0.02 SG shifts the cut-point by an amplified amount (the 1.45 → 1.55 relationship means every 0.01 SG medium error is ~0.02 SG cut-point error).
- Systematic cross-validation converts the current rely-on-operator-to-notice approach into a tracked, alertable signal.

**Acceptance Criteria**
- Marcy gauge / lab density readings are ingested into the data platform with timestamps and linked to the corresponding `CPU102-DIT01` reading at the same time.
- A signed drift metric (DIT01 − lab reference) is tracked per module per validation event.
- A statistically significant drift trend (e.g., Theil-Sen slope over rolling 7-day validation window) triggers a calibration advisory before the drift reaches ±0.005 SG sustained deviation.
- Historical validation records are retrospectively digitised (where available) to establish gauge stability baselines.

---

**Stories / Tasks**

#### DMC-004-T01: Marcy gauge and lab density record digitisation
**Type:** Task | **Priority:** High

Identify where Marcy gauge and lab SG readings are recorded (paper logs, LIMS, shift reports). Establish a process to ingest these as timestamped records into the data platform. Confirm the frequency of existing validation checks and assess whether additional scheduled checks are warranted.

---

#### DMC-004-T02: DIT01 vs reference cross-validation time series
**Type:** Story | **Priority:** High

Join `CPU102-DIT01` readings (at the timestamp of each Marcy/lab reading) with the reference values. Build the signed drift series per module. Plot and review historical drift patterns to confirm whether gauge drift events are identifiable in existing data.

---

#### DMC-004-T03: Gauge drift trend detection model
**Type:** Story | **Priority:** High

Apply a trend detection method (CUSUM or Theil-Sen slope over rolling validation window) to the drift series. Define alert thresholds in terms of sustained signed drift and trend slope. Validate against any known historical calibration events.

---

#### DMC-004-T04: Controller response fingerprinting under gauge drift
**Type:** Story | **Priority:** Medium

When gauge drift is active, the density controller (`CPU102-DIC01`) will respond by adjusting `CPU102-FCV01` in the wrong direction. Characterise the secondary signal: sustained FCV01 movement correlated with an absence of corresponding density change in `DIT01`. This provides a second, independent drift indicator from the control loop behaviour alone — useful when lab readings are unavailable.

---

#### DMC-004-T05: Gauge recalibration workflow documentation
**Type:** Task | **Priority:** Medium

Document the operator procedure for: detecting the drift alert, performing an out-of-schedule Marcy gauge check, confirming drift, and initiating gauge recalibration. This is the human-in-the-loop response protocol that the analytics system supports.

---

---

### EPIC-DMC-005: Desliming Screen Water Carry-over & Wing Tank Stability

| Field | Value |
|-------|-------|
| **Type** | Epic |
| **Priority** | High |
| **Labels** | `dmc`, `desliming-screen`, `wing-tank`, `water-carry-over`, `density-instability`, `instrumentation-gap` |
| **Complexity** | CX3 — indirect signal chain; known instrumentation gap at Wing Tank |
| **Coupling** | CP2 — primary entry point for density instability (EPIC-DMC-002); feeds surging risk (EPIC-DMC-001) |
| **Risk Class** | RK2 — progressive and sustained; enters density instability chain |
| **Linked Sensors** | `CSC101-YS01`, `CSC201-YS01` (screen vibration), `CPU102-DIT01`, `CPU202-DIT01` (density), `CCY101-PIT01`, `CCY201-PIT01` (pressure), `CSU102-LIT01`, `CSU202-LIT01` (correct medium sump level) |

**Description**

Water carry-over from the desliming screen to the Wing Tank is identified in the training manual as the *primary* cause of erratic DMC density control, and is listed second in the circuit's explicit performance limitations. When excess water passes the screen decks, it dilutes correct medium in the Wing Tank, reducing density below setpoint. The downstream consequence propagates through the full density instability chain (Chain 1 in the severity register).

There is no direct Wing Tank level sensor — this is a documented instrumentation gap in the master issue list. However, carry-over conditions are detectable via correlated proxy signals: desliming screen vibration degradation (`CSC101-YS01`) combined with a downstream drop in `CPU102-DIT01` density constitutes a carry-over fingerprint. The combination of low screen vibration amplitude (indicating reduced screening efficiency) and falling density creates a statistically distinguishable multi-signal pattern.

This epic also captures the instrumentation gap recommendation: a Wing Tank level sensor would be the single highest-value instrumentation addition to the circuit.

**Business Value**
- Water carry-over is the leading process-condition cause of medium density instability — addressing detection here prevents the largest class of density excursions.
- Early carry-over detection gives operators time to intervene (adjust screen sprays, check flood box, reduce feed rate) before medium is sufficiently diluted to cause yield loss.
- The instrumentation gap recommendation (Wing Tank level sensor) has direct business value: a level sensor here would provide unambiguous carry-over detection, closing the gap that currently requires proxy inference.

**Acceptance Criteria**
- A carry-over probability signal is derived from the combination of `CSC101-YS01` vibration deviation and `CPU102-DIT01` density divergence, with a defined sensitivity/specificity on historical data.
- Alerts trigger when the carry-over signal exceeds threshold before density deviation reaches the operator intervention threshold.
- An instrumentation gap report is produced recommending Wing Tank level sensor specifications, based on the criticality analysis and current proxy signal reliability.
- The carry-over signal is validated independently for both modules.

---

**Stories / Tasks**

#### DMC-005-T01: Screen vibration and density correlation analysis
**Type:** Task | **Priority:** High

Using historical `CSC101-YS01` and `CPU102-DIT01` data, analyse the time-lagged correlation between screen vibration anomalies and subsequent density deviations. Determine the typical lag (minutes) between carry-over onset and measurable density drop. This defines the achievable early-warning lead time.

---

#### DMC-005-T02: Carry-over fingerprint definition and labelling
**Type:** Story | **Priority:** High

Define the carry-over event fingerprint: (a) `CSC101-YS01` vibration amplitude declining below a threshold, combined with (b) `CPU102-DIT01` falling below setpoint in the subsequent lag window. Identify and label historical instances. Distinguish from other density drop causes (pump wear, gauge drift) using the secondary signals available.

---

#### DMC-005-T03: Multi-signal carry-over detection model
**Type:** Story | **Priority:** High

Build the carry-over detection model combining vibration and density signals with `CSU102-LIT01` correct medium sump level (level drops as dilute medium enters the Wing Tank). Evaluate rule-based vs statistical (CUSUM / rolling z-score) approaches. Validate on labelled dataset from T02.

---

#### DMC-005-T04: Wing Tank instrumentation gap report
**Type:** Task | **Priority:** High

Document the Wing Tank level sensor gap formally: tag identified as missing in the master issue list, criticality rationale (Wing Tank level is the direct carry-over indicator and the signal that determines pump cavitation risk), recommended sensor specification (level transmitter type, range, fail-safe mode), and estimated detection improvement vs current proxy approach. Produce as a formal recommendation document for engineering review.

---

#### DMC-005-T05: Desliming screen health scoring
**Type:** Story | **Priority:** Medium

Develop a continuous screen health score from `CSC101-YS01` vibration amplitude and frequency trends. Score degradation over a shift to provide leading-indicator maintenance advisory before carry-over reaches detectable levels in downstream density. Integrate with the screen vibration existing interlock context to avoid duplicate alarms.

---

#### DMC-005-T06: Carry-over alerting with operator guidance
**Type:** Task | **Priority:** Medium

Define the operator response to a carry-over alert: check flood box and screen spray pressure, inspect screen panels, consider feed rate reduction. Implement alert with recommended action embedded. Link to the density control monitoring alert (EPIC-DMC-002) so both fire together when the carry-over-to-density chain is active.

---

---

## Cross-Epic Dependency Map

```
EPIC-DMC-004 (Gauge Drift)
        │
        ▼
EPIC-DMC-002 (Density Stability) ◄─── EPIC-DMC-005 (Water Carry-over)
        │
        ▼
EPIC-DMC-001 (Cyclone Surging) ◄─────────────────────────────┐
        │                                                        │
        ▼                                                        │
EPIC-DMC-003 (Feed Pressure)                        [Feedback loop — surging worsens
                                                      carry-over via screen overload]
```

All four Tier 1/2 epics converge at EPIC-DMC-002 (density stability). A density control monitoring capability is therefore the prerequisite common to the full detection program. Recommended sequencing:

1. **Phase 1 (instrumentation foundation):** EPIC-DMC-004 (gauge drift cross-validation) + EPIC-DMC-005-T04 (Wing Tank instrumentation gap report)
2. **Phase 2 (primary detection):** EPIC-DMC-002 (density control stability) + EPIC-DMC-003 (feed pressure degradation)
3. **Phase 3 (loop detection):** EPIC-DMC-001 (cyclone surging — requires Phase 2 signals as inputs)

---

## Witan Complexity Markers (for planning and gating)

| Epic | CX | CP | DR | EV | PP | RK |
|------|----|----|----|----|----|----|
| DMC-001 Surging | CX3 | CP2 | DR2 | EV3 | PP2 | RK3 |
| DMC-002 Density | CX3 | CP3 | DR2 | EV3 | PP2 | RK3 |
| DMC-003 Pressure | CX2 | CP2 | DR1 | EV2 | PP1 | RK3 |
| DMC-004 Gauge | CX2 | CP3 | DR1 | EV2 | PP1 | RK3 |
| DMC-005 Carry-over | CX3 | CP2 | DR2 | EV3 | PP1 | RK2 |

*Marker legend: CX=ComplexityClass (0–4), CP=CouplingClass (0–3), DR=DeterminismRisk (0–3), EV=EvidenceBurden (0–4), PP=ParallelProfile (0–3), RK=RiskClass (0–3)*
