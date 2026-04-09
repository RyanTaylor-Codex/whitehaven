# FLOATATION Circuit — Severity and Relationships Analysis

References: `FLOATATION_Circuit_issues_master.md`

---

## 1. Explicit Severity Signals in the Source Document

The training manual contains several explicit quantitative and qualitative severity signals:

**Quantitative bounds and thresholds cited as failure conditions:**
- Froth depth >1.2 m → froth collapse (Section 02/05)
- MIBC >20 ppm in clarified water → pump cavitation (Section 05)
- Air flow <1,500 m³/h per Microcel → "inspection warranted" (Section 05)
- Tailings ash <50% → process outside acceptable range (Section 06)
- Product solids drop from 18–20% to 15–17% w/w when wash water rings raised above froth (Section 03)
- Probe calibration Wedgewood readout 3–10 = "poor (calibrate)" vs. 0–2 = "excellent" (Section 03)
- Seal sump above 90% setpoint → overflow on simultaneous shutdown (Section 04)
- Seal sump below 1 m → filter startup interlock triggered (Section 04)
- Vacuum -70 kPa gauge as design target (Section 04)
- Underflow density target 35–40% solids (Section 03)
- Minimum underflow pipeline velocity alarm = implicit slurry settling threshold (Section 03)
- Filter feed box level monitored with high/low alarms (Section 03)
- MIBC dosing range 180–215 ml/min and diesel 10–12 ml/TDS as operating guides (Section 05)

**Explicit worst-case language (severity ordering):**
- Feed oxidation: *"no flotation yield"* is described as the extreme condition; *"coking properties markedly deteriorate"*; *"the best option involves switching off the reagents with all flotation feed reporting to the tails thickener"* — the only scenario in the document where the entire process is abandoned (Section 05)
- Thickener bogging: *"complete loss of underflow and shutdown of the Disc Filter feed circuit"* — framed as a full production stop (Section 03)
- Diesel excess froth: specific response prescribed (reduce to 3 g/TDS or switch off); response time explicitly stated as 5–10 minutes, indicating a recovery lag is expected and significant (Section 05)
- Wash water delay: the 5-minute alarm delay is called out as a deliberate design choice with a known consequence — "up to 5 minutes of under-washed concentrate" is implicitly accepted (Section 01)
- Level alarms described as "purely for operator information" with the system taking "no action" — the manual explicitly acknowledges this as a gap (Section 02)
- Tailings ash <50% is described as outside "appropriate" range; implication is that values above 75% are normal operating targets (Section 06)

---

## 2. Issues Ranked by Severity Tier

Tiers are based on the magnitude of impact on organic recovery R, estimated from the recovery formula where possible. Within each tier, severity onset character is noted.

### Tier 1 — Catastrophic: R → 0 or circuit-wide immediate production loss

These issues drive R to near zero across the entire circuit or halt production entirely.

| Issue | Section | Severity onset |
|---|---|---|
| Feed particle oxidation / weathering — R collapses as (fa − ta) → 0 and yield → 0; extreme case: all feed to tails | Section 05 — *Feed Particle Oxidation* | Progressive onset, but once severe, **immediate** full-circuit impact |
| Single underflow pump CPU007 failure — filter feed halts; thickener fills; bogging risk; throughput → 0 | Section 03 — *Single underflow pump CPU007* | **Immediate** on pump trip |
| Cooling water pump CPU023 failure → vacuum pump trip → both disc filters shut down; throughput → 0 | Section 04 — *Cooling water loss to vacuum pumps* / *CPU023 failure* | **Immediate** on head tank emptying |
| Common air manifold failure — all Microcels on a module lose air simultaneously; flotation collapses for that module | Section 02 — *Single common air manifold architecture* | **Immediate** on manifold failure |
| Barometric leg loss — vacuum collapses across all 120 disc segments simultaneously; moisture specification failed | Section 04 — *Barometric leg loss* | **Immediate** on admission of air |

### Tier 2 — Severe: Major R reduction or sustained high-ash product; circuit partially or fully impaired

