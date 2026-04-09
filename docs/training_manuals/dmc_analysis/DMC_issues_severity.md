# DMC Circuit — Issue Severity and Relationships

This document accompanies [DMC_issues_master.md](DMC_issues_master.md). It does not repeat issue descriptions — refer to the master for equipment and sensor tags. The purpose here is to rank issues by their effect on organic recovery, identify issues that recur across multiple circuit areas, and map parent–child relationships between issues.

---

## Severity Signals from the Training Manual

The manual contains several explicit severity indicators that inform the ranking below.

**Quantitative multipliers:**
- "A yield loss of 1% in the DMC circuit has the same impact as a loss of 4–5% in the flotation yield." Every issue here carries this multiplier — DMC losses are not equivalent to losses elsewhere in the plant.
- The DMC circuit processes up to 70% of total plant feed. Circuit failure affects the majority of throughput.
- Magnetite consumption is explicitly costed: ~$1M/year at 0.5 kg/tP (target), over $4M/year at 2 kg/tP.

**Explicit consequence language in the manual:**
- Insufficient feed pressure: *"all material will flow out the spigot and report to rejects… gross contamination of product with high ash material."*
- Cyclone surging: *"the impact on plant performance can be profound. Loss of plant yield can be significant along with heavy losses of magnetite."*
- Section 8 lists circuit limitations in order: feed too coarse, water carry-over from desliming screen, too much near gravity material, elevated magnetite losses — this ordering is preserved in the ranking below.

---

## Issues Ranked by Effect on Recovery

### Tier 1 — Catastrophic (near-zero recovery possible, immediate)

These issues either shut down a module entirely or cause all feed to report to the wrong stream.

| Issue | Location in Master |
|-------|--------------------|
| Insufficient cyclone feed pressure — total spigot bypass of product | Section 3 |
| Second centrifuge failure causing full module idle | Section 5 |
| Desliming screen vibration high-high or low-low — module shutdown | Section 2 |
| Product screen vibration high-high or low-low — module shutdown | Section 4 |
| Reject screen blocked chute — module shutdown | Section 4 |

The cyclone feed pressure failure is the most severe single-point failure in the circuit: the manual explicitly states all material reports to reject and product ash rises sharply until the air core is re-established.

### Tier 2 — Severe (significant sustained recovery loss while operating)

These issues degrade separation for all material passing through the circuit. Because the DMC processes 70% of plant feed, sustained degradation here has the largest possible effect on plant performance.

| Issue | Location in Master |
|-------|--------------------|
| Cyclone surging | Section 3 |
| Erratic or incorrect medium density (any root cause) | Sections 3, 6 |
| Plant feed too coarse — reduced medium:coal ratio | Section 8 |
| Water carry-over from desliming screen to Wing Tank | Sections 2, 8 |
| High near-gravity content combined with other instabilities | Section 3 |
| Wing tank level collapse — DMC pump cavitation | Sections 2, 6 |

Medium density errors affect every particle processed. The manual notes the actual cut-point is substantially higher than the medium density (e.g. medium 1.45 → cut-point ~1.55), so density errors shift the cut-point by an amplified amount.

Cyclone surging is the most consequential sustained failure mode: it simultaneously causes yield loss through product misplacement to reject AND generates heavy screen loading that overwhelms rinsing capacity, triggering the self-reinforcing loop described below.

### Tier 3 — Moderate (progressive impact, often silent)

These issues develop over time and may not trigger alarms. Their danger lies in going undetected.

| Issue | Location in Master |
|-------|--------------------|
| Cyclone internal wear (spigot, vortex finder, body tiles) | Section 3 |
| Magnetite grade coarsening from persistent high losses (>2 kg/t) | Sections 7, 8 |
| Magnetite grade coarsening from very low consumption (<0.3 kg/t) | Sections 7, 8 |
| Nuclear density gauge drift or calibration error | Section 6 |
| Correct Medium Splitter Box misoperation or limit switch fault | Section 6 |
| Incorrect weir bar settings — raw feed bypass to clean side | Section 6 |
| Regurgitation in the wing tank | Section 6 |
| Fluctuating correct medium density from manual butterfly valve misposition | Section 6 |
| Feed pump wear — loss of pressure control authority | Section 3 |

