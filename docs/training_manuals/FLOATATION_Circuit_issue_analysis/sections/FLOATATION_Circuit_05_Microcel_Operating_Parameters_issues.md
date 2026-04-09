# Section 05 — Microcel Operating Parameters: Issues

---

## Feed Particle Oxidation

**Oxidized / weathered feed — loss of natural hydrophobicity**
Surface oxygen uptake imparts an ionic charge to coal particles, reducing hydrophobicity. Even with diesel addition the flotation response is poor. Yield and coking properties markedly deteriorate; the froth has a greasy, grit-free feel. In extreme cases yield collapses to zero, forcing all feed to the tails thickener. Recovery formula impact: ta rises toward fa (tailings ash approaches feed ash), collapsing the (fa − ta) numerator and driving R toward zero.
- Equipment tags: [Microcel flotation cells, tails thickener]
- Sensor tags: [No dedicated oxidation sensor is mentioned in this section. A feed-slurry ORP (oxidation-reduction potential) transmitter installed on the feed box or classifying sieve bend underflow launder would provide early warning of elevated surface oxidation; pH transmitter on feed slurry (see below)]

**Acidic pH from aggressive surface oxidation**
Severe oxidation generates acid at the particle surface, lowering slurry pH. Low pH further degrades coal hydrophobicity and can attack reagent chemistry. Lime powder addition is required to neutralise, but if undetected, the pH excursion persists and extends the period of recovery loss.
- Equipment tags: [Microcel flotation cells, lime dosing system]
- Sensor tags: [No pH transmitter is mentioned in this section for the flotation feed stream. An inline pH transmitter on the Microcel feed launder or classifying sieve bend underflow would allow operators to detect acid conditions before significant yield loss occurs.]

---

## MIBC (Frother)

**Low MIBC dosage — insufficient bubble numbers, yield depression**
Below the required dosage band (180–215 ml/min), too few bubbles are generated. Coal particles have insufficient bubble surface area to attach and float. Yield falls, the froth appears to "burp" with low mobility, and large bubbles form as smaller ones coalesce. In recovery terms, the effective carrying capacity falls, reducing y and therefore R.
- Equipment tags: [CPU030, CPU031, CPU032, CPU033, CPU034, CPU035]
- Sensor tags: [MIBC flow meters on each dosing pump discharge; froth camera or level transmitter on Microcel froth zone]

**MIBC dosing pump failure — sudden total loss of frother**
A failed pump delivers zero frother to its assigned cell(s). Air fraction drops, froth dies, bubbles burst, and the cell loses recovery entirely. Because multiple pumps (CPU030–CPU035) serve the bank, a single pump failure may only affect a subset of cells, making diagnosis non-obvious without individual pump flow monitoring.
- Equipment tags: [CPU030, CPU031, CPU032, CPU033, CPU034, CPU035]
- Sensor tags: [Individual MIBC dosing pump flow transmitters; pump current/amp monitors on each CPU030–CPU035 motor starter]

**Excess MIBC (>20 ppm in clarified water) — pump cavitation, dewatering overload, high ash product**
Over-dosing MIBC raises the air fraction excessively. Sparger pump amps fluctuate as the pump cavitates, causing manifold pressure swings. The flotation product becomes watery, overloading disc filter dewatering capacity. High-ash slimes that should be rejected by wash water instead report to product because froth carries excess water. Concentrate ash (ca) rises, reducing the selectivity term (fa − ca) and lowering R.
- Equipment tags: [CPU030, CPU031, CPU032, CPU033, CPU034, CPU035, CPU001, CPU002, CPU003, CPU004, CPU005, CPU006]
- Sensor tags: [Clarified water MIBC analyser (ppm); sparger/recycle pump amp meters on CPU001–CPU006; product ash analyser on concentrate stream]

**MIBC strainer blockage — flow restriction equivalent to low MIBC**
A blocked strainer on the MIBC supply line reduces actual frother delivery below the set-point. The pump continues to run and the flow indicator may read normal upstream of the strainer, masking the fault. The cell behaves identically to low MIBC: burping froth, large bubbles, depressed yield.
- Equipment tags: [CPU030, CPU031, CPU032, CPU033, CPU034, CPU035]
- Sensor tags: [Differential pressure transmitter across MIBC strainer; downstream MIBC flow transmitters per pump]

**Bubble size mismatch — bubbles too large or too small**
If MIBC is insufficient or incorrectly blended, bubble diameter moves outside the optimal range. Bubbles that are too large are susceptible to shear forces from turbulence; coal detaches before reaching the overflow lip. Bubbles that are too small lack the buoyancy to lift coal particles unless an impractically large number attach to each particle. Both conditions reduce effective carrying capacity and depress yield and R.
- Equipment tags: [CPU030, CPU031, CPU032, CPU033, CPU034, CPU035, CCO001, CCO002, CCO003, CCO004, CCO005, CCO006]
- Sensor tags: [MIBC dosing flow transmitters; air flow controllers CCO001-FIC01 through CCO006-FIC01; froth imaging camera if installed]

---