| Issue | Section | Severity onset |
|---|---|---|
| Larox pinch valve failure (LCV) — cell floods (high ash to product) or level collapses (froth collapse, coal to tails); no automatic correction | Section 02 — *Larox pinch valve mechanical failure* | **Immediate** per cell |
| Diesel dosing pump failure — all six Microcels lose collector simultaneously; yield collapses circuit-wide | Section 01 — *Single diesel dosing circuit* / Section 05 — *Diesel dosing pump failure* | **Immediate** on pump failure |
| Clarified water filter (CFI005/CFI006) blockage — wash water starvation to all Microcels and deaeration spray bar simultaneously | Section 01 — *Blocked clarified water filters* / Section 03 — *Overflow water filter blockage* | **Sustained**; onset can be gradual or rapid |
| Air FCV failure closed — zero air to a Microcel; recovery for that cell → 0 | Section 02 — *Air flow control valve failure* | **Immediate** per cell |
| Microcel recycle pump failure — middlings re-flotation zone lost; recoverable coal reports directly to tails | Section 01 — *Microcel recycle pump failure* / Section 06 — *Sparger pump gland sealing water loss* | **Immediate** on pump trip |
| Underflow density falling below target band — both filter feed valves close; production halted until density recovers | Section 03 — *Underflow density falling below target* | **Immediate** on density threshold; **Sustained** during recovery period |
| Disc Filter Filtrate Pumps both fail — cascade to sump overflow then barometric leg flooding and vacuum collapse | Section 04 — *Disc Filter Filtrate Pumps both fail* | **Immediate** cascade once second pump fails |
| Filter cloth (bag) tears — clean-coal product loss loop via filtrate recirculation; yield y falls directly | Section 04 — *Filter cloth tears* | **Sustained** and **progressive** (worsens as more bags tear) |

### Tier 3 — High: Significant R reduction sustained across a shift; product quality failure or throughput loss

| Issue | Section | Severity onset |
|---|---|---|
| Low liquid level / high froth depth >1.2 m — froth collapse per cell; coal lost to tails; display-only alarms | Section 02 — *Low liquid level / high froth depth* / Section 05 — *Cell level too low* | **Sustained** until operator correction |
| High liquid level / low froth depth — inadequate wash; high-ash product; ca rises; display-only alarms | Section 02 — *High liquid level / low froth depth* / Section 05 — *Cell level too high* | **Sustained** until operator correction |
| Low MIBC dosage or MIBC pump failure per cell — yield depression; froth unstable; no cross-supply redundancy | Section 01 — *Loss of MIBC dosing* / Section 05 — *Low MIBC dosage* / *MIBC pump failure* | **Immediate** per cell; **sustained** until corrected |
| Excess MIBC (>20 ppm) — pump cavitation; dewatering overload; high-ash product; ca rises | Section 05 — *Excess MIBC* | **Sustained** once threshold exceeded |
| Pressure transmitter fouling/drift above froth-liquid interface — false level drives LCV to wrong position; all alarms display-only | Section 02 — *Pressure transmitter fouling or drift* | **Progressive/silent**; onset silent, effect sustained |
| Flodose sensor fouling by floc gels — chronic floc overdose; elevated filter cake moisture; dosing pumps at 100% | Section 03 — *Flodose sensor fouling* | **Progressive/silent** |
| Probe calibration neglect — Wedgewood drift into 3–10 range; chronic over-flocculation | Section 03 — *Probe calibration neglect* | **Progressive/silent** |
| Under-flocculation at disc filter (CPU045 off) — ultra-fines blinding cloth; clean coal product loss loop | Section 04 — *Under-flocculation / CPU045 off* | **Sustained** and **progressive** (cloth blinding worsens) |
| Snap blow pressure insufficient — progressive disc loading; filtration area loss | Section 04 — *Snap blow pressure insufficient* | **Progressive/silent** until catastrophic disc loading |
| Air compressor failure (one or more) — reduced manifold pressure; FIC setpoints unachievable; recovery falls across module | Section 02 — *Air compressor failure* | **Immediate** on compressor trip; **sustained** |
| Excess diesel dosage — froth dry-out and turbulence; yield falls; response time 5–10 minutes | Section 05 — *Excess diesel dosage* | **Immediate** onset; 5–10 min recovery lag |
| Insufficient wash water (<150 m³/h) — high-ash slimes reporting to concentrate; ca rises | Section 05 — *Insufficient wash water* | **Sustained** |
| Automatic sampler failure on any stream — circuit operated blind; all issues in other tiers remain undetected | Section 06 — *Automatic sampler failure* | **Immediate** impact on detectability; **sustained** blindness |

### Tier 4 — Moderate: R reduction detectable over time; quality or throughput degraded but circuit not stopped

