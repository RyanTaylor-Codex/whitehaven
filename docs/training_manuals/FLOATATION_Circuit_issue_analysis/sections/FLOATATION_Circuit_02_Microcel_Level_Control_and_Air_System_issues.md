# Section 02 — Microcel Level Control and Air System: Issues

---

## Level Control System Issues

**1. Pressure transmitter fouling or drift above the froth-liquid interface — false level reading drives incorrect valve position**
Level in each Microcel is calculated from the lower pressure transmitter reading combined with a density derived from the differential between two transmitters mounted 1500 mm apart. If either transmitter fouls (coal slimes, scale) or drifts, the calculated slurry density or absolute pressure head is wrong, so the level controller (LIC) drives the Larox pinch valve to the wrong position. If the transmitters migrate above the froth-liquid interface they are no longer measuring bubbly slurry; the density calculation collapses and the level estimate becomes unreliable. A falsely low level reading causes the LCV to close, raising true liquid level → high ash in product. A falsely high level reading causes the LCV to open, lowering true liquid level → froth collapse and recovery loss. Because the alarms are operator-display only (no automatic corrective action), an uncorrected drift can persist across an entire shift.
- Equipment tags: [CFC001-LCV01, CFC002-LCV01, CFC003-LCV01, CFC004-LCV01, CFC005-LCV01, CFC006-LCV01]
- Sensor tags: [CFC001-LIC01, CFC002-LIC01, CFC003-LIC01, CFC004-LIC01, CFC005-LIC01, CFC006-LIC01]

---

**2. Larox pinch valve failure (mechanical or control signal) — loss of tails discharge control**
Each Microcel relies on a single Larox pinch valve (LCV) to regulate tails discharge and therefore maintain pulp level. Larox pinch valves are susceptible to sleeve wear, rubber fatigue, and abrasion from coarse or high-density slurry. A valve that fails open dumps pulp level, collapsing the froth zone; a valve that fails closed floods the column, raising liquid level until high-ash slurry overflows into product. Either failure mode directly degrades separation efficiency and product ash. Because there is no automatic corrective action on the high/high-high or low/low-low level alarms, the circuit continues to run in the degraded state until an operator manually intervenes.
- Equipment tags: [CFC001-LCV01, CFC002-LCV01, CFC003-LCV01, CFC004-LCV01, CFC005-LCV01, CFC006-LCV01]
- Sensor tags: [CFC001-LIC01, CFC002-LIC01, CFC003-LIC01, CFC004-LIC01, CFC005-LIC01, CFC006-LIC01]

---

**3. High liquid level / low froth depth — high-ash coal reports to product**
When liquid level rises above setpoint the froth depth falls below the design value. Wash water flow is unchanged, so the wash-water-to-froth-volume ratio increases but the hydraulic wash is spread across less froth, and high-ash entrained slurry is not displaced back into the pulp zone before reaching the overflow lip. High-ash gangue material reports to the froth product, degrading product coal quality. This condition is indicated by the high and high-high level alarms on each LIC, but those alarms do not trigger automatic corrective action; recovery (R) is maintained but concentrate ash (ca) rises, reducing saleable product value.
- Equipment tags: [CFC001-LCV01, CFC002-LCV01, CFC003-LCV01, CFC004-LCV01, CFC005-LCV01, CFC006-LCV01]
- Sensor tags: [CFC001-LIC01, CFC002-LIC01, CFC003-LIC01, CFC004-LIC01, CFC005-LIC01, CFC006-LIC01]

---

**4. Low liquid level / high froth depth (>1.2 m) — froth collapse and recovery loss**
When liquid level falls below setpoint the froth depth exceeds 1.2 m. At this depth the froth cannot support its own weight before reaching the overflow lip and collapses back into the pulp zone, returning floated coal to the tails stream. Excessive wash water penetration at this depth also strips product coal from the froth. Both mechanisms reduce yield (y) and therefore recovery (R = y × (100 − ca) / (100 − fa)) without a compensating improvement in product ash. This condition is indicated by the low and low-low level alarms on each LIC, but again no automatic corrective action is initiated; the operator must manually adjust the LCV setpoint or address the root cause.
- Equipment tags: [CFC001-LCV01, CFC002-LCV01, CFC003-LCV01, CFC004-LCV01, CFC005-LCV01, CFC006-LCV01]
- Sensor tags: [CFC001-LIC01, CFC002-LIC01, CFC003-LIC01, CFC004-LIC01, CFC005-LIC01, CFC006-LIC01]