## Diesel (Collector)

**Excess diesel dosage — froth dry-out, turbulence, yield loss**
Above the optimal dosage (nominally 10–12 ml/TDS), additional diesel does not coat more coal; instead it forms a film that dries out the froth, reduces froth mobility, flattens the froth surface, and causes a heavy, burping, oily-sheen froth. Turbulence in the cell increases, detaching already-loaded bubbles. Yield falls despite continued collector addition — a counterintuitive outcome that can be missed if operators respond to low yield by adding more diesel.
- Equipment tags: [CPU037, CPU038]
- Sensor tags: [Diesel dosing flow transmitters on CPU037 and CPU038 discharge; Microcel froth camera; product yield and ash analysers]

**Under-dosing diesel — insufficient hydrophobicity, low yield**
Below the required collector rate, coal particles are not adequately coated. Without the hydrophobic surface enhancement that diesel provides, natural oxidation effects are amplified and coal fails to attach robustly to bubbles. Yield and R fall. Under-dosing is operationally distinct from pump failure but has the same directional effect.
- Equipment tags: [CPU037, CPU038]
- Sensor tags: [Diesel flow transmitters on CPU037 and CPU038; product yield monitor; tailings ash analyser]

**Diesel dosing pump failure — total loss of collector, yield collapse**
If either or both diesel dosing pumps (CPU037, CPU038) fail, collector delivery ceases. With no surface hydrophobicity enhancement, yield collapses rapidly, particularly for feeds with any degree of oxidation. The two pumps share a single diesel supply, so a supply-side failure (tank empty, isolation valve closed) disables both pumps simultaneously regardless of pump health.
- Equipment tags: [CPU037, CPU038]
- Sensor tags: [Diesel flow transmitters (no-flow alarm); pump current monitors on CPU037 and CPU038; diesel tank level transmitter]

**Single diesel supply to two dosing pumps — simultaneous loss risk and cross-contamination**
CPU037 and CPU038 draw from a common diesel supply. A supply-side fault (empty tank, blocked line, closed valve) disables both pumps at once, eliminating the redundancy that two pumps would otherwise provide. Conversely, any contamination of the single supply (e.g., water ingress) reaches all dosing streams simultaneously, degrading collector performance across the full circuit without a clear pump-level alarm.
- Equipment tags: [CPU037, CPU038]
- Sensor tags: [Diesel supply header pressure transmitter; diesel tank level transmitter; individual pump discharge flow transmitters]

**Reduced diesel conditioning time — inadequate emulsification, lower effective collector dosage**
Diesel is intentionally dosed at the classifying sieve bend underflow to maximise conditioning time through the piping and launders before the Microcel. Any process bypass that shortens this path (e.g., direct feed to the cell feed box, partial sieve bend bypass) reduces emulsification time. Poorly dispersed diesel delivers less effective hydrophobic coating per unit volume, meaning the actual collector action is lower than the dosed rate implies, depressing yield.
- Equipment tags: [CPU037, CPU038, classifying sieve bends]
- Sensor tags: [Diesel injection point flow transmitter; feed route position switches or flow split indicators on bypass valves]

---

## Wash Water

**Excessive wash water — coal particle detachment from bubbles, yield loss**
Wash water flows downward through the froth to displace entrained high-ash slimes. If the flow rate exceeds the upper operating limit (>250 m³/h), the downward hydraulic force is sufficient to detach coal particles from bubble surfaces. Yield falls as coal reports to tailings. In recovery terms, ta falls (cleaner tailings) but y also falls disproportionately, giving a net decrease in R.
- Equipment tags: [Wash water distribution header, Microcel wash water nozzles]
- Sensor tags: [Wash water flow transmitter / controller on each Microcel; product yield monitor]

**Insufficient wash water — high-ash slimes reporting to concentrate**
Below the lower operating limit (<150 m³/h), hydrophilic fine clay particles that are mechanically entrained in froth water are not adequately displaced. They report to product, raising concentrate ash (ca). The selectivity term (fa − ca) in the recovery formula narrows, reducing R for a given yield. Product quality fails to meet specification.
- Equipment tags: [Wash water distribution header, Microcel wash water nozzles]
- Sensor tags: [Wash water flow transmitter on each Microcel; online product ash analyser; concentrate slurry density transmitter]

**Turbulent or maldistributed wash water flow — localised coal detachment**
Even within the correct total flow range, turbulent or unevenly distributed wash water creates localised high-velocity zones that detach coal from bubbles. The aggregate effect is yield loss without a clear flow-rate alarm trigger, making the root cause difficult to identify from flow readings alone.
- Equipment tags: [Wash water distribution header, Microcel wash water nozzles]
- Sensor tags: [Wash water flow transmitter; individual nozzle differential pressure indicators if fitted; froth imaging camera]

---

## Air Rate

