# Section 01 — Flotation Circuit Description: Issues

---

## Issue 1 — Unequal feed distribution across Microcels due to knife valve maladjustment

Each Microcel receives feed through an air-operated knife valve whose opening is manually adjusted using a DCV to achieve identical volumetric flow to all six cells. If any knife valve is not correctly set — or drifts over time due to wear, actuator response variation, or improper DCV calibration — feed will be unevenly distributed across the Microcel bank. Cells receiving excess feed will be over-loaded (reducing residence time and bubble–particle contact), while under-loaded cells will have excess air relative to solids, promoting froth instability. Both conditions reduce coal recovery. Because there are no dedicated feed flow transmitters on the individual Microcel feed lines (only wash water flow transmitters are mentioned per cell), maldistribution can go undetected until product ash or yield is visibly impacted.

- Equipment tags: [CSB003, CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
- Sensor tags: [CFC001-FIT01, CFC002-FIT01, CFC003-FIT01, CFC004-FIT01, CFC005-FIT01, CFC006-FIT01]

---

## Issue 2 — Fixed orifice restrictor failure causes incorrect split between flotation and desliming screen

The flow split from the Fines Thickening Cyclone Overflow Distributor (CSB107/CSB207) to the Flotation Cell Distribution Box (CSB003) and the Desliming Screen Collection Box (CBX101/CBX201) is governed by a fixed restricting orifice — not an actively controlled valve. If the orifice becomes partially blocked by oversize material, scale, or debris, the flow split will shift. Excess feed diverted to the desliming screen bypasses flotation entirely, reducing flotation throughput and coal recovery. Conversely, orifice erosion increases the proportion of desliming screen overflow (high-clay material) reporting to flotation, raising feed ash and reducing separation efficiency. There is no flow measurement instrument cited on either off-take leg; the split ratio cannot be monitored in real time.

- Equipment tags: [CCY104, CCY204, CSB107, CSB207, CSB003, CBX101, CBX201]
- Sensor tags: []

---

## Issue 3 — Dart valve (Microcel Feed Valve) failure in open position prevents isolation

The Dart Valves (CFC001-FSV01 through CFC006-FSV01) provide the only means of isolating individual Microcels from flotation feed. The section notes they have been modified to be double-acting (high-pressure air can both raise and lower the dart). If a dart valve fails open (e.g. air supply loss to the closing circuit, actuator seal failure, or mechanical jam), the corresponding Microcel cannot be isolated for maintenance without shutting down the entire CSB003 distributor box, taking all six cells offline. During reduced-module operation (one module, three cells active) this creates a single-point-of-failure: the inability to isolate one cell forces continued operation of a cell that may require maintenance, risking mechanical damage and unplanned shutdown.

- Equipment tags: [CSB003, CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
- Sensor tags: [CFC001-FSV01, CFC002-FSV01, CFC003-FSV01, CFC004-FSV01, CFC005-FSV01, CFC006-FSV01]

---

## Issue 4 — Dart valve failure in closed position during five-cell operation over-loads remaining cells

If one Dart Valve fails closed during full two-module (six-cell) operation, the section states the full flotation feed can be directed through the remaining five cells. However, if a second dart valve subsequently fails closed, only four cells are available and each cell must process significantly higher feed volumetric flow, reducing residence time and bubble–particle contact time. For six cells operating at design capacity, a reduction to four cells represents a 50% increase in per-cell loading. This directly shortens the time available for coal attachment and wash water displacement of ash, raising product ash and reducing recovery. The same risk applies in single-module operation where any dart valve closure leaves only two cells available.

- Equipment tags: [CSB003, CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
- Sensor tags: [CFC001-FSV01, CFC002-FSV01, CFC003-FSV01, CFC004-FSV01, CFC005-FSV01, CFC006-FSV01]

---

## Issue 5 — Loss or reduction of MIBC dosing causes froth collapse and recovery loss

MIBC is dosed into the suction side of each Microcel Recycle Pump (CPU001–CPU006) via dedicated variable-speed MIBC Dosing Pumps (CPU030–CPU035). If any MIBC dosing pump fails or its speed controller malfunctions, the corresponding Microcel loses frother supply. Without adequate MIBC, bubble size increases and froth stability decreases, reducing the bubble surface area available for coal attachment and causing froth to collapse before overflowing the launder. The resulting loss of froth product from the affected cell directly reduces overall circuit yield and recovery. Because each dosing pump is dedicated to one cell, there is no cross-supply redundancy described.

- Equipment tags: [CPU001, CPU002, CPU003, CPU004, CPU005, CPU006, CPU030, CPU031, CPU032, CPU033, CPU034, CPU035]
- Sensor tags: []

---

## Issue 6 — Single diesel dosing circuit — loss of either diesel pump starves all six Microcels

Diesel is sourced via one of only two variable-speed Diesel Dosing Pumps (CPU037/CPU038). The section implies one pump operates at a time (switchable standby arrangement). If the active pump fails and the standby fails to start — or if there is a fault in the common suction/discharge manifold — all six Microcels lose diesel collector simultaneously. Diesel acts as a collector promoting coal hydrophobicity and bubble attachment. Complete loss of diesel collector will cause a step-change drop in coal recovery across the entire flotation circuit; the impact on recovery is circuit-wide, not limited to a single cell.

- Equipment tags: [CPU037, CPU038]
- Sensor tags: []

---

## Issue 7 — Wash water flow calculation relies on assumed (not measured) spray flows — errors inflate or mask actual Microcel wash water deficiency

The total wash water delivered to the Microcels is calculated by summing the six individual flow transmitter readings and then subtracting an assumed constant 43 m³/h to the coal thickener sprays and 30 m³/h to the deaeration tank spray bar (total 73 m³/h subtracted). If actual spray consumption deviates from these assumed constants (e.g. spray nozzle wear increases flow above 73 m³/h, or a blocked spray manifold reduces it below 73 m³/h), the computed wash water total for the Microcels will be incorrect. An underestimate of wash water delivered to cells will allow high-ash material to bypass the wash zone without triggering the <80% alarm; product ash rises without detection. An overestimate suppresses alarm actuation even when wash water is genuinely deficient.

- Equipment tags: [CPU009, CPU010, CSU002, CTK002, CFI005, CFI006, CTK002-CSY001]
- Sensor tags: [CFC001-FIT01, CFC002-FIT01, CFC003-FIT01, CFC004-FIT01, CFC005-FIT01, CFC006-FIT01]

---

## Issue 8 — Five-minute alarm delay on wash water low-flow allows up to 5 minutes of under-washed concentrate

The wash water low-flow alarm (triggered when measured flow falls below 80% of setpoint for more than 5 minutes) includes a 5-minute delay to tolerate filter backwash cycles. During an actual wash water shortage unrelated to backwash, up to 5 minutes of under-washed froth product will overflow the Microcel launders and report to the deaeration tank before any alarm is raised. At design wash water rates (~200 m³/h per cell, six cells), a 5-minute under-wash event can allow a substantial mass of high-ash material (clay slimes) to bypass the wash zone and contaminate the concentrate, increasing product ash and reducing the value of the clean coal.

- Equipment tags: [CPU009, CPU010, CFI005, CFI006, CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
- Sensor tags: [CFC001-FIT01, CFC002-FIT01, CFC003-FIT01, CFC004-FIT01, CFC005-FIT01, CFC006-FIT01]

---

## Issue 9 — Wash water control valve failure causes uncontrolled wash water flow per cell

Individual Microcel wash water flow is controlled by Microcel Feed Control Valves (CFC001-FCV01 through CFC006-FCV01) with setpoints entered by the operator. If a control valve fails open, wash water to that cell will exceed setpoint; at very high flows, froth is quenched and product is lost over the tailings. If a control valve fails closed, that cell receives no wash water and all froth overflowing the launder will carry entrained high-ash slimes, directly raising product ash. Neither failure mode is caught immediately — the 80% system-level alarm on total wash water may not trigger for a single-cell valve failure if the other five cells' flow maintains the total above the 80% threshold.

- Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
- Sensor tags: [CFC001-FIT01, CFC002-FIT01, CFC003-FIT01, CFC004-FIT01, CFC005-FIT01, CFC006-FIT01, CFC001-FCV01, CFC002-FCV01, CFC003-FCV01, CFC004-FCV01, CFC005-FCV01, CFC006-FCV01]

---

## Issue 10 — Blocked or worn coal thickener clarified water filters restrict total wash water supply to all Microcels

Wash water for the Microcels is sourced exclusively from the Coal Thickener Overflow Sump (CSU002) via Coal Thickener Overflow Pumps (CPU009/CPU010) through Coal Thickener Clarified Water Filters (CFI005/CFI006). Partial blockage of these filters is the explicit trigger for the system alarm. However, if both filters are simultaneously partially blocked (e.g. delayed backwash, high suspended solids loading), wash water supply to all six Microcels will be simultaneously deficient. Reduced wash water across all cells allows ash-bearing slimes to contaminate the froth product, increasing product ash and reducing separation selectivity. With only two filters on a shared supply line, there is no redundant clean-water path if both filters degrade together.

- Equipment tags: [CSU002, CPU009, CPU010, CFI005, CFI006, CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
- Sensor tags: [CFC001-FIT01, CFC002-FIT01, CFC003-FIT01, CFC004-FIT01, CFC005-FIT01, CFC006-FIT01]

---

## Issue 11 — Coal Thickener Overflow Pump failure removes wash water supply to one bank of three Microcels

The interconnection valve on the Coal Thickener Overflow Pump (CPU009/CPU010) discharge manifold is described as normally open, allowing any pump to supply any three Microcels. If a pump fails and the interconnection valve is closed (or fails closed), only three of the six Microcels receive wash water. The three cells without wash water will produce high-ash froth product, raising overall concentrate ash. If the interconnection valve fails open and one pump fails, the remaining pump must supply all six cells; at design flowrates (~200 m³/h × 6 = 1,200 m³/h to cells plus 73 m³/h to sprays), a single pump may be insufficient, causing circuit-wide wash water deficiency.

- Equipment tags: [CSU002, CPU009, CPU010, CFI005, CFI006, CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
- Sensor tags: [CFC001-FIT01, CFC002-FIT01, CFC003-FIT01, CFC004-FIT01, CFC005-FIT01, CFC006-FIT01]

---

## Issue 12 — Re-aeration of froth concentrate in the deaeration tank due to jet entrainment

The section explicitly identifies re-aeration as a risk: if the froth stream free-falls into the Coal Thickener Deaeration Tank (CTK002) rather than running tangentially along the tank wall, jet entrainment of air will re-aerate the slurry. Re-aerated slurry entering the coal thickener will cause flotation froth to persist in the thickener, reducing thickener underflow density, increasing overflow turbidity, and potentially blinding the coal thickener. The tangential entry design mitigates this, but if the entry pipe is misaligned, partially blocked, or if flow rates change substantially (e.g. reduced during low-throughput), the tangential effect is diminished and re-aeration risk increases.

- Equipment tags: [CTK002]
- Sensor tags: []

---

## Issue 13 — Deaeration tank spray bar blockage or low-pressure failure causes persistent froth entering the coal thickener

The Coal Thickener Deaeration Tank Spray Bar (CTK002-CSY001) uses 25 pig's tail sprays operating at 150 kPa to break froth before it exits to the coal thickener. If spray nozzles become blocked (scale, debris), worn (enlarged orifice drops pressure), or if supply pressure falls below 150 kPa, froth breakage efficiency is reduced. Persistent froth entering the coal thickener impairs thickening performance, reduces underflow density, and can cause loss of fine coal to thickener overflow, reducing overall recovery. The spray bar water source (the same clarified water supply to the Microcels) means a filter blockage event simultaneously degrades both Microcel wash water and deaeration spray performance.

- Equipment tags: [CTK002, CTK002-CSY001, CFI005, CFI006, CPU009, CPU010]
- Sensor tags: []

---

## Issue 14 — Microcel recycle pump failure eliminates the recirculation zone and re-flotation of middlings

Each Microcel relies on a dedicated Recycle Pump (CPU001–CPU006) to capture settled middlings and tailings from the lower recycle zone and re-expose them to fresh air bubbles through the 12 sparges. If a recycle pump fails or operates at reduced speed, solids in the lower Microcel bypass the re-flotation zone and report directly to tailings. Recoverable middlings-grade coal that would otherwise attach to bubbles on re-circulation is permanently lost to tailings, directly reducing recovery. The recycle pump also governs sparge mixing intensity; reduced flow means coarser, less uniformly dispersed bubbles and further loss of attachment efficiency.

- Equipment tags: [CPU001, CPU002, CPU003, CPU004, CPU005, CPU006]
- Sensor tags: []

---

## Issue 15 — Alarm masking for offline Microcels creates risk if a cell is inadvertently taken offline mid-shift

The section states that when a Microcel's flotation feed dart valve is in the closed position, wash water and all other alarms for that cell are masked. If a dart valve closes unintentionally (e.g. due to an air supply transient, control system fault, or operator error) during normal operation, all associated instrumentation alarms for that cell will be suppressed. The cell effectively disappears from the alarm system. Feed flow, wash water flow, and any process deviation on that cell go undetected until an operator physically inspects the cell or notices a change in circuit yield or product quality.

- Equipment tags: [CSB003, CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
- Sensor tags: [CFC001-FSV01, CFC002-FSV01, CFC003-FSV01, CFC004-FSV01, CFC005-FSV01, CFC006-FSV01, CFC001-FIT01, CFC002-FIT01, CFC003-FIT01, CFC004-FIT01, CFC005-FIT01, CFC006-FIT01, CFC001-FCV01, CFC002-FCV01, CFC003-FCV01, CFC004-FCV01, CFC005-FCV01, CFC006-FCV01]

---

## Issue 16 — No direct feed flow measurement to individual Microcels prevents detection of per-cell feed imbalance

The section describes wash water flow measurement per cell (via CFC001-FIT01 through CFC006-FIT01, identified as magnetic flowmeters on wash water lines) but does not describe any flow transmitter on the feed slurry line to each Microcel. The only feed flow control mechanism is the manually adjusted knife valve DCV. Without per-cell feed flow measurement, operators cannot verify that equal volumetric flows are reporting to each cell. Maldistribution (Issue 1) will manifest only indirectly through changes in froth level, product ash, or overall yield — all of which are lagging indicators. This gap represents a structural limitation in the ability to diagnose and correct feed distribution problems in real time.

- Equipment tags: [CSB003, CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
- Sensor tags: []

---

## Issue 17 — Classifying cyclone overflow contribution to CSB003 introduces variable feed ash and particle size — no blending control

The Flotation Cell Distribution Box (CSB003) receives feed from three distinct sources: Fines Thickening Cyclone overflow (CCY104/CCY204), Flotation Feed Pumps (CPU109/CPU209), and Classifying Cyclones (CCY102/CCY103 and CCY202/CCY203). Variability in any one feed stream (e.g. a classifying cyclone apex block increasing coarse solids in the overflow, or a thickening cyclone upset changing slurry density) alters the combined feed characteristics to all six Microcels without any blending or conditioning control between CSB003 and the cells. Increased coarse particles or elevated feed ash from any contributing stream will reduce flotation selectivity and raise concentrate ash across the entire bank.

- Equipment tags: [CCY102, CCY103, CCY202, CCY203, CCY104, CCY204, CPU109, CPU209, CSB003]
- Sensor tags: []
