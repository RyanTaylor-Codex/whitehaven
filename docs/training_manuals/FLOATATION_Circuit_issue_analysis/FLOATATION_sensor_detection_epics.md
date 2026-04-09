# Flotation Circuit — Sensor-Detectable Issue Epics
**Project:** Whitehaven Plant KPI & Optimisation Platform
**Circuit:** Flotation (Microcel / Coal Thickener / Disc Filters)
**Created:** 2026-04-10
**Method:** Witan — structured issue analysis with sensor detectability scoring

---

## Issue Screening Summary

Ten high-severity issues from the Flotation Circuit severity register were evaluated against three criteria:
1. **Sensor coverage** — are the relevant signals already instrumented?
2. **Early detection potential** — can degradation be observed before it reaches a critical threshold?
3. **Bang for buck** — does early detection prevent outsized yield or cost consequences?

| # | Issue | Tier | Key Sensors | Early Detection? | Bang for Buck | Selected |
|---|-------|------|-------------|-----------------|---------------|----------|
| 1 | CPU007 underflow pump failure — filter feed halts, thickener bogging chain | T1 | CPU007-DIT01, CPU007-FIT01, CSB010-LIT01 | Yes — flow/density drop + thickener level trending | Highest: single SPOF for entire dewatering circuit | ✓ |
| 2 | Cell level excursions (Larox valve / PT fouling) — high-ash product or froth collapse | T2/T3 | CFC001–6-LIC01, LCV01 positions | Yes — level deviation detectable; alarms are display-only only | 6 parallel cells; any sustained excursion is direct R loss | ✓ |
| 3 | Air supply failure (manifold, FCV, compressor) — flotation collapses per module | T1/T2 | CCO001–6-FIC01, CAR003/CAR004 pressure | Yes — FIC drop or FCV failure visible immediately | Tier 1 common-cause: all cells on a module simultaneously | ✓ |
| 4 | Clarified water filter blockage (CFI005/CFI006) — wash water starved circuit-wide | T2 | CFC001–6-FIT01, deaeration spray pressure | Yes — total wash water flow decline measurable before R falls | Dual-circuit Chain B: all 6 Microcels + thickener simultaneously | ✓ |
| 5 | Flodose sensor fouling → flocculant overdose → thickener bogging (Chain A) | T2/T3 | CTH002-CLA001, CPU007-DIT01, CTH002-QIC01 | Partial — indirect via rake torque + density trends | Progressive/silent; endpoint is full production stop | ✓ |
| 6 | Feed particle oxidation — R collapses, all reagents ineffective | T1 | No direct sensor; froth visual only | No — no continuous sensor exists | Highest severity but not senseable from current tag set | — |
| 7 | Diesel dosing pump failure — circuit-wide collector loss | T2 | No flow transmitter on diesel lines | No — no installed flow measurement | High severity; requires instrument addition before detection epic is viable | — |
| 8 | Cooling water pump CPU023 failure — vacuum pump trip, both disc filters down | T1 | Vacuum sensors, filter interlocks | Limited — only detectable at failure point | Covered as downstream cascade of EPIC-FLOAT-003 (dewatering protection) | — |
| 9 | Automatic sampler failure — circuit operated blind | T3 | Sampler status tags (DCS) | Yes — status signal available | Cross-cutting enabler; addressed as instrumentation gap in all epics | — |
| 10 | Filter cloth (bag) tears — clean coal lost to filtrate recirculation | T2 | No direct continuous sensor | No — only periodic visual inspection | Requires a separate inspection program; not senseable continuously | — |

**Issues 6–10 rationale for deferral:**
- Issue 6 (feed oxidation): highest severity but no continuous sensor on current tag set — requires ORP/pH transmitter on feed launders as a prerequisite.
- Issue 7 (diesel dosing): no installed flow measurement; instrument gap must be closed before a detection epic is viable.
- Issue 8 (cooling water / CPU023): cascade consequence of disc filter/dewatering failures; captured as downstream risk within EPIC-FLOAT-003.
- Issue 9 (sampler failure): sampler status is a single DCS tag; the detection is trivial but the *consequence* (circuit operated blind) is captured as a data quality gate in all five epics.
- Issue 10 (filter cloth tears): progressive worsening detected only by visual inspection of filtrate turbidity; not continuously senseable without filtrate turbidity instrument.

---

## Selected Epics

---

### EPIC-FLOAT-001: Microcel Cell Level Integrity Monitoring

| Field | Value |
|-------|-------|
| **Type** | Epic |
| **Priority** | Critical |
| **Labels** | `flotation`, `microcel`, `level-control`, `larox-valve`, `pressure-transmitter`, `recovery` |
| **Complexity** | CX3 — six parallel cells; failure modes include PT fouling, LCV mechanical failure, and alarm-only protection gap |
| **Coupling** | CP2 — coupled to EPIC-FLOAT-004 (wash water: high level + wash water deficiency compounds ash rise) |
| **Risk Class** | RK3 — feedback loop risk; display-only alarms mean operator response time is the only safeguard |
| **Linked Sensors** | `CFC001-LIC01`, `CFC002-LIC01`, `CFC003-LIC01`, `CFC004-LIC01`, `CFC005-LIC01`, `CFC006-LIC01`, `CFC001-LCV01`, `CFC002-LCV01`, `CFC003-LCV01`, `CFC004-LCV01`, `CFC005-LCV01`, `CFC006-LCV01` |