**Low air rate (<1500 m³/h) — yield depression**
Insufficient air produces fewer bubbles, reducing the total bubble surface area available to carry coal. Froth has a burping, low-mobility appearance similar to low MIBC. Yield and R fall. The section specifies 1500 m³/h as the minimum; operation below this threshold warrants compressor inspection.
- Equipment tags: [CCO001, CCO002, CCO003, CCO004, CCO005, CCO006, CAR003, CAR004]
- Sensor tags: [CCO001-FIC01, CCO002-FIC01, CCO003-FIC01, CCO004-FIC01, CCO005-FIC01, CCO006-FIC01; air receiver pressure transmitters on CAR003 and CAR004]

**Excess air rate — froth turbulence, yield loss**
Air flow above the upper operating limit (>1900 m³/h at STP) generates excessive turbulence in the froth zone. Loaded bubbles are disrupted before reaching the overflow lip, and coal detaches, reporting to tailings. Yield and R fall despite high bubble supply. The condition visually resembles "boiling" froth.
- Equipment tags: [CCO001, CCO002, CCO003, CCO004, CCO005, CCO006, CAR003, CAR004]
- Sensor tags: [CCO001-FIC01, CCO002-FIC01, CCO003-FIC01, CCO004-FIC01, CCO005-FIC01, CCO006-FIC01]

**Stopped sparger / recycle pump — turbulence misdiagnosed as excess air**
If a sparger or recycle pump (CPU001–CPU006) stops, air is no longer dispersed into fine bubbles through the sparger mechanism. The undispersed air enters the cell as large slugs, creating violent turbulence that visually resembles excess air or excess diesel. Operators may incorrectly reduce air rate or diesel, worsening the actual problem. The correct response is to identify and restart the stopped pump.
- Equipment tags: [CPU001, CPU002, CPU003, CPU004, CPU005, CPU006]
- Sensor tags: [Recycle pump current/amp monitors on CPU001–CPU006; sparger manifold pressure transmitters; CCO001-FIC01 through CCO006-FIC01 (air flow unchanged despite turbulence, differentiating from true excess-air)]

**Manual air isolation valves partially closed — reduced effective air flow, undetected**
Each sparger has a manual air isolation valve. If any valve is left partially closed (e.g., after maintenance), the effective air delivery to that sparger is reduced below the metered total. The flow controller reads the system total and may not alarm, yet individual cells receive less air than required, depressing yield in those cells. The fault is not revealed by the flow controller alone.
- Equipment tags: [CCO001, CCO002, CCO003, CCO004, CCO005, CCO006, manual air isolation valves at each sparger]
- Sensor tags: [CCO001-FIC01 through CCO006-FIC01 (system-level only — individual sparger pressure transmitters or valve position indicators would be required to detect this fault); sparger manifold pressure transmitters per cell]

---

## Cell Level

**Froth depth too great (>1.2 m) — froth collapse before overflow lip**
When cell level is too low, the distance from the pulp-froth interface to the overflow lip exceeds approximately 1.2 m. The froth cannot sustain itself over this distance and collapses internally, giving a burping appearance. Coal that was attached to bubbles drops back into the pulp and is lost to tailings. Yield and R fall. The condition is difficult to monitor without a physical froth-depth check (rope-and-bottle method).
- Equipment tags: [Microcel flotation cells, cell level control valve]
- Sensor tags: [Microcel pulp level transmitter / controller; froth depth indicator (manual rope-and-bottle — no automated sensor noted; a radar or ultrasonic level transmitter above the froth would provide continuous froth depth monitoring)]

**Froth depth too shallow — insufficient froth residence time, high ash product**
If the cell level is too high, froth depth is reduced below the optimal range. Froth residence time shortens, giving wash water less time to displace entrained high-ash slimes before they overflow to the product launder. Concentrate ash rises and product quality falls. Yield may be maintained or even elevated because more water-entrained material reports to product, but separation selectivity is lost.
- Equipment tags: [Microcel flotation cells, cell level control valve]
- Sensor tags: [Microcel pulp level transmitter / controller; product ash analyser]

---

## Feed Solids Loading

**Below critical solids loading — froth instability, bubble collapse**
If the mass of solids reporting to a Microcel falls below a critical threshold, the bubble population lacks sufficient particle loading to remain stable. Froth burps and collapses. The solution is to take one or more Microcels offline to concentrate the feed solids across fewer cells. Left unaddressed, all cells in the bank suffer from froth instability simultaneously and recovery is lost circuit-wide.
- Equipment tags: [Microcel flotation cells]
- Sensor tags: [Feed flow transmitter and feed density/solids transmitter on each Microcel feed; feed mass flow calculator (derived tag)]

**Above capacity solids loading — bubble overloading, yield loss and high ash**
If feed solids rate exceeds the carrying capacity of the available bubble surface area, bubbles become overloaded. Additional coal that cannot attach to a bubble reports to tailings, reducing yield. Simultaneously, overloaded bubbles are less stable and more susceptible to wash-water detachment, further reducing R. If an offline Microcel is started to distribute the load, the initially low solids loading on the new cell creates a transient froth instability period (see above).
- Equipment tags: [Microcel flotation cells]
- Sensor tags: [Feed flow transmitter and feed density/solids transmitter on each Microcel feed; tailings ash analyser; product yield monitor]
