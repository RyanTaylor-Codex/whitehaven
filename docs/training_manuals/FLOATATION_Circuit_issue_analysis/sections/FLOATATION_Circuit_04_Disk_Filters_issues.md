# Section 04 — Disk Filters: Issues

---

## Issue 1 — Over-flocculation at filter bath — elevated product moisture

When the Anionic Flocculant Pump (CPU045) is run at excessive speed, the slurry is over-flocculated. The resulting floc structure traps additional moisture within the filter cake during the form zone, preventing the vacuum drying step from reducing cake moisture to specification. Elevated product moisture increases the effective ash yield at the point of sale and may cause handling issues on the product conveyor. In recovery terms, while solids are not directly lost, a wetter cake may indicate reduced cake thickness and inconsistent form-zone performance, undermining the reliability of the separation. The effect on R is indirect: higher cake moisture can mask the true concentrate ash %, distorting quality signals used to set upstream setpoints.

- Equipment tags: [CPU045]
- Sensor tags: [CFI001-LIT01, CFI002-LIT02]

---

## Issue 2 — Under-flocculation or CPU045 off — ultra-fines blinding filter cloth pores, high filtrate solids loss

If the Anionic Flocculant Pump (CPU045) is switched off or running below the effective dosing rate, ultra-fine coal particles migrate through the filter cake rather than being captured within its open structure. These fines blind the filter cloth pores over time, progressively reducing the filtrate flow rate and the effective vacuum across the cake. Simultaneously, a greater proportion of ultra-fines report to the filtrate, pass through the barometric legs into the Disc Filter Seal Sump (CSU011), and are then pumped to the Coal Thickener Deaeration Tank (CTK002). This creates a product loss loop: clean coal ultra-fines that should appear in the filter cake concentrate instead circulate back through the thickener, depressing effective yield. In R terms: fa (feed ash) is unchanged but the effective ca rises as clean fines are lost to filtrate, and ta falls as clean coal inflates the tailings-equivalent stream returning to the thickener, both effects reducing R.

- Equipment tags: [CPU045, CFI001, CFI002, CFR001, CFR002, CSU011, CPU026, CPU027, CTK002]
- Sensor tags: [CFI001-LIT01, CFI002-LIT02, CSU011-LIC01]

---

## Issue 3 — Filter cloth (bag) tears — solids lost to filtrate, re-reporting to thickener deaeration tank (product loss loop)

Each disc segment is covered by a filter bag (30 per disc, 120 total). If a bag tears, the vacuum applied to that segment draws slurry directly into the Disc Filter Filtrate Receiver (CFR001/CFR002) without filtration. These solids then gravitate via the barometric legs into the Disc Filter Seal Sump (CSU011) and are pumped by the Disc Filter Filtrate Pumps (CPU026/CPU027) to the Coal Thickener Deaeration Tank (CTK002). Clean coal that should report to product instead recirculates. The filtrate stream becomes turbid, increasing the solids load on the thickener and reducing effective circuit yield. In R terms, y (yield) falls because clean coal reports to the filtrate rather than the product chute, directly reducing R regardless of ash levels.

- Equipment tags: [CFI001, CFI002, CFR001, CFR002, CSU011, CPU026, CPU027, CTK002]
- Sensor tags: [CFI001-LIT01, CFI002-LIT02, CSU011-LIC01]

---

## Issue 4 — Uneven feed distribution to bath compartments — uneven cake build-up on disc segments

Feed from the Filter Feed Box (CSB010) passes through a four-way manifold that directs slurry to each bath compartment below the liquid surface. If the manifold or any of the four feed ports becomes partially blocked or scaled, one or more compartments receive less feed than others. Although the bath compartment walls terminate below the liquid level to equalise level across compartments, a sustained reduction in feed to a compartment reduces local solids concentration. The affected disc segments build a thinner or less consistent cake, reducing filtration area utilisation and effective throughput. Thinner cakes may also discharge incompletely during snap blow, allowing rewetting of segments upon re-immersion. The net effect is reduced circuit throughput and potentially higher product moisture on affected segments.

- Equipment tags: [CSB010, CFI001, CFI002]
- Sensor tags: [CFI001-LIT01, CFI002-LIT02]

---

## Issue 5 — Solids settling in filter bath during rotation stoppage with feed continuing

The rotation of the disc in the bath agitates the slurry, preventing solids from settling. If disc rotation stops (e.g. due to a speed controller fault or mechanical trip) while feed continues to enter the bath from the Filter Feed Box (CSB010), solids rapidly settle to the bath floor. Settled solids can bog the stationary discs; the manual notes this risk explicitly as the reason dump valves are opened on shutdown. If solids set around the disc segments, restarting the filter risks mechanical damage to the disc assembly. Recovery impact is indirect: the filter is taken out of service for cleaning, reducing circuit throughput and potentially forcing feed diversion.

- Equipment tags: [CFI001, CFI002, CSB010, CFI001-FCV01, CFI001-FCV02, CFI001-FCV03, CFI001-FCV04, CFI002-FCV01, CFI002-FCV02, CFI002-FCV03, CFI002-FCV04]
- Sensor tags: [CFI001-LIT01, CFI002-LIT02, CFI001-SIC01, CFI002-SIC01]

