# Section 03 — Coal Thickener: Issues

---

**Wash water rings raised above froth** — When the wash water rings on the Microcels are elevated above the froth layer rather than sitting within it, wash water no longer gravitates down through the froth and into the pulp. This dilutes the flotation product, dropping Microcel discharge solids concentration from the normal 18–20% (w/w) to 15–17% (w/w). The lower feed density reduces Coal Thickener underflow density and increases the hydraulic load on the thickener, slowing settling. Downstream, thinner feed to the Disc Filters reduces filter throughput capacity and may extend cycle times or reduce cake dryness, directly reducing plant yield delivered to the product conveyor.
- Equipment tags: [CTH002, CTK002, CFI001, CFI002]
- Sensor tags: [CPU007-DIT01, CPU007-FIT01, CSB010-LIT01]

---

**Flodose sensor fouling by floc gels** — The Flodose unit (CTH002-CLA001) draws samples from the thickener centre-well. Floc gels entrained in the sample can coat or foul the photo-detector, causing it to read incorrectly low settling rates. The control system interprets this as underflocculation and drives flocculant dosing upward. Resulting over-flocculation causes excessively dense, sticky floc networks in the thickener bed that trap moisture, raising filter cake moisture content and reducing filter throughput. Mass flowrate of product to the conveyor falls. Operators may also see the dosing pumps running at or near 100% without process justification.
- Equipment tags: [CTH002, CTH002-CLA001, CPU043, CPU044, CAG002, CFP001]
- Sensor tags: [CTH002-CLA001, CPU007-DIT01]

---

**Probe calibration neglect causing floc overdosing** — If the Flodose photo-detector probe and settling cylinder are not calibrated regularly (required when turbidity exceeds 2% or after cleaning), the Wedgewood 612 digital readout drifts out of the acceptable 0–2 range into the 3–10 (poor) band. The sensor then misreports settling performance, leading the dosing control to chronically overdose flocculant. Over-flocculated solids form a compacted, moisture-retaining bed; filter cake moisture rises, vacuum filtration efficiency falls, and product moisture on the conveyor increases. In severe cases, excess floc can migrate into the thickener overflow, raising suspended solids in the wash water circuit.
- Equipment tags: [CTH002, CTH002-CLA001, CPU043, CPU044]
- Sensor tags: [CTH002-CLA001, CPU007-DIT01]

---

**Floc dosing pumps running at 100% without operator correction** — If the Anionic Floc Dosing Pumps (CPU043/CPU044) reach their maximum output and the Flodose control loop is not corrected (e.g. pump left in manual, flocculant supply issue, or Flodose feedback fault), the thickener receives insufficient flocculant. Fine coal particles remain unsettled and are carried out in the overflow. This increases suspended solids in the Coal Thickener Overflow Tank, contaminates wash water supplied to the Microcels and Disc Filter sprays, and reduces overall coal recovery. The fine solids loss directly reduces R = 100 × (100 − ca) × (fa − ta) / ((100 − fa) × (ca − ta)) by increasing effective tailings ash (ta falls as coal reports to overflow) and degrading separation efficiency.
- Equipment tags: [CTH002, CTH002-CLA001, CPU043, CPU044, CFP001, CAG002]
- Sensor tags: [CTH002-CLA001, CPU007-DIT01, CPU007-FIT01]

---

**Over-flocculation — elevated product moisture on filters** — Excessive flocculant dose, whether from sensor fouling, calibration drift, or manual pump override, causes over-flocculation of the thickener bed. The dense floc network traps free water within the floc structure, increasing underflow moisture even when underflow density appears adequate. This trapped moisture is carried through to the Disc Filters, raising filter cake moisture beyond target and reducing product quality. Higher cake moisture also reduces effective throughput of the vacuum filters as dewatering cycles must work harder for the same dry solids yield.
- Equipment tags: [CTH002, CPU043, CPU044, CAG002, CFP001, CFI001, CFI002]
- Sensor tags: [CPU007-DIT01, CTH002-CLA001]

---

**Rake torque overload — bed compaction and potential rake failure** — The thickener rake rotates at approximately 0.12 rpm. Load cells on the rake drive gearbox (CTH002-QIC01) monitor torque and adjust rake height automatically. If the solids inventory in the thickener builds faster than the underflow pump removes it (e.g. during high flotation yield periods or if the underflow pump slows), the bed compacts and torque increases. If torque load cells fail or the system response is inadequate, the rake cannot be raised in time, risking mechanical failure of the rake drive. A failed rake results in a full thickener bogging event — complete loss of underflow and shutdown of the Disc Filter feed circuit, halting production.
- Equipment tags: [CTH002, CPU007]
- Sensor tags: [CTH002-LI01, CTH002-PT01, CTH002-QIC01, CPU007-DIT01]

---

**Bed pressure transmitter unreliable for control — undetected bed build-up** — The Coal Thickener Bed Pressure Transmitter (CTH002-PT01) is explicitly stated as not reliable enough for control purposes. The control system therefore relies on rake height (CTH002-LI01) and underflow density (CPU007-DIT01) to infer bed level. If the bed builds up in a manner that does not immediately affect rake torque or underflow density, it can go undetected until the rake is mechanically stressed. Operators have no direct, reliable instrument for bed inventory, increasing the risk of a bogging event during periods of variable flotation throughput.
- Equipment tags: [CTH002]
- Sensor tags: [CTH002-PT01, CTH002-LI01, CTH002-QIC01, CPU007-DIT01]