| Issue | Section | Severity onset |
|---|---|---|
| Unequal feed distribution (knife valve maldistribution) — some cells overloaded, others unstable | Section 01 — *Unequal feed distribution* | **Progressive/silent** |
| Manual compressor pressure setpoint drift — systematic gradual under-aeration across module | Section 02 — *Manual compressor setpoint drift* | **Progressive/silent** |
| Pressure compensation logic failure — on-setpoint FIC reading masks actual air delivery error | Section 02 — *Pressure compensation logic failure* | **Silent** — no alarm generated |
| Sparger blockage or damage — bubble surface area reduced; FIC reading does not detect | Section 02 — *Sparger blockage or damage* | **Progressive/silent** |
| Coal solids density assumption error (1400 kg/m³) — systematic mass flowrate miscalculation | Section 03 — *Coal solids density assumption* | **Silent** — no alarm; effect is sustained |
| Cascade control 60-minute PI time constant — slow density correction during feed transients | Section 03 — *Cascade control slowness* | **Sustained** during transients |
| Manual air isolation valves partially closed — undetected reduction in effective air per sparger | Section 05 — *Manual air isolation valves partially closed* | **Silent** — FIC cannot detect downstream restriction |
| Fixed orifice restrictor erosion/blockage — incorrect flotation/desliming split with no measurement | Section 01 — *Fixed orifice restrictor failure* | **Progressive/silent** |
| Wash water spray flow assumption error (73 m³/h constant) — corrupts 80% alarm threshold | Section 01 — *Wash water calculation assumed flows* | **Silent** — masks deficiency |
| Uneven feed distribution to filter bath compartments — uneven cake build-up across disc segments | Section 04 — *Uneven feed distribution to bath compartments* | **Progressive/silent** |
| Disc Filter Level Transmitter failure — speed control error leading to bath overflow or starvation | Section 04 — *Disc Filter Level Transmitter failure* | **Immediate** once transmitter fails |
| Over-flocculation at filter bath — elevated product moisture | Section 03/04 — *Over-flocculation* | **Sustained** |
| Bubble size mismatch — reduced carrying capacity without clear process alarm | Section 05 — *Bubble size mismatch* | **Progressive/silent** |
| Tailings ash below 50% not flagged — poor separation undetected | Section 06 — *Tailings ash below 50%* | **Silent** — detectable only through sampling |
| Tailings sampler failure → yield-based formula only → tails breakthrough masked | Section 06 — *Only yield-based formula available* | **Immediate** impact on detectability |
| Incorrect yield used as proxy for recovery — quality losses masked | Section 06 — *Incorrect yield calculation* | **Silent** operational practice |

### Tier 5 — Low-Moderate: Localised or conditional impact, detectable before major R loss

| Issue | Section | Severity onset |
|---|---|---|
| Dart valve failure open — prevents cell isolation; forced full shutdown to access one cell | Section 01 | **Conditional** |
| Dart valve failure closed — overloads remaining cells; effect proportional to number failed | Section 01 | **Sustained** once valve closed |
| Alarm masking for offline cells — inadvertent closure removes all cell alarms | Section 01 | **Immediate** on valve closure |
| Re-aeration of froth in deaeration tank — thickener performance degraded | Section 01 | **Sustained** if flow regime changes |
| Wash water 5-minute alarm delay — up to 5 min of under-washed concentrate | Section 01 | **Immediate** but time-limited |
| Wash water FCV failure (per cell) — may not trigger system-level alarm | Section 01 | **Immediate** per cell |
| Snap blow valve failures — incomplete discharge, cascading disc loading | Section 04 | **Progressive** |
| Seal sump above 90% — overflow risk only on simultaneous shutdown | Section 04 | **Conditional** |
| Seal sump below 1 m — blocks filter restart after trip | Section 04 | **Conditional** on restart attempt |
| Minimum pipeline velocity alarm breach — slurry settling in underflow line | Section 03 | **Immediate** if velocity falls below threshold |
| Wash water rings raised above froth — product solids drop; filter throughput reduced | Section 03 | **Sustained** |
| Reagent pumps in wrong mode at startup | Section 06 | **Immediate** at startup; correctable |
| Pre-start checks missed — damage risk on startup | Section 06 | **Conditional** |
| Premature shutdown — coal lost to reject | Section 06 | **Immediate** loss event |
| Filter feed stopped before Microcels clear — disc damage | Section 06 | **Conditional** on shutdown sequence |
| Reduced diesel conditioning time — less effective dosing | Section 05 | **Sustained** during bypass |
| Turbulent or maldistributed wash water — localised coal detachment | Section 05 | **Sustained** |
| Feed solids loading below critical / above capacity | Section 05 | **Immediate** once threshold crossed |
| Low vacuum — cake moisture above specification | Section 04 | **Sustained** |
| Low air rate (compressor issues) | Section 05 | **Sustained** |