**Description**

Cell pulp level is the primary control variable for each Microcel. Froth depth must stay within a narrow band: above 1.2 m, froth collapses and coal is lost to tails; below the froth zone, high-ash gangue floods the product launder. All four alarm states (high, high-high, low, low-low) on all six LIC controllers are **display-only** — the system takes no automatic corrective action. This is explicitly noted in the training manual as a design gap.

Two independent failure pathways cause level excursions without generating their own dedicated alarm:
1. **Larox pinch valve (LCV) mechanical failure** — sleeve wear or actuator failure drives the tails discharge valve to a fixed position; pulp floods or drains without a primary equipment alarm.
2. **Pressure transmitter (PT) fouling or drift** — if the PT migrates above the froth-liquid interface, the calculated density and level become unreliable; the LCV responds to a false signal; the actual level drifts while the controller reads "on-setpoint."

Because all alarms are display-only and six cells run in parallel, high-workload periods can sustain multiple simultaneous off-spec cells without operator correction. The LIC signal itself is the detection pathway — the question is whether the *behaviour* of the LIC (rate of change, variance, deviation from the other five cells) can provide earlier warning than a single threshold alarm.

**Business Value**
- Each cell operating at the wrong level loses either yield (low level, froth collapse) or product quality (high level, high-ash concentrate). Sustained excursion across even two of six cells is a measurable shift-level R loss.
- Pressure transmitter fouling is a progressive/silent failure — it can operate for an extended period before the level drift becomes obvious from the froth appearance.
- Detecting an LCV failure mode (stuck open vs. stuck closed) from the LIC behaviour pattern enables faster, targeted diagnosis compared to waiting for visual confirmation.

**Acceptance Criteria**
- Per-cell level deviation is tracked continuously against the cell's own running baseline and against the five-cell fleet average; a statistically significant outlier cell triggers an alert before any alarm setpoint is crossed.
- LCV mechanical failure mode (stuck-open signature: sustained falling level without operator setpoint change; stuck-closed: sustained rising level) is classified and distinguished from normal control action.
- PT fouling or drift is detected via the characteristic signature: LIC reads stable on-setpoint while surrounding cells deviate, and the LCV response is inconsistent with expected control behaviour.
- All six cells are monitored independently with per-cell alert states; the system can distinguish a single-cell anomaly from a circuit-wide excursion (which would indicate a feed or wash water root cause, not a cell-level instrument failure).

---

**Stories / Tasks**

#### FLOAT-001-T01: Cell level signal audit and baseline characterisation
**Type:** Task | **Priority:** High

Confirm availability and sampling rate of all six `CFC00X-LIC01` signals and corresponding `CFC00X-LCV01` valve position signals in the silver layer. Establish the normal operating distribution (mean, variance, typical setpoint band) for each cell at steady-state production. Document the existing alarm setpoints and whether any have been modified from design values. Confirm the three-cell module split (cells 1-3 and 4-6) to inform per-module vs per-cell alerting design.

---

#### FLOAT-001-T02: Level excursion event labelling
**Type:** Task | **Priority:** High

From historical `CFC00X-LIC01` records, identify periods where one or more cells were operating outside the normal froth-depth band (>1.2 m or low setpoint equivalent). Cross-reference with AMPLA operator logs or shift reports to label the root cause where possible (LCV fault, PT fouling, operator setpoint change, feed rate upset). Produce a labelled event dataset for model development. Note: if sampler data (ash values) is available for the same periods, flag whether the level excursion correlated with a measurable ash or yield change.

---

#### FLOAT-001-T03: Inter-cell level divergence detector
**Type:** Story | **Priority:** High

Develop a rolling inter-cell divergence metric: the signed deviation of each cell's LIC reading from the six-cell fleet mean at each timestep. An individual cell showing sustained divergence (e.g., >X% of fleet mean for >Y minutes) while the others are stable constitutes a cell-specific anomaly. Calibrate X and Y thresholds from the event dataset in T02 to minimise false positives during feed rate changes (which affect all cells simultaneously and should not trigger a cell-specific alert).

---

#### FLOAT-001-T04: LCV failure mode classifier
**Type:** Story | **Priority:** High

Using LIC01 and LCV01 position signals together, build a classifier for the two primary valve failure modes. Stuck-open signature: LCV01 at or near 100% with LIC01 still falling (controller cannot close further). Stuck-closed signature: LCV01 at or near 0% with LIC01 still rising. Distinguish these from normal control action using the rate of LIC change vs the expected LCV response time. Validate against any known historical valve failure events.

---

#### FLOAT-001-T05: Pressure transmitter fouling detection
**Type:** Story | **Priority:** Medium