Nuclear density gauge drift is particularly insidious: the controller compensates for a density error that does not exist, causing real density to deviate from setpoint in either direction with no process alarm indicating the true cause. The only detection method is comparison against a Marcy gauge or laboratory reading.

Both extremes of magnetite consumption lead to the same outcome — medium grade coarsening — but very low consumption is the less obvious entry point because gross consumption figures appear acceptable.

### Tier 4 — Significant but Contained

These issues cause measurable yield or quality losses but are generally detectable and bounded in scope.

| Issue | Location in Master |
|-------|--------------------|
| Screen panel failure — medium bypass or size misclassification | Section 4 |
| Rinse water cross-contamination into drain section | Section 4 |
| Holed or worn centrifuge basket | Sections 5, 8 |
| +16mm (Corex) chute blockage — forced diversion of coarse coal to centrifuges | Section 4 |
| Clarified water head tank supply interruption | Section 4 |
| Correct medium sump protection screen silently worn or blinded | Section 4 |
| Exceeded magnetic loading capacity | Section 7 |
| Worn tailings spigots on magnetic separators | Section 7 |
| Squeeze pan gap set incorrectly | Section 7 |
| Dilute medium sump level too low — separator feed dilution | Section 7 |
| Magnetite separator feed box overflow disruption | Section 7 |

The Corex chute blockage is notable: it does not cause yield loss directly but routes +16mm coal to centrifuges designed for -16mm+2mm material, risking mechanical damage and eliminating a separate product grade.

### Tier 5 — Operational Degradation (manageable, important to catch early)

These issues cause gradual performance decline. They rarely trigger hard shutdowns but contribute to steady-state losses if unaddressed.

| Issue | Location in Master |
|-------|--------------------|
| Blocked spray nozzles — uneven coal bed rinsing | Section 4 |
| Magnetic separator orifice plate blockage | Section 7 |
| Inadequate or blocked screen spray coverage (product or reject) | Sections 7, 8 |
| Fines carry-over to DMC feed — screen blinding or overloading | Section 2 |
| Static sieve blinding in the desliming screen feed box | Section 2 |
| Belt feeder weigher inaccuracy | Section 1 |
| Hopper level transmitter drift or failure | Section 1 |
| CSU103-FSV03 not switching correctly at startup/shutdown | Section 7 |
| Magnetite addition pump or distribution system failure | Section 6 |
| Area Sump Pump CSU041 interruption | Section 1 |

---

## Issues Appearing in Multiple Sections

The following issues were raised independently in two or more sections of the training manual. Recurrence across sections indicates the manual treats these as systemic, cross-circuit risks rather than localised equipment faults.

| Issue | Sections | Why it recurs |
|-------|----------|---------------|
| Cyclone surging | 3, 7, 8 | Has consequences in DMC operation, magnetite recovery, and overall circuit performance simultaneously |
| Medium density instability | 2, 3, 6, 8 | Is both a root cause (wrong setpoint) and a consequence (water carry-over, pump wear, gauge drift) depending on section |
| Screen spray coverage inadequacy | 4, 7, 8 | Same failure appears as a magnetite loss mechanism, a screen rinsing problem, and a circuit performance limitation |
| Magnetite grade coarsening | 7, 8 | Named as a consequence of high losses in Section 7 and as a circuit limitation in Section 8 |
| Water carry-over from desliming screen | 2, 8 | Introduced as a desliming failure mode in Section 2 and explicitly listed as a primary circuit limitation in Section 8 |
| Near-gravity material effects | 3, 8 | Discussed as an operating condition in Section 3 and as a circuit performance constraint in Section 8 |
| Coal present on reject screens | 7, 8 | Identified as a symptom of surging in Section 7 and as a monitoring indicator in Section 8 |

---

## Parent–Child Issue Relationships

Many issues in the master list are not independent — they are root causes, intermediate states, or consequences of each other. The most important chains are shown below.

### Chain 1: Feed conditions → density instability → separation failure

```
Wet or clay-heavy coal feed
    └─► Reduced reclaimer rate (~700 tph)
            └─► Wing tank level collapse (Section 6)
                    └─► DMC feed pump cavitation (Sections 2, 6)
                            └─► Erratic cyclone inlet pressure (Section 3)
                                    └─► Cyclone surging (Section 3)
```