---

## 3. Issues Appearing in More Than One Section

| Issue theme | Appears in sections | Nature of recurrence |
|---|---|---|
| **Wash water deficiency to Microcels** | Sec 01 (FCV failure, filter blockage, pump failure, assumed spray flows, 5-min delay), Sec 03 (wash water rings, overflow filter blockage), Sec 05 (insufficient wash water <150 m³/h) | Root cause in Sec 01/03 (equipment failure, design gap); consequence in Sec 05 (high ca, R falls). CFI005/CFI006 blockage is root cause appearing in both Sec 01 and Sec 03 with consequences in both. |
| **Floc overdosing** | Sec 03 (Flodose fouling, probe calibration neglect, pumps at 100%), Sec 04 (over-flocculation → elevated product moisture) | Root cause is Flodose instrument failure (Sec 03); consequence appears in Sec 04 (filter cake moisture) and Sec 03 itself (bed compaction). Same failure chain presented from thickener and filter perspectives. |
| **Recycle / sparger pump failure** | Sec 01 (Issue 14: loss of re-flotation zone), Sec 02 (stopped sparger: turbulence and misdiagnosis), Sec 05 (stopped sparger pump misdiagnosed as excess air), Sec 06 (gland sealing water loss → pump seizure) | Same physical failure described from four angles: circuit description (product loss), air system (turbulence signature), operating parameters (misdiagnosis risk), and operational checks (prevention via gland sealing water). |
| **MIBC insufficiency** | Sec 01 (MIBC dosing pump failure), Sec 05 (low dosage, pump failure, strainer blockage, bubble size), Sec 06 (draw-down check neglect, strainer blockage) | Root cause mechanism (pump failure, strainer block) in Sec 01/05; detection and prevention gap highlighted in Sec 06 (no continuous flow instrument; only manual draw-down check). |
| **Air supply to Microcels** | Sec 02 (compressors, manifold, FIC/FCV, pressure compensation), Sec 05 (low/excess air rate, stopped sparger), Sec 06 (compressors at startup) | Sec 02 describes equipment failure modes; Sec 05 describes the operational consequences and diagnostic challenges; Sec 06 highlights the startup-specific risk of compressors not being at pressure before feed introduction. |
| **Single underflow pump CPU007 / filter feed halt** | Sec 03 (CPU007 as single point of failure), Sec 04 (filter bath starvation → solids settling; filter startup interlock after low seal sump) | CPU007 failure (Sec 03) is the root cause; consequences cascade into Sec 04 (filter bath starves, disc damage risk) and Sec 03 (thickener bed builds, bogging risk). |
| **Diesel dosing failure** | Sec 01 (single diesel dosing circuit), Sec 05 (excess diesel, under-dosing, pump failure, single supply, conditioning time) | Sec 01 identifies the circuit-level single point of failure; Sec 05 details the process consequences of each dosing failure mode and the bidirectional nature of the risk (too much or too little). |
| **Sampler / measurement failure → blind operation** | Sec 06 (sampler failure, tailings ash threshold, yield vs. recovery confusion, yield-based formula masking tails breakthrough) | Self-reinforcing: sampler failure (Sec 06) means issues in all other sections cannot be quantitatively detected; the yield-vs-recovery confusion makes the situation worse by providing a false sense of performance. |
| **Cell level excursion (high or low)** | Sec 02 (pressure transmitter drift, LCV failure, high/low level, alarm-only protection), Sec 05 (cell level too low/high, froth depth) | Sec 02 describes the instrumentation and control failure modes that cause the excursion; Sec 05 describes the operating parameter consequences. The alarm-only protection gap (Sec 02) is the structural enabler for the consequences described in Sec 05. |
| **Filter cloth and filtrate integrity** | Sec 04 (torn bags, under-flocculation / fines loss, barometric leg loss), Sec 06 (filter bats not torn listed as operating check) | Sec 04 describes the failure and its recovery circuit consequence; Sec 06 identifies torn filter bats as an operating check item, confirming this is a recurring field observation rather than an edge case. |