Characterise the PT fouling signature: LIC reads stable on-setpoint while the LCV01 position is not tracking the expected control response (i.e., level is reportedly stable but LCV is not moving as it should). Cross-validate against adjacent cells and against wash water flows — if wash water is steady and other cells are behaving normally, a "frozen" or slowly drifting LIC with decoupled LCV response is the PT fouling fingerprint. Define a threshold for the control-response decoupling metric that triggers a calibration advisory.

---

#### FLOAT-001-T06: Alerting and operator display integration
**Type:** Task | **Priority:** Medium

Integrate per-cell level anomaly, LCV failure mode, and PT fouling alerts into the plant operator dashboard. Display current level status for all six cells with deviation-from-fleet-mean highlighted. Define three escalation levels: advisory (single cell diverging), warning (LCV fault mode classified), critical (level outside froth-collapse threshold with no auto-response). Document recommended operator response for each alert level and link to the existing alarm setpoints for context.

---

---

### EPIC-FLOAT-002: Air Supply System Health Monitoring

| Field | Value |
|-------|-------|
| **Type** | Epic |
| **Priority** | Critical |
| **Labels** | `flotation`, `microcel`, `air-supply`, `compressor`, `fic`, `manifold`, `tier-1` |
| **Complexity** | CX3 — six cells per module; common manifold creates common-cause failure path; FIC reading can be on-setpoint while actual sparger delivery is wrong |
| **Coupling** | CP2 — coupled to EPIC-FLOAT-001 (cell level: air delivery directly determines bubble regime and level stability) |
| **Risk Class** | RK3 — Tier 1 common-cause: manifold failure collapses flotation across a full module simultaneously |
| **Linked Sensors** | `CCO001-FIC01`, `CCO002-FIC01`, `CCO003-FIC01`, `CCO004-FIC01`, `CCO005-FIC01`, `CCO006-FIC01`, `CCO001-FCV01` through `CCO006-FCV01`, `CAR003` (Module 1 receiver pressure), `CAR004` (Module 2 receiver pressure) |

**Description**

Air delivery to each Microcel sparger is the primary bubble generation mechanism. All six cells on a module share a common air manifold fed by three compressors (CCO001–003 for Module 1, CCO004–006 for Module 2). This architecture creates a Tier 1 common-cause failure: any manifold blockage, burst, or inadvertently closed isolation valve cuts air to all Microcels on that module simultaneously, with flotation collapsing within seconds.

Below the manifold level, per-cell failure modes include:
- **FIC/FCV failure** — FIC driving FCV fully closed (zero sparging) or fully open (turbulence, froth destruction, high-ash entrainment)
- **Compressor trip** — reduced manifold pressure; FIC setpoints unachievable
- **Pressure compensation logic failure** — FIC reads on-setpoint while actual sparger delivery is materially different (failed receiver pressure signal corrupts the feedforward correction)
- **Manual air isolation valve partially closed** — FIC cannot detect downstream restriction; reads on-setpoint while actual flow is reduced

The critical diagnostic challenge is that the FIC reading is not a reliable indicator of actual sparger delivery — a pressure compensation failure or a partially closed isolation valve allows the FIC to report a valid value while true air delivery is wrong. Monitoring receiver pressure (`CAR003/CAR004`) alongside the FIC provides the cross-validation needed to detect this class of silent failure.

**Business Value**
- Tier 1 risk: a single common air manifold failure halts flotation for an entire module simultaneously, with no installed redundancy.
- FIC-on-setpoint with degraded actual delivery is the most insidious failure mode — it provides false confidence that the air system is operating correctly while recovery is falling.
- Compressor trip is immediately detectable via FIC drop; the value of this epic is primarily in detecting the *silent* failures that look like normal operation.

**Acceptance Criteria**
- Receiver pressure (`CAR003`, `CAR004`) is monitored continuously with a sustained low-pressure alert that distinguishes compressor trip (rapid pressure drop across all cells) from single-cell FCV failure (only one FIC deviates).
- A pressure-FIC consistency check is implemented per cell: when `CAR00X` pressure is outside normal band but `CCO00X-FIC01` reads on-setpoint, a compensation-logic failure alert is triggered.
- Common-mode air loss detection (all FIC values on a module falling simultaneously) is distinguished from individual cell failures and generates a module-level critical alert.
- FCV failure mode (stuck-open: FIC above setpoint + high cell-level excursion; stuck-closed: FIC near zero + level falling) is classifiable from combined FIC and LIC signals.

---

**Stories / Tasks**

#### FLOAT-002-T01: Air system signal audit
**Type:** Task | **Priority:** High

Confirm silver layer availability and sampling rates for all six `CCO00X-FIC01` and `CCO00X-FCV01` signals, and for `CAR003` and `CAR004` receiver pressure. Document the normal operating range for receiver pressure on each module and the FIC setpoint ranges used in current operation. Identify whether compressor trip events are recorded in AMPLA and whether pressure compensation setpoints are stored in the historian as metadata.

---

#### FLOAT-002-T02: Air delivery anomaly event labelling
**Type:** Task | **Priority:** High