```
Water carry-over from desliming screen (Sections 2, 8)
    └─► Dilution of correct medium in Wing Tank
            └─► Medium density below setpoint
                    └─► Cut-point too low — reject misplaces to product
                    └─► OR: density controller adds magnetite to compensate
                                └─► Density overshoot — product misplaces to reject
```

### Chain 2: Density control failures → cut-point error

The following are all root causes of the same outcome (wrong separation density), and several can act simultaneously:

```
├─ Nuclear density gauge drift (Section 6)
├─ Manual butterfly valve misposition (Section 6)
├─ Correct Medium Splitter Box limit switch fault (Section 6)
├─ Correct Medium Pump wear (Section 6)
├─ Incorrect weir bar settings (Section 6)
├─ Magnetite addition failure (Section 6)
└─ Surface water on feed coal (Section 3)
        └─► All lead to: incorrect medium density at cyclone inlet
                    └─► Cut-point shift — yield loss or product ash rise
```

### Chain 3: Surging → screen overloading → magnetite losses → grade coarsening → more surging

This is the most important structural relationship in the circuit. It is a self-reinforcing feedback loop — once entered, each stage worsens the next.

```
Cyclone surging (Section 3)
    └─► Periodic heavy loading on reject screen (Sections 4, 7)
            └─► Spray rinsing capacity overwhelmed
                    └─► Elevated magnetite losses to reject stream (Sections 7, 8)
                            └─► Magnetite consumption rises above 2 kg/t
                                    └─► Finer magnetite particles preferentially lost
                                            └─► Magnetite grade coarsens (Sections 7, 8)
                                                    └─► Medium stability reduces
                                                            └─► Cyclone surging worsens ──┐
                                                                        ▲                  │
                                                                        └──────────────────┘
```

The manual does not make this loop explicit — it describes each element separately — but the analysis across sections reveals it. **Early intervention at any point in this loop is disproportionately valuable** because the loop is self-amplifying. The highest-leverage intervention points are:
1. Prevent surging onset (correct pressure, density, and medium stability)
2. Maintain screen rinsing capacity even during surge events (spray coverage, drain/rinse section integrity)
3. Monitor magnetite grade as a leading indicator before it degrades medium stability

### Chain 4: Magnetite losses → grade coarsening (two entry points, same exit)

```
High magnetite losses (>2 kg/t)                Very low magnetite consumption (<0.3 kg/t)
    └─► Fine particles preferentially lost          └─► No fresh magnetite to replace attrition losses
            └──────────────────────────────────────────────────────────┐
                                                                        ▼
                                                        Magnetite grade coarsens
                                                                │
                                                ┌───────────────┴───────────────┐
                                                ▼                               ▼
                                    Medium instability                 Increased surging
                                    (settling, viscosity)              tendency
```

Both extremes of magnetite consumption lead to the same degradation pathway. The low-consumption case is the less obvious entry point: gross consumption figures look acceptable, but medium rheology progressively deteriorates.

---

## Summary: Highest Leverage Issues

Addressing these issues has the greatest expected effect on overall circuit organic recovery, either because of direct severity, cross-circuit consequence, or their role as entry points into the self-reinforcing surging loop:

1. **Cyclone surging** — the central degradation mode; both a symptom and a cause across multiple failure chains
2. **Medium density instability** — affects 100% of processed feed; has at least seven distinct root causes in the master list
3. **Plant feed too coarse** — listed first in the manual's explicit circuit limitations; degrades the medium:coal ratio for the whole circuit
4. **Water carry-over from desliming screen** — listed second in circuit limitations; primary entry point into density instability
5. **Nuclear density gauge drift** — silent failure mode; no alarm indicates the true cause; the entire density control loop is built on this signal
6. **Magnetite grade coarsening** — progressive, silent, self-reinforcing once started; detectable only through medium grade sampling not continuous instrumentation
7. **Screen rinsing failures (spray coverage, drain/rinse boundary)** — the critical link in the surging feedback loop; maintaining rinsing capacity limits the feedback amplification