---

## 4. Parent-Child Issue Maps and Feedback Loops

### Causal Chain A — Flodose Fouling → Thickener Bog

```
Flodose sensor fouled by floc gel (Sec 03)
  → False underflocculation signal
    → CPU043/CPU044 driven to 100% (Sec 03)
      → Floc overdose → compacted bed, elevated moisture (Sec 03)
        → Filter cake moisture rises (Sec 04)
          → Filter throughput reduced
            → Thickener bed builds (more in than out)
              → Rake torque increases (Sec 03)
                → CTH002-QIC01 raises rake
                  → Bed pressure transmitter unreliable → no reliable inventory signal (Sec 03)
                    → BOGGING RISK (Sec 03)
```

*Feedback reinforcement:* Over-flocculated bed traps more water → underflow density appears lower → cascade control reduces CPU007 speed → less material removed → bed builds faster → rake torque rises faster.

---

### Causal Chain B — Clarified Water Filter Blockage → Dual-Circuit Degradation

```
CFI005/CFI006 blockage (Sec 01, Sec 03)
  ├── Branch 1: Microcel wash water falls below 150 m³/h (Sec 05)
  │     → High-ash slimes not displaced from froth
  │       → ca rises → (fa - ca) narrows → R falls (Sec 05)
  │         → If froth turbulent or excessive, coal also detached → y falls → R falls further
  │
  └── Branch 2: Deaeration tank spray bar pressure falls (Sec 01)
        → Froth not broken before entering thickener
          → Aerated feed to CTH002
            → Thickener settling impaired → overflow turbidity rises
              → Contaminated wash water re-fed to Microcels → further wash water quality degradation
                  (SELF-REINFORCING LOOP)
```

*The 5-minute alarm delay (Sec 01) means this chain can operate for 5 minutes before any signal is generated; if alarm is in backwash window it may extend further.*

---

### Causal Chain C — CPU007 Failure → Cascade to Thickener Bog

```
CPU007 trip (Sec 03)
  → Both CFI001-FSV01 and CFI002-FSV01 close immediately (Sec 03)
    → Filter bath starves → solids settle → disc bog risk (Sec 04/06)
    → Flotation product continues to enter CTK002 → CTH002 (Sec 03)
      → Thickener bed builds
        → Rake torque rises → CTH002-QIC01 raises rake (Sec 03)
          → If outage prolonged → rake reaches high-high → BOGGING EVENT (Sec 03)
            → Full thickener shutdown
              → All flotation must divert to tailings thickener
                → Total circuit yield → 0
```

*This is the highest-consequence single-equipment failure in the circuit; no installed standby for CPU007.*

---

### Causal Chain D — Misdiagnosed Stopped Recycle Pump

```
Recycle pump (CPU001-CPU006) stops (Sec 01, Sec 06)
  → Air enters Microcel as large slugs (not fine bubbles) → turbulence (Sec 05)
    → Operator observes "boiling froth" → diagnoses excess air OR excess diesel (Sec 05)
      ├── Incorrect response A: reduce air rate → yield falls further (low air, Sec 05)
      └── Incorrect response B: reduce diesel → coal less hydrophobic → coal reports to tails (Sec 05)
        → Recovery continues to fall despite reagent adjustments
          → Root cause (stopped pump) remains uncorrected
            → SELF-REINFORCING MISDIAGNOSIS LOOP
```

---

### Causal Chain E — Feed Oxidation → Reagent Over-Correction

```
Oxidized feed enters circuit (Sec 05)
  → Coal hydrophobicity reduced → poor froth, low yield
    → Operator increases diesel dosage to compensate (Sec 05)
      → If oxidation severe, diesel cannot compensate → yield continues to fall
        → Operator adds more diesel → threshold crossed → excess diesel
          → Froth dries out → turbulence → yield falls further (Sec 05)
            → Operator adds MIBC to stabilize froth
              → If MIBC excess → pump cavitation → erratic sparging → high-ash froth (Sec 05)
                  (SELF-REINFORCING DUAL REAGENT OVER-CORRECTION LOOP)
```

*Document's recommended response: recognise oxidation by greasy, grit-free froth feel; reduce or eliminate diesel rather than increasing it.*

---

### Causal Chain F — Under-flocculation at Disc Filter → Recirculating Fines Loop