From historical FIC01 and receiver pressure records, identify: (a) single-cell FCV failure events (one FIC deviates, others stable), (b) compressor trip events (manifold pressure falls, multiple FICs under-deliver), (c) suspected pressure compensation failures (FIC on-setpoint, receiver pressure anomalous). Cross-reference with AMPLA downtime records. Label event types and durations. Note cases where the FIC appeared normal but froth behaviour (from operator logs) indicated under-aeration.

---

#### FLOAT-002-T03: Receiver pressure vs FIC consistency monitoring
**Type:** Story | **Priority:** High

Build a continuous consistency check: at each timestep, compare the six `CCO00X-FIC01` readings against the module receiver pressure from `CAR003`/`CAR004`. Define the expected FIC range at each receiver pressure level (baseline from clean-period data). When the receiver pressure drops but FIC readings remain on-setpoint, flag a pressure compensation failure candidate. When receiver pressure is normal but one FIC drops to zero, flag a cell-level FCV failure.

---

#### FLOAT-002-T04: Common-mode module air loss detection
**Type:** Story | **Priority:** High

Detect the Tier 1 common-cause failure: all three (or all six) FIC values on a module falling simultaneously, combined with receiver pressure dropping. Distinguish this from a coordinated operator air rate reduction (which would occur at a setpoint change event). Implement a module-level critical alert with a response time target of <60 seconds from onset. Define the recovery signal (all FICs returning to setpoint and receiver pressure recovering) to confirm loop exit.

---

#### FLOAT-002-T05: FCV failure mode classifier
**Type:** Story | **Priority:** Medium

Using `CCO00X-FIC01` and `CCO00X-FCV01` position signals together, classify the per-cell FCV failure modes: stuck-open (FIC reads above setpoint; cross-check with CFC00X-LIC01 for resulting turbulence signature) and stuck-closed (FIC reads near zero despite commanded setpoint). Validate against any known historical FCV replacement records or operator-noted air anomalies.

---

#### FLOAT-002-T06: Sparger blockage proxy detection
**Type:** Story | **Priority:** Low

Sparger blockage reduces effective bubble area without triggering any FIC alarm (FIC reads on-setpoint; actual bubble flux is reduced). Characterise the indirect signature: normal FIC, normal receiver pressure, but cell LIC showing a drift toward high level (less bubble lift reduces level maintenance). Develop a multi-signal rule combining stable FIC + stable receiver pressure + anomalous LIC trend as a sparger-blockage candidate signal. Note high false-positive risk; alert as advisory only, requiring operator visual confirmation.

---

---

### EPIC-FLOAT-003: CPU007 Underflow Pump Health & Dewatering Circuit Protection

| Field | Value |
|-------|-------|
| **Type** | Epic |
| **Priority** | Critical |
| **Labels** | `flotation`, `cpu007`, `underflow-pump`, `thickener`, `dewatering`, `spof`, `tier-1` |
| **Complexity** | CX3 — single equipment failure triggers multi-section cascade: thickener, disc filters, and flotation all affected simultaneously |
| **Coupling** | CP3 — tightly coupled to thickener bogging chain (EPIC-FLOAT-005) and disc filter circuit; CPU007 failure is the initiating event for Chain C |
| **Risk Class** | RK3 — Tier 1 catastrophic; no installed standby pump; endpoint is full circuit yield → 0 |
| **Linked Sensors** | `CPU007-DIT01`, `CPU007-FIT01`, `CSB010-LIT01`, `CTH002-QIC01` (rake torque), `CFI001-FSV01`, `CFI002-FSV01` |

**Description**

CPU007 is the single underflow pump for the coal thickener (CTH002). It is the only continuous path for dewatered solids to reach the disc filters. There is no installed standby. On CPU007 trip:
1. Both filter feed valves (CFI001-FSV01 and CFI002-FSV01) close immediately — disc filter production halts.
2. Flotation product continues to report to the feed tank CTK002 and thickener CTH002 — the thickener bed builds.
3. If the outage is prolonged, rake torque (CTH002-QIC01) rises, the rake is raised to high-high, and a full thickener bogging event follows — requiring complete circuit shutdown and recovery.
4. All flotation product must divert to the tailings thickener — total circuit yield approaches zero.

The training manual identifies CPU007 failure as *the highest-consequence single-equipment failure in the circuit.* The detection case is strong: `CPU007-FIT01` (flow) and `CPU007-DIT01` (density) together provide unambiguous early warning. The value of this epic is building a predictive health signal *before* failure, using flow-density trending and motor current as leading indicators, rather than detecting the failure only at the trip point.

**Business Value**
- CPU007 trip immediately stops all dewatering production and initiates a potential bogging event — the maximum-consequence single-equipment failure in the flotation circuit.
- Trending motor current vs. delivered density/flow over time identifies pump wear before it reaches a trip-inducing state, converting reactive emergency maintenance into a planned pump change-out.
- Detecting the early stages of the thickener bed build (CSB010-LIT01 rising while CPU007 flow appears normal) provides an earlier warning of dewatering system stress than waiting for a CPU007 trip.