---

**5. Alarm-only level protection with no automatic corrective action — delayed operator response prolongs off-spec operation**
All four level alarm states (low, low-low, high, high-high) on every Microcel level controller are configured purely for operator information. The control system takes no automatic corrective action when any alarm triggers. This architectural choice means that the duration and severity of any level excursion is entirely dependent on how quickly an operator identifies the alarm, diagnoses the cause, and intervenes. During high-workload periods or overnight shifts with reduced staffing, alarms can persist for extended periods, during which either high-ash product or low-recovery tails discharge continues uncorrected. The risk is compounded across six Microcels operating in parallel.
- Equipment tags: [CFC001-LCV01, CFC002-LCV01, CFC003-LCV01, CFC004-LCV01, CFC005-LCV01, CFC006-LCV01]
- Sensor tags: [CFC001-LIC01, CFC002-LIC01, CFC003-LIC01, CFC004-LIC01, CFC005-LIC01, CFC006-LIC01]

---

## Air Sparging System Issues

**6. Air compressor failure (one or more units) — reduced air supply pressure and flow to all Microcels**
Six compressors (CCO001–CCO006) are divided into two sets of three, one set per module, all piped to a common manifold feeding two shared air receivers (CAR003/CAR004). Loss of one or more compressors in a set reduces the delivered pressure to the common manifold. Because compressor load/unload setpoints are adjusted manually at each compressor panel, a failed or tripped unit may not be immediately obvious from the control room. Reduced manifold pressure propagates to all Microcels served by that receiver: the air flow controllers (FICs) may not achieve their setpoints, reducing bubble generation in the spargers, lowering flotation kinetics, and reducing recovery across multiple cells simultaneously.
- Equipment tags: [CCO001, CCO002, CCO003, CCO004, CCO005, CCO006, CAR003, CAR004]
- Sensor tags: [CCO001-FIC01, CCO002-FIC01, CCO003-FIC01, CCO004-FIC01, CCO005-FIC01, CCO006-FIC01]

---

**7. Air receiver pressure transmitter failure or drift — incorrect compressor loading signal and uncorrected manifold pressure**
Pressure transmitters atop each air receiver (CAR003, CAR004) provide the signal that governs compressor load/unload cycling. If a transmitter fails high, compressors unload prematurely and manifold pressure drops; actual receiver pressure may fall well below the setpoint while the compressors sit idle. If a transmitter fails low, compressors load unnecessarily and may over-pressurise the manifold, driving excessive air flow through all Microcels and causing over-aeration. Either failure affects all cells on that module simultaneously and is not corrected automatically.
- Equipment tags: [CAR003, CAR004, CCO001, CCO002, CCO003, CCO004, CCO005, CCO006]
- Sensor tags: [CCO001-FIC01, CCO002-FIC01, CCO003-FIC01, CCO004-FIC01, CCO005-FIC01, CCO006-FIC01]

---

**8. Manual compressor pressure setpoint drift — systematic under- or over-aeration across the module**
Each compressor's load/unload pressure setpoint is adjusted manually at the compressor panel rather than through the DCS. Manual setpoints are susceptible to drift over time (vibration, inadvertent adjustment, panel wear) and are not continuously monitored or alarmed. A gradual reduction in setpoint causes the compressors to unload at lower pressure, reducing available air to all Microcels on the module. Because the change is gradual and there is no setpoint deviation alarm, operators may not detect it until froth characteristics deteriorate noticeably, by which time significant recovery loss has already occurred.
- Equipment tags: [CCO001, CCO002, CCO003, CCO004, CCO005, CCO006]
- Sensor tags: [CCO001-FIC01, CCO002-FIC01, CCO003-FIC01, CCO004-FIC01, CCO005-FIC01, CCO006-FIC01]

---

**9. Air flow controller (FIC) failure — uncontrolled or zero air flow to individual Microcels**
Each Microcel has a dedicated air flow controller (FIC) and air flow control valve (FCV). If the FIC fails in manual or loses its measurement signal (flow meter fault), the FCV may drive fully open (over-aeration, turbulent pulp zone, froth destruction) or fully closed (no bubble generation, recovery drops to near zero for that cell). The pressure compensation logic that uses receiver pressure as a feedforward input also fails if the receiver pressure signal is unavailable, further destabilising air delivery. A single FIC failure affects only one Microcel, but because six cells are in parallel, loss of one cell reduces total circuit throughput and recovery.
- Equipment tags: [CCO001-FCV01, CCO002-FCV01, CCO003-FCV01, CCO004-FCV01, CCO005-FCV01, CCO006-FCV01]
- Sensor tags: [CCO001-FIC01, CCO002-FIC01, CCO003-FIC01, CCO004-FIC01, CCO005-FIC01, CCO006-FIC01]