```
CPU045 off or low dosage (Sec 04)
  → Ultra-fines migrate through filter cloth into filtrate (Sec 04)
    → Fines in filtrate → barometric legs → CSU011 → CPU026/CPU027 → CTK002 (Sec 04)
      → Thickener receives fines-rich feed
        → Fines are difficult to settle → overflow turbidity rises (Sec 03)
          → Contaminated wash water to Microcels → higher clay content in wash water
            → Higher effective ca on Microcels (more slimes entering)
              → R falls even at correct MIBC/diesel rates
                → Thickener fines load increases further
                    (SELF-REINFORCING RECIRCULATION LOOP)
```

---

### Causal Chain G — Sampling Failure → Compounding Undetected Losses

```
Automatic sampler failure on any stream (Sec 06)
  → R cannot be calculated
    → All Tier 1–3 issues below can operate without quantitative detection
      → Operator relies on visual froth inspection only
        → Gradual yield loss (Sec 02 level drift, Sec 05 reagent drift) undetected
          → If tailings sampler failed: yield-based formula only → tails breakthrough masked (Sec 06)
            → Even well-performing recovery metrics appear stable
              → No corrective action taken
                → Losses accumulate across entire shift
```

*Sampler failure is an enabler that multiplies the impact of every other issue by removing the detection mechanism.*

---

## 5. Highest-Leverage Issues — Early Intervention Disproportionately Improves Recovery

The following five issues offer the greatest return on early detection and intervention, because each either (a) drives R toward zero circuit-wide, (b) enables other issues to persist undetected, or (c) triggers self-reinforcing feedback loops that compound over time.

### 1. Feed Particle Oxidation (Section 05)
**Why high leverage:** The only scenario in the document where the entire process is abandoned. R can approach zero regardless of all other setpoints being correct. All reagent adjustments are ineffective once oxidation is severe, and over-correction attempts (excess diesel) make the situation worse via Chain E. Early identification of oxidation-prone seams (ROM scheduling, seam mapping) or installation of a feed ORP/pH transmitter on the flotation feed launders provides the earliest possible warning, before the feed reaches the Microcels, allowing proactive reagent response or feed diversion.

### 2. Automatic Sampler Integrity (Section 06)
**Why high leverage:** Sampler failure is a meta-issue — it removes the primary performance feedback mechanism for the entire circuit. Without all three stream ash values, R cannot be computed and issues from every other tier can accumulate undetected (Chain G). Maintaining sampler availability and ensuring the tailings ash threshold (≥50%) is actively monitored enables every other corrective action in the circuit. This is the lowest-cost, highest-leverage maintenance item in the circuit.

### 3. Clarified Water Filter Condition (CFI005/CFI006) (Sections 01, 03)
**Why high leverage:** A single blockage event simultaneously degrades wash water to all six Microcels (ca rises) and deaeration tank spray performance (froth enters thickener aerated), triggering Chain B's dual-circuit degradation. The assumed spray flows (73 m³/h constant) already mask the deficiency detection until it is severe. Regular CFI005/CFI006 backwash scheduling and installation of direct flow measurement on the coal thickener and deaeration tank spray branches (eliminating the assumed constant) would break the detection gap before product quality is impacted.

### 4. Flodose Sensor Calibration and Condition (Section 03)
**Why high leverage:** Flodose fouling is the trigger for Chain A — a silent, progressive failure that drives overflocculation, raising filter cake moisture, reducing thickener throughput, and ultimately building toward a bogging event. Because the probe calibration requirement is clearly specified (calibrate when turbidity >2% or after cleaning) but depends on operator discipline rather than an instrument alarm, the failure mode is preventable. A regular calibration schedule with documented Wedgewood readings converts a progressive/silent issue into a managed, detectable condition.

### 5. CPU007 Underflow Pump Condition (Section 03)
**Why high leverage:** CPU007 is the single point of failure for the entire dewatering circuit. Its trip immediately halts filter production (both CFI001 and CFI002), initiates the bogging chain in the thickener (Chain C), and diverts all flotation product toward the tailings stream if the outage is prolonged. Unlike most equipment failures that affect one cell or one section, CPU007 failure simultaneously impacts the thickener, both disc filters, and the flotation circuit. Installation of a standby pump, or failing that, an enhanced predictive maintenance regime focused on seal condition, motor current trending, and pump efficiency, provides disproportionate circuit-wide protection.