**Acceptance Criteria**
- `CPU007-FIT01` and `CPU007-DIT01` are monitored continuously; a flow or density drop below threshold triggers an immediate alert distinguishing pump trip from process transient (brief excursion vs. sustained step-change).
- A pump health index is derived from the ratio of delivered flow/density to motor current (or VSD speed if available); a statistically significant degrading trend triggers a maintenance advisory at least one shift before the pump reaches a trip-risk state.
- Thickener level `CSB010-LIT01` is tracked against its normal operating band; a rising level trend combined with normal CPU007 operation flags an impending overflow risk *before* filter feed valves are required to close.
- The post-trip thickener build rate (rate of rake torque rise after CFI001/CFI002 closure) is monitored to predict time-to-bog and escalate to a critical alert if recovery is not initiated within a defined window.

---

**Stories / Tasks**

#### FLOAT-003-T01: CPU007 and thickener signal audit
**Type:** Task | **Priority:** High

Confirm silver layer availability of `CPU007-FIT01`, `CPU007-DIT01`, `CSB010-LIT01`, `CTH002-QIC01`, and `CFI001-FSV01`/`CFI002-FSV01` status signals. Identify whether CPU007 motor current or VSD speed is available as a historian tag. Document normal operating ranges for all signals. Confirm the filter feed valve closure interlock logic — specifically the density threshold that triggers automatic closure — so alert thresholds are set upstream of the interlock.

---

#### FLOAT-003-T02: CPU007 trip event labelling
**Type:** Task | **Priority:** High

From `CPU007-FIT01` and AMPLA downtime records, identify all historical CPU007 trip events. For each event, record: pre-trip flow and density trends, motor current behaviour if available, thickener level at trip time, duration of outage, and whether a bogging event followed. This dataset is the ground truth for the pump health model and the thickener build-rate classifier.

---

#### FLOAT-003-T03: Pump health degradation model
**Type:** Story | **Priority:** High

Using clean-period data, establish the expected relationship between pump speed (or motor current) and delivered flow/density at each operating point. Build a rolling pump efficiency index (actual delivered flow × density / expected at current speed). A sustained declining trend in this index is the primary wear indicator. Define the advisory threshold from the event dataset — specifically, what efficiency index value preceded known trip events.

---

#### FLOAT-003-T04: Thickener level and rake torque trend monitoring
**Type:** Story | **Priority:** High

Build a combined thickener stress signal from `CSB010-LIT01` (level rising) and `CTH002-QIC01` (rake torque rising). Define normal operating bands for both signals. A co-elevation of both signals (level rising AND torque rising) indicates bed build is already in progress, regardless of whether CPU007 has tripped. This catches the scenario where CPU007 is running but underperforming — too little throughput to keep pace with thickener feed. Implement graduated alerts: advisory (one signal elevated), warning (both elevated), critical (level approaching overflow or torque approaching high-high setpoint).

---

#### FLOAT-003-T05: Post-trip thickener build-rate alarm
**Type:** Task | **Priority:** High

On confirmed CPU007 trip (FIT01 drops to zero), immediately activate a thickener build-rate timer using `CSB010-LIT01`. The rate of level rise (m/hour) determines the time window before a bogging event becomes likely. Define escalation thresholds: if the level rise rate exceeds X m/hour, escalate to critical and trigger an operator response prompt to initiate emergency thickener bypass or divert flotation feed. This converts a time-blind alarm into a rate-of-change-aware critical alert.

---

#### FLOAT-003-T06: Disc filter restart interlock awareness
**Type:** Task | **Priority:** Medium

After a CPU007 trip, the disc filter restart is blocked if the seal sump falls below 1 m (low-level interlock). Monitor seal sump level during any CPU007 outage period so that operators can manage seal water before it reaches the restart-blocking threshold. Link this alert to the CPU007 trip alert as a mandatory secondary check — "CPU007 tripped: check seal sump level before restart."

---

---

### EPIC-FLOAT-004: Wash Water System Integrity Monitoring

| Field | Value |
|-------|-------|
| **Type** | Epic |
| **Priority** | High |
| **Labels** | `flotation`, `wash-water`, `clarified-water`, `cfi005`, `cfi006`, `microcel`, `chain-b` |
| **Complexity** | CX3 — shared supply line failure degrades both Microcel ash washing and deaeration tank froth breaking simultaneously (Chain B); assumed constant in current calculation masks early-stage deficiency |
| **Coupling** | CP2 — coupled to EPIC-FLOAT-001 (cell level: low wash water allows high-ash froth at correct level) and thickener (aerated feed impairs settling) |
| **Risk Class** | RK2 — severe and sustained; circuit-wide when both CFI005/CFI006 block; self-reinforcing via aerated thickener overflow |
| **Linked Sensors** | `CFC001-FIT01`, `CFC002-FIT01`, `CFC003-FIT01`, `CFC004-FIT01`, `CFC005-FIT01`, `CFC006-FIT01` |

**Description**