---

## Issue 6 — Low vacuum — cake moisture too high, product specification failure

The Disc Filter Vacuum Pumps (CVP001/CVP002) are designed to pull -70 kPa gauge. If vacuum falls below this setpoint — due to pump wear, seal water temperature rise, air leaks in pipework, or a receiver/barometric leg issue — the driving force drawing filtrate through the cake is reduced. Less liquid is extracted during both the submerged form zone and the above-bath drying zone. The result is a wetter filter cake that may exceed product moisture specification. Additionally, reduced vacuum lowers the air-through-cake drying effect in the final arc before snap blow, compounding the moisture problem. The vacuum system includes a local pressure gauge with a digital low-vacuum alarm/trip; the alarm is masked for one minute at startup and shutdown.

- Equipment tags: [CVP001, CVP002, CFR001, CFR002, CFI001, CFI002]
- Sensor tags: [CFI001-LIT01, CFI002-LIT02]

---

## Issue 7 — Cooling water loss to vacuum pumps — vacuum pump trip, full filter shutdown

The liquid ring vacuum pumps (CVP001/CVP002) require a continuous supply of cooling water from the Cooling Water Head Tank (CTK005), maintained by the Cooling Water Pump (CPU023) drawing from the Cooling Water Sump (CSU008). Flow switches monitor water flow to each vacuum pump and will trip the pump on low/no-flow detection (except during startup and shutdown). If the Cooling Water Pump (CPU023) fails, or if the supply line to the head tank loses flow, the head tank level falls. Once head tank level drops sufficiently, cooling water flow to the vacuum pumps ceases, the flow switches detect the loss, and the vacuum pumps trip. With vacuum lost, filtration ceases entirely, the filter cake cannot form or discharge, and both disc filters must be shut down. This is a full throughput loss event for the filter circuit.

- Equipment tags: [CVP001, CVP002, CPU023, CTK005, CSU008]
- Sensor tags: [CTK005-LIC01, CPU023-LSH01, CTK005-LCV01]

---

## Issue 8 — Seal sump level too high (>90%) — overflow on simultaneous filter shutdown

The Disc Filter Seal Sump (CSU011) is common to both filters. Its level is controlled by the speed of the Disc Filter Filtrate Pumps (CPU026/CPU027) via the Disc Filter Seal Sump Level Controller (CSU011-LIC01). If the operator sets the level setpoint above approximately 90%, or if the filtrate pump control fails to maintain level below this threshold, the seal sump will overflow when both disc filters are shut down simultaneously. On simultaneous shutdown, filtrate flow from both receivers drains rapidly into the sump; at levels above 90% the sump lacks the volume headroom to absorb this surge without overflowing. Overflow results in a wet area housekeeping event and potential loss of the barometric leg seal integrity.

- Equipment tags: [CSU011, CPU026, CPU027, CFI001, CFI002]
- Sensor tags: [CSU011-LIC01]

---

## Issue 9 — Seal sump level below 1 m — filters cannot start

The Disc Filter Seal Sump (CSU011) must hold a level above 1 m before either disc filter can be started. The 1 m minimum ensures that when vacuum is applied to the Disc Filter Filtrate Receiver, the barometric legs can fully form without drawing the seal leg compartment level down to the bottom of the barometric leg pipe (which terminates 250 mm above the sump floor). If level is below 1 m, the interlock prevents filter startup. The automatic makeup valve (CSU011-FSV01) adds clarified water when level falls below 1 m, but a failure of this valve or a rapid drawdown event could leave the sump below 1 m and prevent filter restart after a trip, directly delaying throughput recovery.

- Equipment tags: [CSU011, CPU026, CPU027, CFI001, CFI002]
- Sensor tags: [CSU011-LIC01]

---

## Issue 10 — Barometric leg loss — vacuum collapse, cake moisture spike

The barometric legs (300NB pipe, terminating 250 mm above the seal sump floor) maintain a continuous liquid seal between the Disc Filter Filtrate Receivers (CFR001/CFR002) under vacuum and the atmospheric Disc Filter Seal Sump (CSU011). If the liquid level in the seal leg compartment falls to below the bottom of the barometric leg pipe — due to pump over-speed, seal sump level control failure, or a rapid drop in filtrate input — air is admitted through the barometric leg. This collapses the vacuum in the filtrate receiver, destroying the driving force for filtration across all 120 disc segments simultaneously. Cake moisture spikes and product from the remaining rotation cycle will not meet specification. Recovery of vacuum requires the sump to be refilled and filters to be restarted, causing throughput interruption.

- Equipment tags: [CFR001, CFR002, CSU011, CPU026, CPU027]
- Sensor tags: [CSU011-LIC01]

---

## Issue 11 — Snap blow pressure insufficient — cake not discharged, segments re-immersed carrying cake back into bath