---

**10. Air flow control valve (FCV) failure — fixed or runaway air flow to a Microcel**
Each Microcel air flow control valve (FCV) modulates air flow based on the FIC output. A valve that fails open delivers maximum air regardless of the controller output, generating excessive turbulence in the pulp zone that destroys froth structure and entrains tailings into the product launder, raising concentrate ash. A valve that fails closed eliminates air sparging entirely; without bubbles, hydrophobic coal particles cannot be transported to the froth and recovery for that cell falls to near zero. Because the air system has no redundant valve per cell, either failure mode requires the Microcel to be isolated for repair.
- Equipment tags: [CCO001-FCV01, CCO002-FCV01, CCO003-FCV01, CCO004-FCV01, CCO005-FCV01, CCO006-FCV01]
- Sensor tags: [CCO001-FIC01, CCO002-FIC01, CCO003-FIC01, CCO004-FIC01, CCO005-FIC01, CCO006-FIC01]

---

**11. Single common manifold architecture — common-cause air supply failure affects all Microcels on a module simultaneously**
All six compressors discharge to a common manifold feeding two shared air receivers. A single discharge line runs from each receiver to the base of its associated Microcels, with individual off-takes to each cell. A failure anywhere in the common manifold or a receiver outlet (blockage, burst, isolation valve inadvertently closed) immediately cuts air to all Microcels served by that receiver. Loss of air sparging across an entire module eliminates flotation recovery for those cells until the fault is isolated and corrected. There is no cross-connect or bypass described that would allow air from one receiver to substitute for the other.
- Equipment tags: [CAR003, CAR004, CCO001, CCO002, CCO003, CCO004, CCO005, CCO006, CCO001-FCV01, CCO002-FCV01, CCO003-FCV01, CCO004-FCV01, CCO005-FCV01, CCO006-FCV01]
- Sensor tags: [CCO001-FIC01, CCO002-FIC01, CCO003-FIC01, CCO004-FIC01, CCO005-FIC01, CCO006-FIC01]

---

**12. Sparger blockage or damage — loss of bubble generation in a Microcel**
Downstream of each FCV the air is reticulated to the spargers inside each Microcel. Spargers can become blocked by scale, fine coal deposition, or slime accumulation, or physically damaged by abrasion or pressure cycling. A blocked sparger reduces bubble surface area and bubble generation rate, lowering the air-to-pulp contact needed for flotation. Recovery for that cell falls approximately in proportion to the reduction in bubble flux. A cracked or ruptured sparger may cause large bubbles (reduced surface area per unit volume) rather than the fine bubble distribution required for efficient flotation, also reducing recovery. Sparger condition cannot be inferred from the FIC measurement alone if the FCV is still passing air; a drop in FIC flow setpoint achievement at normal FCV positions is the indirect indicator.
- Equipment tags: [CCO001-FCV01, CCO002-FCV01, CCO003-FCV01, CCO004-FCV01, CCO005-FCV01, CCO006-FCV01]
- Sensor tags: [CCO001-FIC01, CCO002-FIC01, CCO003-FIC01, CCO004-FIC01, CCO005-FIC01, CCO006-FIC01]

---

**13. Pressure compensation logic failure — incorrect air flow delivery despite on-setpoint FIC reading**
Air flow to each Microcel is pressure-compensated using the air receiver pressure signal (from transmitters on CAR003/CAR004). This feedforward correction adjusts the FCV position to account for varying supply pressure so that volumetric flow at the sparger is consistent. If the receiver pressure transmitter provides a corrupted or failed signal, the pressure compensation logic applies an incorrect correction factor. The FIC may report on-setpoint flow while the actual volumetric flow delivered to the sparger is materially different, causing under- or over-aeration that is not visible to operators monitoring the FIC PV alone.
- Equipment tags: [CAR003, CAR004, CCO001-FCV01, CCO002-FCV01, CCO003-FCV01, CCO004-FCV01, CCO005-FCV01, CCO006-FCV01]
- Sensor tags: [CCO001-FIC01, CCO002-FIC01, CCO003-FIC01, CCO004-FIC01, CCO005-FIC01, CCO006-FIC01]