All six Microcels share a common clarified water supply routed through filters CFI005 and CFI006. A blockage or wear event on this shared supply simultaneously:
1. Reduces wash water to all six Microcels below the 150 m³/h threshold — high-ash slimes are not displaced from the froth, raising concentrate ash `ca` circuit-wide.
2. Reduces deaeration tank (CTK002-CSY001) spray bar pressure — froth entering the thickener is not broken, causing aerated feed to CTH002, impairing settling, and raising overflow turbidity.
3. The contaminated overflow is recirculated as wash water to the Microcels — **a self-reinforcing degradation loop (Chain B).**

A compounding problem: the existing wash water alarm uses a calculated total that subtracts an assumed spray flow of **73 m³/h as a fixed constant**. Spray nozzle wear or partial blockage changes actual consumption without any signal, corrupting the 80% alarm threshold. The alarm can indicate normal wash water delivery while actual flow to the Microcels is below the 150 m³/h threshold.

There is also a 5-minute alarm delay on the low-flow alarm, meaning up to 5 minutes of high-ash froth product can report to the deaeration tank before any alert fires.

**Business Value**
- CFI005/CFI006 blockage is a single root cause that simultaneously degrades product ash and thickener performance circuit-wide — the highest-multiplier per-failure event in the flotation section.
- Replacing the fixed 73 m³/h constant assumption with directly measured individual cell wash water flows closes the detection gap that currently allows the system to report "normal" while actual delivery is deficient.
- Detecting the early stage of the self-reinforcing Chain B loop (aerated thickener overflow returning to Microcels) enables intervention before it becomes self-sustaining.

**Acceptance Criteria**
- Per-cell wash water flow (`CFC00X-FIT01`) is monitored continuously against a defined per-cell minimum; a multi-cell simultaneous drop (consistent with a shared supply restriction) is distinguished from a single-cell FCV failure.
- The 73 m³/h assumed spray constant is replaced or supplemented with a direct flow measurement or balance check — the monitoring system flags when the assumed-total vs actual-cell-sum discrepancy exceeds a defined threshold.
- A Chain B activation signal is defined: simultaneous drop in per-cell wash water flows combined with a rising thickener overflow turbidity (if available) or rising thickener level — indicating that aerated feed is entering CTH002.
- The 5-minute alarm delay window is explicitly tracked: when a wash water reduction event begins, the system records the duration of the pre-alarm window and includes it in shift reporting as a "detection lag" KPI.

---

**Stories / Tasks**

#### FLOAT-004-T01: Wash water signal audit and assumed-constant gap analysis
**Type:** Task | **Priority:** High

Confirm availability of all six `CFC00X-FIT01` signals in the silver layer. Document the current wash water alarm calculation — specifically, confirm the 73 m³/h constant and whether any direct spray bar flow measurement exists. Identify whether deaeration tank (CTK002-CSY001) spray bar pressure or flow is instrumented. Quantify the detection gap: what minimum per-cell flow could the circuit sustain before the existing 80% threshold alarm fires, given the fixed constant assumption?

---

#### FLOAT-004-T02: Wash water deficiency event labelling
**Type:** Task | **Priority:** High

From historical `CFC00X-FIT01` records, identify events where total or per-cell wash water dropped below expected levels. Cross-reference with any available product ash records or operator logs noting high-concentrate ash. Label multi-cell simultaneous drops (shared supply root cause: CFI005/CFI006) separately from single-cell drops (per-cell FCV failure). Note the time lag between flow reduction and any observable quality change in the ash data.

---

#### FLOAT-004-T03: Multi-cell simultaneous flow drop detector
**Type:** Story | **Priority:** High

Build a detection rule that distinguishes a shared supply event (all cells dropping together, consistent with a CFI005/CFI006 restriction) from a single-cell FCV failure (one cell drops, others stable). Use the inter-cell flow deviation metric — similar in structure to the inter-cell level detector in EPIC-FLOAT-001-T03. Define the threshold for "multi-cell simultaneous": what correlation threshold across cells over what time window constitutes a shared supply event?

---

#### FLOAT-004-T04: Assumed spray constant validation check
**Type:** Story | **Priority:** Medium

Build an ongoing balance check: compare the alarm-system's calculated total wash water (sum of cell FIT01 readings + assumed 73 m³/h) against the pump discharge flow (CPU009/CPU010 if instrumented) or against an independent total flow measurement where available. Track the residual (balance − assumed) over time. A growing residual indicates that the assumed constant is no longer accurate. Generate an advisory when the residual exceeds ±20% of the assumed 73 m³/h.

---

#### FLOAT-004-T05: Chain B activation signal
**Type:** Story | **Priority:** Medium

Define a composite Chain B activation signal: simultaneous reduction in total Microcel wash water (from T03) combined with either (a) rising thickener overflow turbidity (if CTH002 overflow has a turbidity or density signal) or (b) rising thickener level (`CSB010-LIT01`) without a corresponding CPU007 issue. The co-elevation of both signals indicates that aerated or poorly settled feed is entering the thickener, confirming the self-reinforcing loop is active. Alert at the point where both conditions are simultaneously present.

---

#### FLOAT-004-T06: Detection lag KPI reporting
**Type:** Task | **Priority:** Low