The snap blow air system (Disc Filter Air Blowers CFA001/CFA002 delivering 50 kPa to Disc Filter Snap Blow Tanks CFR003/CFR004) provides the sudden air blast that flexes the filter bags and ejects the cake. If snap blow pressure is insufficient — due to blower degradation, a leak in the snap blow air circuit, or a faulty snap blow feed valve — the blast is too weak to fully flex the filter bags. The undischarged cake remains on the segment as it sweeps back into the bath compartment on the next rotation. The cake-laden segment re-immerses in the slurry bath, causing rewetting of the retained cake and potential contamination of the bath slurry with partially dried filter cake material. Disc loading increases progressively as undischarged cake accumulates, reducing filtration area, increasing bath level, and ultimately forcing a reduction in feed rate or a filter shutdown. A local pressure gauge provides a digital low-pressure alarm (masked at startup and shutdown).

- Equipment tags: [CFA001, CFA002, CFR003, CFR004, CFI001-FSV07, CFI002-FSV07, CFI001, CFI002]
- Sensor tags: [CFI001-LIT01, CFI002-LIT02]

---

## Issue 12 — Snap blow valve failures — incomplete cake discharge, disc loading increases

The Disc Filter Snap Blow Feed Valves (CFI001-FSV07/CFI002-FSV07) control the timed release of compressed air from the snap blow tanks to each segment group. If these valves fail in a partially-open or closed position, the snap blow pulse is weakened or absent for the affected disc. Without a full air blast, filter bags do not flex sufficiently to shed the cake. Retained cake segments accumulate cake on subsequent rotations, reducing the effective filtration surface, increasing bath level (as less solids are removed per revolution), and causing the bath level controller to increase disc rotational speed. Higher speed reduces the time each segment spends submerged and in the drying zone, which may further degrade cake quality. If the valve fails open, continuous air bleed through the snap blow tank reduces available snap blow pressure for the next discharge cycle.

- Equipment tags: [CFI001-FSV07, CFI002-FSV07, CFR003, CFR004, CFI001, CFI002]
- Sensor tags: [CFI001-LIT01, CFI002-LIT02, CFI001-SIC01, CFI002-SIC01]

---

## Issue 13 — Disc Filter Level Transmitter failure — speed control errors leading to bath overflow or starvation

The Disc Filter Level Transmitters (CFI001-LIT01/CFI002-LIT02) are the primary sensing element for the bath level control loop. The level signal drives the Disc Filter Level Controller (CFI001-LIC01/CFI002-LIC01) which in turn adjusts the Disc Filter Speed Controller (CFI001-SIC01/CFI002-SIC01). If a level transmitter fails high (reading higher than actual level), the controller commands an increase in disc rotation speed. The shorter submersion time per segment reduces cake thickness and increases product moisture. If it fails low (reading lower than actual level), the controller slows the disc rotation, segments remain submerged longer than necessary, and eventually the bath overflows as solids accumulate faster than the discs can process them. Either failure mode directly undermines the mass balance between feed rate and filtration rate, degrading circuit performance.

- Equipment tags: [CFI001, CFI002]
- Sensor tags: [CFI001-LIT01, CFI002-LIT02, CFI001-SIC01, CFI002-SIC01]

---

## Issue 14 — Disc Filter Filtrate Pumps failure — seal sump overflow, barometric leg flooding

The Disc Filter Filtrate Pumps (CPU026/CPU027) remove filtrate from the Disc Filter Seal Sump (CSU011) and transfer it to the Coal Thickener Deaeration Tank (CTK002). If both pumps fail simultaneously (e.g. electrical fault, loss of seal water, or control system failure), filtrate continues to drain from the receivers via the barometric legs but cannot be removed from the sump. The sump level rises; if it exceeds approximately 90%, overflow occurs. If the level continues to rise and reaches the bottom of the barometric leg pipe terminus, the barometric leg floods, vacuum collapses in the filtrate receivers, and filtration ceases entirely. Loss of both pumps therefore triggers a cascade: sump overflow followed by vacuum collapse and full filter shutdown.

- Equipment tags: [CPU026, CPU027, CSU011, CFR001, CFR002, CTK002]
- Sensor tags: [CSU011-LIC01]

---

## Issue 15 — Cooling Water Pump (CPU023) failure — vacuum pump trip

The Cooling Water Pump (CPU023) recycles water from the Cooling Water Sump (CSU008) to the Cooling Water Head Tank (CTK005), maintaining the constant supply required by the liquid ring vacuum pumps. If CPU023 fails, the head tank level falls as water is consumed by the vacuum pumps and lost via evaporation, discharge separator blowdown, and system purge. The Cooling Water Head Tank Level Control Valve (CTK005-LCV01) attempts to add makeup water when level falls below 85%, but if the pump fails and no other water source is available, the head tank eventually empties. Loss of water flow to the vacuum pumps is detected by flow switches, which trip CVP001 and/or CVP002. With vacuum lost, filtration across both disc filters ceases, the product conveyor starves, and circuit throughput drops to zero until the cooling water system is restored.

- Equipment tags: [CPU023, CSU008, CTK005, CVP001, CVP002]
- Sensor tags: [CTK005-LIC01, CPU023-LSH01, CTK005-LCV01]