---

**Underflow density falling below target range — filters closed, production halted** — If underflow density (CPU007-DIT01) falls below the operator-nominated band (nominally 35–40% solids), the control system closes both Disc Filter Feed Valves (CFI001-FSV01 and CFI002-FSV01) and recirculates underflow back to the Coal Thickener Deaeration Tank (CTK002) until density recovers. During this period, the Disc Filters receive no feed and production is halted. Recirculated material re-enters the thickener, increasing the hydraulic load and potentially further diluting the bed if high water volumes accompany the recirculated stream. Extended low-density events can starve the filter circuit for significant periods, directly reducing shift yield.
- Equipment tags: [CTH002, CPU007, CTK002, CFI001, CFI002, CSB010]
- Sensor tags: [CPU007-DIT01, CPU007-FIT01, CSB010-LIT01, CFI001-FSV01, CFI002-FSV01]

---

**Cascade control slowness (60-minute PI time constant) — slow density response during transients** — The cascade control loop that adjusts the solids mass flowrate setpoint of CPU007-FIC01 in response to density deviations uses PI control with a time constant of approximately 60 minutes. During rapid changes in flotation feed rate or fines content, this slow integral response means the thickener underflow density can drift well outside the target band before the control system corrects. The operator must either manually disable cascade control and adjust flowrate directly, or accept prolonged periods of off-specification underflow density — both of which risk filter throughput disruption or product quality excursions.
- Equipment tags: [CTH002, CPU007]
- Sensor tags: [CPU007-DIT01, CPU007-FIT01, CPU007-FIC01]

---

**Coal solids density assumption (1400 kg/m³) — mass flowrate calculation error** — The Coal Thickener Underflow Pump Flow Controller (CPU007-FIC01) calculates actual coal solids mass flowrate using a fixed assumed coal solids density of 1400 kg/m³. If the actual in-situ density of the coal solids differs from this value (e.g. due to varying ash content, particle size distribution, or entrained air), the calculated mass flowrate will be incorrect. The control system will then set an incorrect pump speed to achieve the nominal solids mass flow setpoint — delivering either too much or too little solids to the Disc Filters. Under-delivery allows the thickener bed to build toward a bogging risk; over-delivery exceeds filter capacity and degrades cake quality and moisture.
- Equipment tags: [CTH002, CPU007]
- Sensor tags: [CPU007-DIT01, CPU007-FIT01, CPU007-FIC01]

---

**Minimum pipeline velocity alarm — slurry settling in underflow line** — The Coal Thickener Underflow Pump Flow Transmitter (CPU007-FIT01) has a low flowrate alarm set at a fixed value corresponding to the minimum velocity needed to keep slurry in suspension in the underflow pipeline. If pump speed drops below this threshold (e.g. during density control corrections, pump fault, or operator manual intervention), slurry velocity may fall below the settling velocity of the coarser solids fraction. Solids can settle in the underflow line, causing partial or full pipeline blockage. A blocked underflow line forces shutdown of the filter feed circuit and may require significant time and water to clear, with associated production loss.
- Equipment tags: [CPU007, CSB010, CFI001, CFI002]
- Sensor tags: [CPU007-FIT01, CPU007-FIC01, CSB010-LIT01]

---

**Coal Thickener Overflow water filter blockage — wash water starvation to Microcels** — Clean overflow water from the Coal Thickener is pumped by CPU009 and CPU010 through inline filters before distribution to Coal Thickener sprays, Coal Thickener Deaeration Tank sprays, Microcel wash water rings, and Disc Filter sprays. If the inline overflow filters (CFI005/CFI006) become blocked with residual fine solids or floc carry-over, flow to all downstream spray and wash water consumers is reduced or lost. Reduced wash water to the Microcel wash water rings directly degrades froth washing efficiency, raising concentrate ash (ca) and reducing recovery R. Reduced spray water to the Disc Filters impairs cake washing and filter cloth cleaning.
- Equipment tags: [CTH002, CPU009, CPU010, CFI005, CFI006, CFI001, CFI002]
- Sensor tags: [CPU007-DIT01]

---

**Single underflow pump CPU007 — single point of failure for entire filter feed circuit** — The entire Coal Thickener underflow and filter feed circuit depends on a single pump, CPU007, to transfer thickened product from the thickener to the Disc Filters via the Filter Feed Box (CSB010). There is no installed standby pump described for this duty. Any mechanical failure of CPU007 (seal failure, impeller wear, VSD fault, motor trip) immediately halts all feed to both Disc Filters (CFI001 and CFI002), stopping production dewatering entirely. The thickener will continue to receive flotation product from the Microcels and will begin to fill, potentially leading to bed build-up, rake torque overload, and a bogging event if the outage is prolonged.
- Equipment tags: [CTH002, CPU007, CSB010, CFI001, CFI002]
- Sensor tags: [CPU007-DIT01, CPU007-FIT01, CSB010-LIT01, CTH002-LI01, CTH002-QIC01]