Implement shift-level reporting of the wash water detection lag: for each wash water reduction event, record the start time (first FIT01 deviation), the alarm trigger time (when the DCS 80% alarm fires or would fire), and the measured lag in minutes. Report this as a circuit performance KPI — it quantifies how much "under-washed concentrate window" exists in current operation and provides the business case for eliminating the fixed constant assumption.

---

---

### EPIC-FLOAT-005: Thickener Flodose Health & Bogging Prevention

| Field | Value |
|-------|-------|
| **Type** | Epic |
| **Priority** | High |
| **Labels** | `flotation`, `thickener`, `flodose`, `flocculant`, `bogging`, `chain-a`, `silent-failure` |
| **Complexity** | CX3 — progressive/silent failure chain; Flodose signal is the corrupted input; rake torque and density are the indirect observable outputs |
| **Coupling** | CP2 — coupled to EPIC-FLOAT-003 (CPU007: thickener bed build path is shared); Flodose failure accelerates the bogging chain independently of CPU007 |
| **Risk Class** | RK3 — silent onset; endpoint is full thickener shutdown and circuit yield → 0; feedback loop reinforces itself once active |
| **Linked Sensors** | `CTH002-CLA001` (Flodose turbidity sensor), `CPU007-DIT01` (underflow density), `CTH002-QIC01` (rake torque), `CPU043` / `CPU044` dosing pump speed signals |

**Description**

Chain A — the Flodose bogging chain — is the primary *silent progressive* failure pathway to full circuit shutdown:

```
Flodose sensor fouled by floc gels
  → False underflocculation signal
    → CPU043/CPU044 driven to 100%
      → Floc overdose → compacted bed, elevated moisture
        → Filter cake moisture rises → filter throughput falls
          → Thickener bed builds (more in than out)
            → Rake torque rises → CTH002-QIC01 raises rake
              → Bed pressure transmitter unreliable → no reliable inventory signal
                → BOGGING EVENT → full thickener shutdown
```

A feedback loop reinforces the chain: the over-flocculated bed traps more water → underflow density reads lower → cascade control reduces CPU007 speed → less material removed → bed builds faster → torque rises faster.

The Flodose sensor (CTH002-CLA001) produces the only direct flocculation measurement. When it fouls with floc gels, it outputs a false low settling signal that cannot be distinguished from genuine underflocculation without an independent reference. The training manual specifies a clear calibration quality criterion — Wedgewood turbidity readout 0–2 = excellent, 3–10 = calibrate — but calibration depends entirely on operator discipline with no instrument alarm.

**Business Value**
- The bogging endpoint is full thickener shutdown and total circuit yield loss — equivalent severity to a CPU007 trip but with a longer, preventable onset.
- The Flodose fault is preventable: systematic tracking of the Wedgewood calibration readings over time converts a discipline-dependent task into a tracked, alertable signal.
- Detecting the early stages of Chain A (CPU043/044 dosing pumps driven toward 100%, underflow density trend changing) enables corrective action before bed compaction becomes irreversible.

**Acceptance Criteria**
- Flodose probe calibration quality (Wedgewood readout, where digitised) is tracked over time; a sustained reading in the 3–10 range generates a calibration advisory before the over-dosing consequence becomes measurable in density or torque.
- Dosing pump speed (`CPU043`/`CPU044`) is monitored continuously; sustained operation near 100% combined with stable or rising underflow density (excluding feed transients) is flagged as a Flodose-fouling candidate signal.
- Rake torque (`CTH002-QIC01`) is trended against its normal operating band; a sustained upward trend — especially when correlated with rising dosing pump output — generates a bogging precursor alert before the rake is raised to high-high.
- The feedback loop activation is detectable: falling underflow density (`CPU007-DIT01`) → falling CPU007 speed → falling throughput → rising level/torque. When this pattern is present simultaneously, a "Chain A active" alert is generated.

---

**Stories / Tasks**

#### FLOAT-005-T01: Thickener control signals audit
**Type:** Task | **Priority:** High

Confirm silver layer availability of `CTH002-CLA001` (Flodose turbidity output), `CPU043`/`CPU044` dosing pump speed signals, `CPU007-DIT01` (underflow density), `CTH002-QIC01` (rake torque), and thickener bed level (if instrumented separately from CSB010-LIT01). Document normal operating ranges for all signals. Identify whether Wedgewood calibration readings are recorded digitally anywhere (DCS historian, LIMS, shift reports). Confirm the cascade control structure: what signal drives CPU043/044 speed, and what setpoint determines the upper 100% limit.

---

#### FLOAT-005-T02: Flodose fouling and bogging event labelling
**Type:** Task | **Priority:** High

From `CPU043`/`CPU044` speed records and `CPU007-DIT01` density records, identify historical periods where dosing pumps were sustained at or near 100% without a corresponding recovery in Flodose turbidity output. Cross-reference with any AMPLA records of thickener bogging events or maintenance records for Flodose probe cleaning. Label each identified event with: onset time, duration at high dosing, whether density deviated, whether rake torque elevated, and outcome (recovered without bog, or bogged). This dataset is the ground truth for all Chain A detection models.

---

#### FLOAT-005-T03: Dosing pump saturation detector
**Type:** Story | **Priority:** High

Build a continuous alert for sustained dosing pump saturation: `CPU043` or `CPU044` at or above 95% speed for more than X minutes, where X is calibrated from the event dataset in T02. Distinguish genuine underflocculation (where saturation is a correct control response to a feed step change) from Flodose fouling (where saturation persists without improvement in the Flodose turbidity signal). The key diagnostic: if the pump is at 100% but the Flodose turbidity output is not improving, the sensor is likely fouled rather than the process genuinely underflocculated.

---

#### FLOAT-005-T04: Underflow density and CPU007 speed cascade detection
**Type:** Story | **Priority:** High

Implement detection of the feedback loop reinforcement: `CPU007-DIT01` falling below target band → cascade control reducing CPU007 speed → reduced throughput → `CSB010-LIT01` rising. When this pattern is present simultaneously with elevated dosing pump output, classify as "Chain A cascade active." Graduated alert: advisory when density drifts below target, warning when CPU007 speed drops in response, critical when level begins rising concurrently. Link to EPIC-FLOAT-003-T04 (thickener stress signal) to avoid duplicate alerts.

---

#### FLOAT-005-T05: Rake torque bogging precursor trending
**Type:** Story | **Priority:** Medium

Apply trend detection (CUSUM or rolling slope) to `CTH002-QIC01` rake torque. Define the normal operating band and the rate-of-increase that constitutes a bogging precursor (distinct from normal operational variation). An upward torque trend combined with any of: (a) dosing pump saturation, (b) falling underflow density, or (c) rising thickener level constitutes a composite bogging risk score. Alert when the score exceeds threshold. Document the estimated time-to-bog at each alert level to help operators gauge urgency.

---

#### FLOAT-005-T06: Flodose calibration schedule digitisation
**Type:** Task | **Priority:** Medium

Document the recommended process for capturing Wedgewood calibration readings as a timestamped digital record (DCS entry, operator log system, or structured shift report field). Define a minimum calibration frequency (e.g., once per shift, or after each probe clean). Build a "calibration overdue" alert that fires if no Wedgewood reading has been recorded for more than X hours. This converts the current operator-discipline-only control into a monitored maintenance task with a trackable compliance metric.

---

---

## Cross-Epic Dependency Map

```
EPIC-FLOAT-005 (Flodose / Chain A)
        │  feeds into thickener bed build
        ▼
EPIC-FLOAT-003 (CPU007 / Dewatering)  ◄──── EPIC-FLOAT-004 (Wash Water / Chain B)
        │  trip closes filter feed valves                   │
        │                              aerated overflow ────┘
        ▼                              degrades thickener
EPIC-FLOAT-001 (Cell Level / Larox)
        │  level excursion driven by
        ▼  wash water and air delivery
EPIC-FLOAT-002 (Air Supply)
        │  air delivery determines
        └─ bubble regime and level stability → feeds back to EPIC-FLOAT-001
```

**Recommended sequencing:**

1. **Phase 1 (signal foundation):** EPIC-FLOAT-001-T01 + EPIC-FLOAT-002-T01 + EPIC-FLOAT-003-T01 + EPIC-FLOAT-004-T01 + EPIC-FLOAT-005-T01 — run all signal audits in parallel to identify gaps before model development begins.
2. **Phase 2 (single-equipment protection):** EPIC-FLOAT-003 (CPU007 health + thickener protection) — highest consequence, clearest signal path; builds the thickener stress signal that EPIC-FLOAT-005 extends.
3. **Phase 3 (circuit-level monitoring):** EPIC-FLOAT-001 (cell level integrity) + EPIC-FLOAT-002 (air supply health) — these share structural similarities in their per-cell anomaly detection approach and can be developed in parallel.
4. **Phase 4 (shared-supply and silent-failure detection):** EPIC-FLOAT-004 (wash water) + EPIC-FLOAT-005 (Flodose/bogging) — both require Phase 2 thickener signals as context; FLOAT-005 in particular builds directly on the thickener stress model from FLOAT-003.

---

## Witan Complexity Markers (for planning and gating)

| Epic | CX | CP | DR | EV | PP | RK |
|------|----|----|----|----|----|----|
| FLOAT-001 Cell Level | CX3 | CP2 | DR2 | EV3 | PP2 | RK3 |
| FLOAT-002 Air Supply | CX3 | CP2 | DR2 | EV2 | PP2 | RK3 |
| FLOAT-003 CPU007 / Dewatering | CX3 | CP3 | DR1 | EV2 | PP1 | RK3 |
| FLOAT-004 Wash Water | CX3 | CP2 | DR2 | EV3 | PP2 | RK2 |
| FLOAT-005 Flodose / Bogging | CX3 | CP2 | DR3 | EV3 | PP2 | RK3 |

*Marker legend: CX=ComplexityClass (0–4), CP=CouplingClass (0–3), DR=DeterminismRisk (0–3), EV=EvidenceBurden (0–4), PP=ParallelProfile (0–3), RK=RiskClass (0–3)*
