# FLOATATION Circuit — Master Issues File

Consolidated from all section issues files. Section headings reference the corresponding issues files in `sections/`.

---

## Section 01 — Flotation Circuit Description

*Source: `sections/FLOATATION_Circuit_01_Circuit_Description_issues.md`*

- **Unequal feed distribution across Microcels due to knife valve maladjustment** — knife valves manually set via DCV with no per-cell feed flow measurement; maldistribution produces overloaded and underloaded cells simultaneously, reducing residence time on some and causing froth instability on others, reducing overall recovery without triggering an alarm.
  - Equipment tags: [CSB003, CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
  - Sensor tags: [CFC001-FIT01, CFC002-FIT01, CFC003-FIT01, CFC004-FIT01, CFC005-FIT01, CFC006-FIT01]

- **Fixed orifice restrictor failure causes incorrect split between flotation and desliming screen** — blockage or erosion of the fixed restricting orifice on the CCY104/CCY204 overflow distributor shifts the proportion of feed bypassing flotation entirely, or increases the clay-rich fraction entering flotation; no flow measurement on either off-take leg.
  - Equipment tags: [CCY104, CCY204, CSB107, CSB207, CSB003, CBX101, CBX201]
  - Sensor tags: []

- **Dart valve failure in open position prevents cell isolation** — a dart valve (CFC001-FSV01 through CFC006-FSV01) failing open removes the only isolation point for that Microcel, forcing full CSB003 shutdown to isolate one cell and taking all six cells offline.
  - Equipment tags: [CSB003, CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
  - Sensor tags: [CFC001-FSV01, CFC002-FSV01, CFC003-FSV01, CFC004-FSV01, CFC005-FSV01, CFC006-FSV01]

- **Dart valve failure in closed position during reduced-cell operation overloads remaining cells** — successive dart valve closures in two-module operation progressively overload remaining cells (50% more feed per cell at four-cell operation), shortening residence time, increasing feed ash to each cell, and raising concentrate ash.
  - Equipment tags: [CSB003, CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
  - Sensor tags: [CFC001-FSV01, CFC002-FSV01, CFC003-FSV01, CFC004-FSV01, CFC005-FSV01, CFC006-FSV01]

- **Loss or reduction of MIBC dosing to any Microcel — froth collapse and recovery loss** — failure of any dedicated MIBC dosing pump (CPU030–CPU035) or its speed controller eliminates frother to that cell; no cross-supply redundancy described; froth collapses, yield for the affected cell drops to near zero.
  - Equipment tags: [CPU001, CPU002, CPU003, CPU004, CPU005, CPU006, CPU030, CPU031, CPU032, CPU033, CPU034, CPU035]
  - Sensor tags: []

- **Single diesel dosing circuit — loss of either pump starves all six Microcels** — with one pump on duty at a time (CPU037/CPU038), any failure of the active pump or the common supply manifold eliminates collector across the entire circuit, causing a step-change drop in circuit-wide recovery.
  - Equipment tags: [CPU037, CPU038]
  - Sensor tags: []

- **Wash water calculation relies on assumed (not measured) spray flows — errors mask or inflate Microcel wash water deficiency** — 73 m³/h subtracted from measured total as a fixed constant; spray nozzle wear or blockage changes actual consumption, corrupting the 80% threshold alarm and allowing high-ash froth to overflow without detection.
  - Equipment tags: [CPU009, CPU010, CSU002, CTK002, CFI005, CFI006, CTK002-CSY001]
  - Sensor tags: [CFC001-FIT01, CFC002-FIT01, CFC003-FIT01, CFC004-FIT01, CFC005-FIT01, CFC006-FIT01]

- **Five-minute alarm delay on wash water low-flow allows up to 5 minutes of under-washed concentrate** — during genuine wash water loss unrelated to backwash cycling, up to 5 minutes of high-ash froth product reports to the deaeration tank before any alarm activates.
  - Equipment tags: [CPU009, CPU010, CFI005, CFI006, CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
  - Sensor tags: [CFC001-FIT01, CFC002-FIT01, CFC003-FIT01, CFC004-FIT01, CFC005-FIT01, CFC006-FIT01]

- **Wash water control valve failure causes uncontrolled wash water flow per cell** — an FCV failing open quenches froth and forces coal to tailings; an FCV failing closed delivers no wash water to that cell, raising concentrate ash for the entire bank; a single-cell failure may not trigger the system-level 80% alarm.
  - Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
  - Sensor tags: [CFC001-FIT01, CFC002-FIT01, CFC003-FIT01, CFC004-FIT01, CFC005-FIT01, CFC006-FIT01, CFC001-FCV01, CFC002-FCV01, CFC003-FCV01, CFC004-FCV01, CFC005-FCV01, CFC006-FCV01]

- **Blocked or worn Coal Thickener clarified water filters restrict total wash water supply to all Microcels** — CFI005/CFI006 on a shared supply line; simultaneous partial blockage of both filters reduces wash water to all six Microcels simultaneously, raising concentrate ash circuit-wide.
  - Equipment tags: [CSU002, CPU009, CPU010, CFI005, CFI006, CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
  - Sensor tags: [CFC001-FIT01, CFC002-FIT01, CFC003-FIT01, CFC004-FIT01, CFC005-FIT01, CFC006-FIT01]

- **Coal Thickener Overflow Pump failure removes wash water supply to one bank of three Microcels** — interconnection valve architecture means a pump failure combined with a valve fault can split wash water supply or leave a single pump unable to supply all six cells at design flow.
  - Equipment tags: [CSU002, CPU009, CPU010, CFI005, CFI006, CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
  - Sensor tags: [CFC001-FIT01, CFC002-FIT01, CFC003-FIT01, CFC004-FIT01, CFC005-FIT01, CFC006-FIT01]

- **Re-aeration of froth concentrate in the deaeration tank due to jet entrainment** — disruption to the tangential entry of the froth launder into CTK002 causes free-falling slurry to entrain air via jet action, re-aerating the thickener feed, impairing settling, and potentially causing persistent froth in the thickener.
  - Equipment tags: [CTK002]
  - Sensor tags: []

- **Deaeration tank spray bar blockage or low-pressure failure causes persistent froth entering the coal thickener** — 25 pig's tail sprays at CTK002-CSY001 share the same clarified water supply as Microcel wash water; filter blockage simultaneously degrades wash water delivery and spray bar pressure, impairing froth breakage and thickener performance at the same time.
  - Equipment tags: [CTK002, CTK002-CSY001, CFI005, CFI006, CPU009, CPU010]
  - Sensor tags: []

- **Microcel recycle pump failure eliminates the recirculation zone and re-flotation of middlings** — each recycle pump (CPU001–CPU006) captures settled middlings and re-exposes them to sparger bubbles; pump failure sends recoverable middlings directly to tails and reduces bubble dispersion quality from coarser sparger output.
  - Equipment tags: [CPU001, CPU002, CPU003, CPU004, CPU005, CPU006]
  - Sensor tags: []

- **Alarm masking for offline Microcels creates risk if a cell is inadvertently taken offline mid-shift** — when a dart valve closes (intentionally or not), all instrumentation alarms for that cell are suppressed; the cell disappears from the alarm system and any process deviation goes undetected until a physical inspection or yield change is noticed.
  - Equipment tags: [CSB003, CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
  - Sensor tags: [CFC001-FSV01, CFC002-FSV01, CFC003-FSV01, CFC004-FSV01, CFC005-FSV01, CFC006-FSV01, CFC001-FIT01, CFC002-FIT01, CFC003-FIT01, CFC004-FIT01, CFC005-FIT01, CFC006-FIT01, CFC001-FCV01, CFC002-FCV01, CFC003-FCV01, CFC004-FCV01, CFC005-FCV01, CFC006-FCV01]

- **No direct feed flow measurement to individual Microcels — feed imbalance undetectable in real time** — no flow transmitter on individual Microcel feed lines; maldistribution from knife valve mis-set manifests only indirectly through froth level, product ash, or yield — all lagging indicators.
  - Equipment tags: [CSB003, CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
  - Sensor tags: []

- **Classifying cyclone overflow contribution to CSB003 introduces variable feed ash and particle size with no blending control** — CSB003 receives three distinct feed sources with no conditioning between the distributor box and the cells; an upstream cyclone upset (apex block, changed overflow density) alters the combined feed characteristics to all six cells without any alarm or corrective mechanism.
  - Equipment tags: [CCY102, CCY103, CCY202, CCY203, CCY104, CCY204, CPU109, CPU209, CSB003]
  - Sensor tags: []

---

## Section 02 — Microcel Level Control and Air System

*Source: `sections/FLOATATION_Circuit_02_Microcel_Level_Control_and_Air_System_issues.md`*

- **Pressure transmitter fouling or drift above the froth-liquid interface — false level reading drives incorrect Larox pinch valve position** — if either transmitter fouls or migrates above the froth-liquid interface, the calculated slurry density and level become unreliable; falsely low level reading closes the LCV (true level rises → high ash product); falsely high reading opens LCV (true level falls → froth collapse and recovery loss); alarms are display-only with no automatic correction.
  - Equipment tags: [CFC001-LCV01, CFC002-LCV01, CFC003-LCV01, CFC004-LCV01, CFC005-LCV01, CFC006-LCV01]
  - Sensor tags: [CFC001-LIC01, CFC002-LIC01, CFC003-LIC01, CFC004-LIC01, CFC005-LIC01, CFC006-LIC01]

- **Larox pinch valve mechanical failure — loss of tails discharge control** — sleeve wear, rubber fatigue, or actuator failure; valve failing open collapses pulp level and froth zone; valve failing closed floods the column until high-ash slurry overflows into product; no automatic corrective action on any alarm state.
  - Equipment tags: [CFC001-LCV01, CFC002-LCV01, CFC003-LCV01, CFC004-LCV01, CFC005-LCV01, CFC006-LCV01]
  - Sensor tags: [CFC001-LIC01, CFC002-LIC01, CFC003-LIC01, CFC004-LIC01, CFC005-LIC01, CFC006-LIC01]

- **High liquid level / low froth depth — high-ash coal reports to product** — froth zone too shallow; wash water volume remains constant but froth depth is insufficient for effective ash displacement before overflow; high-ash gangue reports to concentrate; concentrate ash ca rises; high/high-high alarms are display-only.
  - Equipment tags: [CFC001-LCV01, CFC002-LCV01, CFC003-LCV01, CFC004-LCV01, CFC005-LCV01, CFC006-LCV01]
  - Sensor tags: [CFC001-LIC01, CFC002-LIC01, CFC003-LIC01, CFC004-LIC01, CFC005-LIC01, CFC006-LIC01]

- **Low liquid level / high froth depth (>1.2 m) — froth collapses before overflow lip, recovery loss** — froth cannot support itself over 1.2 m; collapse returns floated coal to tails; excessive wash water penetration strips coal from bubbles; yield y and recovery R fall; low/low-low alarms are display-only.
  - Equipment tags: [CFC001-LCV01, CFC002-LCV01, CFC003-LCV01, CFC004-LCV01, CFC005-LCV01, CFC006-LCV01]
  - Sensor tags: [CFC001-LIC01, CFC002-LIC01, CFC003-LIC01, CFC004-LIC01, CFC005-LIC01, CFC006-LIC01]

- **Alarm-only level protection with no automatic corrective action — delayed operator response prolongs off-spec operation** — all four level alarm states on all six LICs are operator-display only; excursion duration and severity depends entirely on operator response speed; risk compounded across six parallel Microcels during high-workload or low-staffing periods.
  - Equipment tags: [CFC001-LCV01, CFC002-LCV01, CFC003-LCV01, CFC004-LCV01, CFC005-LCV01, CFC006-LCV01]
  - Sensor tags: [CFC001-LIC01, CFC002-LIC01, CFC003-LIC01, CFC004-LIC01, CFC005-LIC01, CFC006-LIC01]

- **Air compressor failure — reduced air supply pressure and flow to all Microcels on the module** — CCO001–CCO006 arranged in two sets of three, one per module, all discharged to common manifolds; loss of one or more compressors reduces manifold pressure; FICs may not achieve setpoints; bubble generation falls and recovery drops across multiple cells simultaneously.
  - Equipment tags: [CCO001, CCO002, CCO003, CCO004, CCO005, CCO006, CAR003, CAR004]
  - Sensor tags: [CCO001-FIC01, CCO002-FIC01, CCO003-FIC01, CCO004-FIC01, CCO005-FIC01, CCO006-FIC01]

- **Air receiver pressure transmitter failure or drift — incorrect compressor load/unload signal and uncorrected manifold pressure** — transmitter failure high causes premature unloading and falling manifold pressure; failure low causes unnecessary loading and over-pressurisation; either failure affects all cells on the module simultaneously.
  - Equipment tags: [CAR003, CAR004, CCO001, CCO002, CCO003, CCO004, CCO005, CCO006]
  - Sensor tags: [CCO001-FIC01, CCO002-FIC01, CCO003-FIC01, CCO004-FIC01, CCO005-FIC01, CCO006-FIC01]

- **Manual compressor pressure setpoint drift — systematic progressive under- or over-aeration across the module** — load/unload setpoints adjusted manually at each compressor panel; not continuously monitored or alarmed; gradual setpoint drift reduces available air to all Microcels on the module with no alert until froth characteristics noticeably deteriorate.
  - Equipment tags: [CCO001, CCO002, CCO003, CCO004, CCO005, CCO006]
  - Sensor tags: [CCO001-FIC01, CCO002-FIC01, CCO003-FIC01, CCO004-FIC01, CCO005-FIC01, CCO006-FIC01]

- **Air flow controller (FIC) failure — uncontrolled or zero air flow to individual Microcels** — FIC failure drives FCV fully open (over-aeration, turbulence, froth destruction) or fully closed (no bubble generation, recovery drops to near zero for that cell); pressure compensation also fails if receiver pressure signal is unavailable.
  - Equipment tags: [CCO001-FCV01, CCO002-FCV01, CCO003-FCV01, CCO004-FCV01, CCO005-FCV01, CCO006-FCV01]
  - Sensor tags: [CCO001-FIC01, CCO002-FIC01, CCO003-FIC01, CCO004-FIC01, CCO005-FIC01, CCO006-FIC01]

- **Air flow control valve (FCV) failure — fixed or runaway air flow to a Microcel** — FCV failing open causes turbulence and high-ash entrainment; FCV failing closed eliminates all air sparging; no redundant valve per cell; either failure requires Microcel isolation for repair.
  - Equipment tags: [CCO001-FCV01, CCO002-FCV01, CCO003-FCV01, CCO004-FCV01, CCO005-FCV01, CCO006-FCV01]
  - Sensor tags: [CCO001-FIC01, CCO002-FIC01, CCO003-FIC01, CCO004-FIC01, CCO005-FIC01, CCO006-FIC01]

- **Single common air manifold architecture — common-cause failure takes down all Microcels on a module** — all compressors discharge to one common manifold per module; a manifold blockage, burst, or inadvertently closed isolation valve immediately cuts air to all Microcels on that module; no cross-connect between modules described.
  - Equipment tags: [CAR003, CAR004, CCO001, CCO002, CCO003, CCO004, CCO005, CCO006, CCO001-FCV01, CCO002-FCV01, CCO003-FCV01, CCO004-FCV01, CCO005-FCV01, CCO006-FCV01]
  - Sensor tags: [CCO001-FIC01, CCO002-FIC01, CCO003-FIC01, CCO004-FIC01, CCO005-FIC01, CCO006-FIC01]

- **Sparger blockage or damage — loss of fine bubble generation in a Microcel** — scale, coal deposition, or physical damage reduces bubble surface area; a cracked sparger produces large bubbles with lower surface-area-to-volume ratio; recovery falls proportionally to the reduction in bubble flux; not reliably detectable from the FIC reading alone.
  - Equipment tags: [CCO001-FCV01, CCO002-FCV01, CCO003-FCV01, CCO004-FCV01, CCO005-FCV01, CCO006-FCV01]
  - Sensor tags: [CCO001-FIC01, CCO002-FIC01, CCO003-FIC01, CCO004-FIC01, CCO005-FIC01, CCO006-FIC01]

- **Pressure compensation logic failure — incorrect air flow delivery despite on-setpoint FIC reading** — corrupted or failed receiver pressure signal causes the feedforward compensation to apply an incorrect correction; FIC reports on-setpoint while actual sparger airflow is materially different; under- or over-aeration goes undetected from control room monitoring.
  - Equipment tags: [CAR003, CAR004, CCO001-FCV01, CCO002-FCV01, CCO003-FCV01, CCO004-FCV01, CCO005-FCV01, CCO006-FCV01]
  - Sensor tags: [CCO001-FIC01, CCO002-FIC01, CCO003-FIC01, CCO004-FIC01, CCO005-FIC01, CCO006-FIC01]

---

## Section 03 — Coal Thickener

*Source: `sections/FLOATATION_Circuit_03_Coal_Thickener_issues.md`*

- **Wash water rings raised above froth — diluted Microcel product reduces filter throughput** — product solids drop from 18–20% to 15–17% w/w; lower density feed increases hydraulic load on thickener and disc filters, slowing settling, extending cycle times, and reducing cake dryness; yield at the product conveyor is reduced.
  - Equipment tags: [CTH002, CTK002, CFI001, CFI002]
  - Sensor tags: [CPU007-DIT01, CPU007-FIT01, CSB010-LIT01]

- **Flodose sensor fouling by floc gels — false low settling rate drives flocculant overdosing** — floc gels coat the photo-detector in CTH002-CLA001, producing a false underflocculation signal; control system drives dosing pumps CPU043/CPU044 upward; over-flocculated bed traps moisture, raises filter cake moisture, and may cause dosing pumps to run at 100% without resolution.
  - Equipment tags: [CTH002, CTH002-CLA001, CPU043, CPU044, CAG002, CFP001]
  - Sensor tags: [CTH002-CLA001, CPU007-DIT01]

- **Probe calibration neglect causing chronic floc overdosing** — Wedgewood 612 digital readout drifts from acceptable 0–2 into 3–10 (poor) range; sensor misreports settling performance; dosing control chronically overdoses flocculant; compacted moisture-retaining bed raises product moisture over the shift; excess floc may migrate to thickener overflow, contaminating wash water.
  - Equipment tags: [CTH002, CTH002-CLA001, CPU043, CPU044]
  - Sensor tags: [CTH002-CLA001, CPU007-DIT01]

- **Floc dosing pumps at 100% without operator correction — underflocculation, fine coal lost to overflow** — pumps at maximum output without correction leave fine coal unsettled; fines carried to overflow contaminate Coal Thickener Overflow Tank and wash water circuit; reduces coal recovery as fine coal is lost rather than reporting to filter product.
  - Equipment tags: [CTH002, CTH002-CLA001, CPU043, CPU044, CFP001, CAG002]
  - Sensor tags: [CTH002-CLA001, CPU007-DIT01, CPU007-FIT01]

- **Over-flocculation — elevated product moisture on disc filters** — excessive flocculant dose from any source (sensor fouling, calibration drift, manual override) creates dense floc networks that trap free water; underflow moisture elevated even when density appears adequate; filter cake exceeds target moisture; effective throughput of vacuum filters reduced.
  - Equipment tags: [CTH002, CPU043, CPU044, CAG002, CFP001, CFI001, CFI002]
  - Sensor tags: [CPU007-DIT01, CTH002-CLA001]

- **Rake torque overload — bed compaction and potential rake failure causing full thickener bog** — if solids inventory builds faster than CPU007 removes it, torque rises; if load cells (CTH002-QIC01) fail or response is inadequate, rake cannot be raised in time; mechanical rake failure causes full thickener bogging event, complete loss of underflow, and shutdown of disc filter feed circuit.
  - Equipment tags: [CTH002, CPU007]
  - Sensor tags: [CTH002-LI01, CTH002-PT01, CTH002-QIC01, CPU007-DIT01]

- **Bed pressure transmitter unreliable for control — undetected bed inventory build-up** — CTH002-PT01 explicitly stated as unreliable; operators rely on rake height and underflow density as indirect bed inventory indicators; bed can build in ways that do not immediately stress the rake or change density, leaving no reliable early warning instrument before a bogging event.
  - Equipment tags: [CTH002]
  - Sensor tags: [CTH002-PT01, CTH002-LI01, CTH002-QIC01, CPU007-DIT01]

- **Underflow density falling below target band — both filter feed valves close, production halted** — density below 35–40% solids triggers closure of CFI001-FSV01 and CFI002-FSV01; disc filters receive no feed; production is halted while density recovers; recirculated material increases thickener hydraulic load, potentially prolonging the low-density event.
  - Equipment tags: [CTH002, CPU007, CTK002, CFI001, CFI002, CSB010]
  - Sensor tags: [CPU007-DIT01, CPU007-FIT01, CSB010-LIT01, CFI001-FSV01, CFI002-FSV01]

- **Cascade control 60-minute PI time constant — slow density correction during feed transients** — 60-minute integral time constant means underflow density can drift well outside target during rapid changes in flotation feed rate; operator must manually disable cascade control or accept prolonged off-specification operation; frequent manual intervention risks inconsistent density delivery to filters.
  - Equipment tags: [CTH002, CPU007]
  - Sensor tags: [CPU007-DIT01, CPU007-FIT01, CPU007-FIC01]

- **Coal solids density fixed assumption (1400 kg/m³) — systematic mass flowrate calculation error** — if actual in-situ coal solids density differs from 1400 kg/m³ (due to ash variation, particle size distribution, or entrained air), the calculated mass flowrate is wrong; pump CPU007 is set to an incorrect speed; under-delivery allows thickener bed to build; over-delivery exceeds filter capacity and degrades cake quality.
  - Equipment tags: [CTH002, CPU007]
  - Sensor tags: [CPU007-DIT01, CPU007-FIT01, CPU007-FIC01]

- **Minimum pipeline velocity alarm breach — slurry settling in underflow line** — CPU007-FIT01 low alarm set at minimum settling velocity; if pump speed drops below this threshold during density corrections or manual intervention, coarse solids settle in the underflow pipeline; partial or full blockage forces filter feed shutdown and potentially extended clearing time.
  - Equipment tags: [CPU007, CSB010, CFI001, CFI002]
  - Sensor tags: [CPU007-FIT01, CPU007-FIC01, CSB010-LIT01]

- **Coal Thickener Overflow water inline filter blockage — simultaneous wash water starvation to Microcels and spray circuits** — CFI005/CFI006 blockage reduces flow to all downstream consumers: Microcel wash water rings, thickener sprays, deaeration tank spray bar, and disc filter sprays; wash water deficiency raises concentrate ash and impairs froth breakage; degradation affects both Microcel performance and thickener feed quality simultaneously.
  - Equipment tags: [CTH002, CPU009, CPU010, CFI005, CFI006, CFI001, CFI002]
  - Sensor tags: [CPU007-DIT01]

- **Single underflow pump CPU007 — single point of failure for entire filter feed and dewatering circuit** — no installed standby pump described; any mechanical failure of CPU007 immediately halts feed to both disc filters; flotation product continues to enter the thickener and builds the bed; prolonged outage leads to rake torque overload and bogging.
  - Equipment tags: [CTH002, CPU007, CSB010, CFI001, CFI002]
  - Sensor tags: [CPU007-DIT01, CPU007-FIT01, CSB010-LIT01, CTH002-LI01, CTH002-QIC01]

---

## Section 04 — Disk Filters

*Source: `sections/FLOATATION_Circuit_04_Disk_Filters_issues.md`*

- **Over-flocculation at filter bath — elevated product moisture** — CPU045 at excessive speed creates floc structure that traps moisture within the cake; vacuum drying step cannot reduce moisture to specification; higher cake moisture increases effective ash at point of sale; product quality signals distorted.
  - Equipment tags: [CPU045]
  - Sensor tags: [CFI001-LIT01, CFI002-LIT02]

- **Under-flocculation or CPU045 off — ultra-fines blinding filter cloth pores, high filtrate solids loss** — ultra-fines migrate through filter cloth into filtrate receiver, blind cloth pores over time, and recirculate to CTK002 via the seal sump and filtrate pumps; creates a clean-coal loss loop; effective yield y falls and R falls directly.
  - Equipment tags: [CPU045, CFI001, CFI002, CFR001, CFR002, CSU011, CPU026, CPU027, CTK002]
  - Sensor tags: [CFI001-LIT01, CFI002-LIT02, CSU011-LIC01]

- **Filter cloth (bag) tears — solids bypass filtration and recirculate via thickener deaeration tank** — torn bags on any of the 120 segments draw slurry directly into the filtrate receiver without filtration; clean coal recirculates rather than reporting to product; filtrate becomes turbid; circuit yield y falls and R falls.
  - Equipment tags: [CFI001, CFI002, CFR001, CFR002, CSU011, CPU026, CPU027, CTK002]
  - Sensor tags: [CFI001-LIT01, CFI002-LIT02, CSU011-LIC01]

- **Uneven feed distribution to bath compartments — uneven cake build-up across disc segments** — partial blockage or scaling of the four-way manifold starves one or more compartments; thinner inconsistent cakes on affected segments reduce filtration area utilisation, increase product moisture, and may result in incomplete snap-blow discharge and rewetting.
  - Equipment tags: [CSB010, CFI001, CFI002]
  - Sensor tags: [CFI001-LIT01, CFI002-LIT02]

- **Solids settling in filter bath during rotation stoppage with feed continuing** — disc rotation agitates bath solids; if rotation stops while feed continues, solids settle rapidly; settled solids bog the disc assembly; restart risks mechanical damage to disc segments; filter taken out of service for cleaning, reducing circuit throughput.
  - Equipment tags: [CFI001, CFI002, CSB010, CFI001-FCV01, CFI001-FCV02, CFI001-FCV03, CFI001-FCV04, CFI002-FCV01, CFI002-FCV02, CFI002-FCV03, CFI002-FCV04]
  - Sensor tags: [CFI001-LIT01, CFI002-LIT02, CFI001-SIC01, CFI002-SIC01]

- **Low vacuum — cake moisture too high, product specification failure** — CVP001/CVP002 below -70 kPa gauge reduces driving force across the cake; less liquid extracted in both the submerged form zone and above-bath drying zone; cake moisture exceeds specification; air-through-cake drying in final arc is also impaired; digital low-vacuum alarm is masked for one minute at startup and shutdown.
  - Equipment tags: [CVP001, CVP002, CFR001, CFR002, CFI001, CFI002]
  - Sensor tags: [CFI001-LIT01, CFI002-LIT02]

- **Cooling water loss to vacuum pumps — vacuum pump trip, full filter circuit shutdown** — CPU023 failure or head tank emptying causes flow switch trip of CVP001/CVP002; vacuum is lost; both disc filters must be shut down; this is a full throughput loss event for the filter circuit.
  - Equipment tags: [CVP001, CVP002, CPU023, CTK005, CSU008]
  - Sensor tags: [CTK005-LIC01, CPU023-LSH01, CTK005-LCV01]

- **Seal sump level too high (>90%) — overflow on simultaneous filter shutdown** — operator setpoint above 90% or level control failure leaves insufficient headroom in CSU011 to absorb the surge when both filters dump simultaneously; overflow releases process water and any entrained fine coal to drain.
  - Equipment tags: [CSU011, CPU026, CPU027, CFI001, CFI002]
  - Sensor tags: [CSU011-LIC01]

- **Seal sump level below 1 m — filter startup interlock prevents restart** — interlock prevents filter startup below 1 m; makeup valve CSU011-FSV01 is the automatic mitigation; valve failure or rapid drawdown can block filter restart after a trip, prolonging throughput loss.
  - Equipment tags: [CSU011, CPU026, CPU027, CFI001, CFI002]
  - Sensor tags: [CSU011-LIC01]

- **Barometric leg loss — vacuum collapses instantly across all 120 disc segments** — seal leg compartment level falling to the bottom of the barometric leg pipe admits air into the filtrate receivers; vacuum collapses across both filters simultaneously; all cake in the drying zone at that instant fails to reach specification moisture; throughput interruption until vacuum recovered.
  - Equipment tags: [CFR001, CFR002, CSU011, CPU026, CPU027]
  - Sensor tags: [CSU011-LIC01]

- **Snap blow pressure insufficient — undischarged cake re-immerses and progressively loads the disc** — blower degradation, air circuit leak, or faulty snap blow feed valve produces a weak discharge pulse; undischarged cake re-immerses on the next rotation, rewets, and accumulates across successive cycles; disc loading increases progressively, reducing filtration area and forcing feed rate reduction or filter shutdown.
  - Equipment tags: [CFA001, CFA002, CFR003, CFR004, CFI001-FSV07, CFI002-FSV07, CFI001, CFI002]
  - Sensor tags: [CFI001-LIT01, CFI002-LIT02]

- **Snap blow valve failures — incomplete cake discharge, cascading disc loading** — CFI001-FSV07/CFI002-FSV07 fault weakens or eliminates snap-blow pulse for the affected disc; retained cake accumulates; bath level controller increases rotation speed; higher speed shortens drying time, degrading cake moisture; valve failing open bleeds snap-blow pressure continuously.
  - Equipment tags: [CFI001-FSV07, CFI002-FSV07, CFR003, CFR004, CFI001, CFI002]
  - Sensor tags: [CFI001-LIT01, CFI002-LIT02, CFI001-SIC01, CFI002-SIC01]

- **Disc Filter Level Transmitter failure — speed control errors leading to bath overflow or starvation** — LIT01/LIT02 failure high speeds up disc rotation, shortening submersion time and increasing moisture; failure low slows rotation, segments over-dwell, bath overflows as solids accumulate faster than processed; both modes undermine mass balance and circuit performance.
  - Equipment tags: [CFI001, CFI002]
  - Sensor tags: [CFI001-LIT01, CFI002-LIT02, CFI001-SIC01, CFI002-SIC01]

- **Disc Filter Filtrate Pumps both fail — seal sump overflow cascading to barometric leg flooding and vacuum collapse** — CPU026/CPU027 simultaneous failure stops filtrate removal; sump level rises; overflow at >90%; if level reaches barometric leg pipe terminus, air admitted, vacuum collapses; full filter circuit shutdown follows; a cascade failure sequence.
  - Equipment tags: [CPU026, CPU027, CSU011, CFR001, CFR002, CTK002]
  - Sensor tags: [CSU011-LIC01]

- **Cooling Water Pump (CPU023) failure — vacuum pump trip** — CPU023 failure empties head tank CTK005; flow switches trip CVP001/CVP002; vacuum lost across both disc filters; throughput drops to zero until cooling water system is restored.
  - Equipment tags: [CPU023, CSU008, CTK005, CVP001, CVP002]
  - Sensor tags: [CTK005-LIC01, CPU023-LSH01, CTK005-LCV01]

---

## Section 05 — Microcel Operating Parameters

*Source: `sections/FLOATATION_Circuit_05_Microcel_Operating_Parameters_issues.md`*

- **Feed oxidation / weathering — loss of natural hydrophobicity causing severe yield and recovery collapse** — ionic surface charge from oxygen uptake renders coal unable to attach to bubbles even with diesel assistance; yield and coking properties markedly deteriorate; froth greasy with no grit; product is fine and difficult to dewater; in extreme cases all flotation feed reports to tails thickener with R → 0; no direct oxidation sensor described.
  - Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006, CPU037, CPU038, CPU030, CPU031, CPU032, CPU033, CPU034, CPU035]
  - Sensor tags: [no pH or ORP transmitter on flotation feed identified; froth visual inspection only]

- **Acidic pH from aggressive coal oxidation — further surface degradation without detection** — severe oxidation generates acid at the particle surface, lowering slurry pH and accelerating hydrophobicity loss; lime addition required; no pH transmitter on flotation feed stream identified in document.
  - Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
  - Sensor tags: [no pH transmitter on Microcel feed identified]

- **Low MIBC dosage — insufficient bubble numbers, yield depression** — below 180–215 ml/min, bubble count is insufficient; coal cannot attach; froth appears burping with low mobility and large bubbles; yield y falls and R falls proportionally.
  - Equipment tags: [CPU030, CPU031, CPU032, CPU033, CPU034, CPU035]
  - Sensor tags: [draw-down calibration tube (manual only); MIBC dosing pump flow meters]

- **MIBC dosing pump failure — sudden total loss of frother per cell** — a failed pump delivers zero frother to its assigned cell; froth collapses; recovery for that cell drops to near zero; no cross-supply redundancy between cells; failure may not be obvious without individual pump flow monitoring.
  - Equipment tags: [CPU030, CPU031, CPU032, CPU033, CPU034, CPU035]
  - Sensor tags: [individual MIBC dosing pump flow transmitters; pump current monitors]

- **Excess MIBC (>20 ppm in clarified water) — pump cavitation, dewatering overload, high ash product** — air fraction rises excessively; recycle pump amps fluctuate from cavitation; manifold pressures swing; flotation product becomes watery, overloading disc filters; high ash slimes report to concentrate because froth carries excess water; ca rises and R falls.
  - Equipment tags: [CPU030, CPU031, CPU032, CPU033, CPU034, CPU035, CPU001, CPU002, CPU003, CPU004, CPU005, CPU006]
  - Sensor tags: [clarified water MIBC analyser (ppm); sparger/recycle pump amp meters CPU001–CPU006; product ash analyser]

- **MIBC strainer blockage — restricted flow masking as low dosage** — blocked strainer restricts actual frother delivery below setpoint; pump continues to run normally upstream; cell behaves identically to low MIBC: burping froth, large bubbles, depressed yield; fault masked without downstream flow measurement.
  - Equipment tags: [CPU030, CPU031, CPU032, CPU033, CPU034, CPU035]
  - Sensor tags: [differential pressure transmitter across MIBC strainer; downstream MIBC flow transmitters per pump]

- **Bubble size mismatch — oversized bubbles shed coal under shear; undersized bubbles have insufficient buoyancy** — MIBC type or dosage error moves bubble diameter outside optimal range; large bubbles detach loaded coal under turbulence; small bubbles cannot lift coarser particles; both conditions reduce carrying capacity, yield, and R.
  - Equipment tags: [CPU030, CPU031, CPU032, CPU033, CPU034, CPU035, CCO001, CCO002, CCO003, CCO004, CCO005, CCO006]
  - Sensor tags: [MIBC dosing flow transmitters; air flow controllers CCO001-FIC01 through CCO006-FIC01]

- **Excess diesel dosage — froth dry-out, turbulence, and yield loss** — above 10–12 ml/TDS, excess diesel dries froth, reduces mobility, flattens froth surface, and creates oily heavy-sludge appearance; yield falls despite continued collector addition; response time 5–10 minutes after reduction; risk of operator over-correction (adding more diesel to counteract low yield).
  - Equipment tags: [CPU037, CPU038]
  - Sensor tags: [diesel dosing flow transmitters on CPU037/CPU038; Microcel froth visual inspection]

- **Under-dosing diesel — insufficient hydrophobicity, low yield** — below required collector rate, coal not adequately coated; natural oxidation effects amplified; coal fails to attach robustly to bubbles; yield and R fall; directionally the same as pump failure but can be less obvious.
  - Equipment tags: [CPU037, CPU038]
  - Sensor tags: [diesel flow transmitters on CPU037/CPU038; product yield monitor; tailings ash analyser]

- **Diesel dosing pump failure — total loss of collector, circuit-wide yield collapse** — CPU037/CPU038 supply a common diesel supply; supply-side fault (tank empty, isolation valve closed) disables both pumps simultaneously regardless of pump health; yield collapses rapidly, particularly for oxidized or less-hydrophobic feeds.
  - Equipment tags: [CPU037, CPU038]
  - Sensor tags: [diesel flow transmitters (no-flow alarm); pump current monitors; diesel tank level transmitter]

- **Single diesel supply to two dosing pumps — simultaneous loss risk and cross-contamination** — common diesel supply means a supply-side failure (empty tank, blocked line, contamination) eliminates the redundancy that two pumps would otherwise provide; contamination (e.g. water ingress) reaches all dosing streams simultaneously.
  - Equipment tags: [CPU037, CPU038]
  - Sensor tags: [diesel supply header pressure transmitter; diesel tank level transmitter; individual pump discharge flow transmitters]

- **Reduced diesel conditioning time — inadequate emulsification, lower effective collector dosage** — diesel dosed at classifying sieve bend underflow to maximise conditioning time; any process bypass shortening this path reduces emulsification; poorly dispersed diesel delivers less hydrophobic coating per unit volume than the dosed rate implies.
  - Equipment tags: [CPU037, CPU038]
  - Sensor tags: [diesel injection point flow transmitter; feed route position switches or flow split indicators]

- **Excessive wash water — coal particle detachment from bubbles, yield loss** — above 250 m³/h downward wash force detaches coal from bubbles; coal reports to tails; ta falls (cleaner tailings) but y falls disproportionately; net decrease in R.
  - Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006, CPU009, CPU010]
  - Sensor tags: [CFC001-FIT01, CFC002-FIT01, CFC003-FIT01, CFC004-FIT01, CFC005-FIT01, CFC006-FIT01; high-flow alarm on each FIT]

- **Insufficient wash water — high ash slimes reporting to concentrate** — below 150 m³/h, hydrophilic clay particles entrained in froth water are not adequately displaced; ca rises; the selectivity term (fa − ca) in the recovery formula narrows; R falls for a given yield; product quality fails specification.
  - Equipment tags: [CPU009, CPU010, CFI005, CFI006, CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
  - Sensor tags: [CFC001-FIT01, CFC002-FIT01, CFC003-FIT01, CFC004-FIT01, CFC005-FIT01, CFC006-FIT01; system-level 80% flow alarm]

- **Turbulent or maldistributed wash water flow — localised coal detachment** — even within the correct total flow range, uneven distribution creates localised high-velocity zones that detach coal from bubbles; net yield loss without a flow-rate alarm trigger; root cause difficult to identify from flow readings alone.
  - Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
  - Sensor tags: [wash water flow transmitter per cell; individual nozzle differential pressure indicators if fitted]

- **Low air rate (<1500 m³/h per Microcel) — yield depression** — fewer bubbles and reduced bubble surface area available for coal attachment; froth appears burping; yield and R fall; causes include compressor underperformance, partially closed manual sparger valves, or FCV failure.
  - Equipment tags: [CCO001, CCO002, CCO003, CCO004, CCO005, CCO006, CAR003, CAR004]
  - Sensor tags: [CCO001-FIC01, CCO002-FIC01, CCO003-FIC01, CCO004-FIC01, CCO005-FIC01, CCO006-FIC01; air receiver pressure transmitters on CAR003 and CAR004]

- **Excess air rate (>1900 m³/h) — froth turbulence, coal detachment, yield loss** — excessive turbulence in froth zone disrupts loaded bubbles before overflow lip; coal detaches and reports to tails; yield and R fall despite high bubble supply; visually resembles "boiling" froth; can be misdiagnosed as other conditions.
  - Equipment tags: [CCO001, CCO002, CCO003, CCO004, CCO005, CCO006, CAR003, CAR004]
  - Sensor tags: [CCO001-FIC01, CCO002-FIC01, CCO003-FIC01, CCO004-FIC01, CCO005-FIC01, CCO006-FIC01]

- **Stopped sparger / recycle pump — turbulence misdiagnosed as excess air or high diesel** — stopped recycle pump (CPU001–CPU006) produces coarse slug air in the Microcel that visually resembles excess air or excess diesel; operators may incorrectly reduce air rate or diesel, worsening the actual problem; correct response is to identify and restart the stopped pump.
  - Equipment tags: [CPU001, CPU002, CPU003, CPU004, CPU005, CPU006]
  - Sensor tags: [recycle pump current/amp monitors CPU001–CPU006; sparger manifold pressure transmitters; CCO001-FIC01 through CCO006-FIC01]

- **Manual air isolation valves at spargers partially closed — undetected reduction in effective air flow per cell** — partially closed manual valves after maintenance reduce air to individual spargers without appearing in FIC readings; system-level flow measurement cannot detect individual sparger restriction; affected Microcels receive sub-optimal air with no alarm.
  - Equipment tags: [CCO001, CCO002, CCO003, CCO004, CCO005, CCO006, CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
  - Sensor tags: [CCO001-FIC01 through CCO006-FIC01 (system-level only); individual sparger pressure transmitters would be required to detect this fault]

- **Cell level too low / froth depth >1.2 m — froth collapses before overflow lip** — froth cannot sustain itself over 1.2 m; floated coal collapses back into pulp and reports to tails; alarms are display-only with no automatic corrective action; froth depth can only be checked by manual rope-and-bottle method.
  - Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
  - Sensor tags: [CFC001-LIC01, CFC002-LIC01, CFC003-LIC01, CFC004-LIC01, CFC005-LIC01, CFC006-LIC01]

- **Cell level too high / froth depth too shallow — high ash gangue reports to concentrate** — shallow froth zone shortens wash water displacement time; high-ash slimes overflow to product; ca rises and product quality falls; yield may appear stable or elevated, masking the quality loss.
  - Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
  - Sensor tags: [CFC001-LIC01, CFC002-LIC01, CFC003-LIC01, CFC004-LIC01, CFC005-LIC01, CFC006-LIC01]

- **Feed solids loading below critical minimum — froth instability and bubble collapse** — insufficient particle loading makes bubbles unstable; froth burps and collapses; remedy is to reduce operating cells (concentrating feed), reducing circuit capacity; left unaddressed, all cells in the bank suffer simultaneous instability.
  - Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006, CSB003]
  - Sensor tags: [CFC001-FIT01 through CFC006-FIT01 (wash water only; no direct per-cell solids feed meter identified); CPU007-DIT01]

- **Feed solids loading above cell capacity — bubble overloading, yield loss and high ash** — overloaded bubbles less stable and susceptible to wash-water detachment; coal that cannot attach reports to tails; yield falls; simultaneously ash rises as unstable bubbles carry gangue; condition worsened if Microcels are brought back online one at a time, creating transient instability.
  - Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006, CSB003]
  - Sensor tags: [CFC001-FIT01 through CFC006-FIT01; CPU109/CPU209 pump flow indicators]

---

## Section 06 — Operations and Sampling

*Source: `sections/FLOATATION_Circuit_06_Operations_and_Sampling_issues.md`*

- **Isolation valves left in wrong state at startup — starving or flooding a circuit section** — isolation valve left closed when required open (or vice versa) can starve a Microcel of feed, block frother or air supply, or allow uncontrolled flooding of a sump; a closed wash-water or air valve mimics low MIBC or air starvation without a clear instrument alarm; no automated pre-start valve position verification described.
  - Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006, CPU001, CPU002, CPU003, CPU004, CPU005, CPU006, CPU030, CPU031, CPU032, CPU033, CPU034, CPU035, CFI001, CFI002, CSB010, CSU011]
  - Sensor tags: [CSB010-LIT01, CSU011-LIC01]

- **Reagent pumps left in wrong mode or at wrong setpoint from previous maintenance — under- or over-dosing from first feed** — wrong mode (local vs. remote) or stale manual setpoint from a maintenance intervention causes under-dosing (insufficient bubble attachment) or over-dosing (froth too stable to overflow cleanly, entraining high-ash material); shifts ca or yield term adversely from the start of the operating period.
  - Equipment tags: [CPU030, CPU031, CPU032, CPU033, CPU034, CPU035]
  - Sensor tags: []

- **Pre-start checks missed — equipment damage on start causing unplanned shutdown** — skipping checks risks mechanical damage (hose drawn into impeller, torn filter bat, failing drive belt) that causes immediate trip; unplanned shutdown while circuit is full of conditioned slurry results in coal settled in sumps, filter baths, and Microcel boots at risk of loss to reject on restart.
  - Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006, CPU001, CPU002, CPU003, CPU004, CPU005, CPU006, CPU037, CPU038, CFI001, CFI002]
  - Sensor tags: [CSB010-LIT01, CSU011-LIC01]

- **Compressors not at operating pressure before feed introduction — air starvation to Microcels at startup** — Microcels receive insufficient air before solids loading begins; without adequate air, bubble generation is impaired, froth volume collapses, and coal reports to tails from the start of the shift; both terms in the full recovery formula are adversely affected.
  - Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
  - Sensor tags: []

- **Frother flow rate not regularly checked with draw-down calibration tube — drift from optimum, undetected yield loss** — no inline continuous MIBC flow meter identified; the draw-down tube is the only quantitative check; without regular checks, slow pump wear or line restriction reduces MIBC delivery; reduced froth stability lowers yield; ta rises and y falls, both reducing R.
  - Equipment tags: [CPU030, CPU031, CPU032, CPU033, CPU034, CPU035]
  - Sensor tags: []

- **Frother strainer blockage not detected early — equivalent effect to low MIBC supply** — blocked strainer restricts flow in a manner identical to pump under-dosing but is harder to detect because the pump appears to be running normally; same consequence as low MIBC: froth collapses, coal recovery falls, tailings ash drops below 50% target; blockage can persist for an extended period without detection if draw-down checks are infrequent.
  - Equipment tags: [CPU030, CPU031, CPU032, CPU033, CPU034, CPU035]
  - Sensor tags: []

- **Sparger pump gland sealing water loss — pump failure, sparging stops, air distribution collapses** — loss of gland sealing water causes rapid seal failure and pump seizure; stopped recycle pump eliminates fine bubble generation in the Microcel; coal reports to tails; separation efficiency lost entirely for the affected cell; failure may affect multiple columns if pumps share a sealing water circuit.
  - Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006, CPU001, CPU002, CPU003, CPU004, CPU005, CPU006]
  - Sensor tags: []

- **Sump level instrument misread versus physical level — wrong operator response to instrument fault** — discrepancy between physical and DCS level means correct level is unknown; high actual level with DCS reading normal results in no intervention and overflow risk; DCS high with actual level normal causes unnecessary feed diversion, cutting throughput; seal sump (CSU011) is particularly critical — incorrect reading during filter dump can send product to reject.
  - Equipment tags: [CSU011, CFI001, CFI002, CSB010]
  - Sensor tags: [CSU011-LIC01, CSB010-LIT01]

- **Premature shutdown while coal remains in circuit — coal lost to reject or unrecovered** — stopping pumps or Microcels before the circuit clears leaves conditioned slurry in boots, recycle pump sumps, and pipework; on next startup this material may flush to reject; in extended shutdowns solids settle and require manual clearing; direct unrecoverable yield loss.
  - Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006, CPU001, CPU002, CPU003, CPU004, CPU005, CPU006, CPU037, CPU038, CFI001, CFI002, CSB010, CSU011, CTH002]
  - Sensor tags: [CSB010-LIT01, CSU011-LIC01]

- **Filter feed stopped before Microcels are cleared — solids settle in filter bath, disc damage** — if disc filters are stopped while slurry still arrives from Microcels, solids accumulate in the bath without agitation; settled solids can jam the disc mechanism, damage filter bats, or block bath drains; damaged filter bats increase product moisture and ash on subsequent shifts.
  - Equipment tags: [CFI001, CFI002, CSB010, CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
  - Sensor tags: [CSB010-LIT01]

- **Uncontrolled simultaneous filter dump at high seal sump level — seal sump overflow** — if CSU011 is near its high-level limit when both filters dump, the surge volume causes overflow; seal sump overflow discharges product or process water to drain; direct loss of fine coal and potential environmental release.
  - Equipment tags: [CFI001, CFI002, CSU011]
  - Sensor tags: [CSU011-LIC01]

- **Automatic sampler failure on any stream — no combustible recovery calculation possible, circuit operated blind** — failure of feed, product, or tailings sampler prevents calculation of R; operators rely on visual froth observation alone; systematic efficiency losses undetected for an entire shift or longer; all reagent and air rate decisions made without quantitative performance feedback.
  - Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
  - Sensor tags: [CSB010-LIT01]

- **Tailings ash below 50% not flagged by sampling — poor separation efficiency undetected** — tailings ash below 50% indicates coal is reporting to tails at above-normal rates (insufficient MIBC, wrong air rate, excess feed); ta falls, reducing the (fa − ta) numerator in the full recovery formula directly; if sampling frequency is too low or the 50% threshold is not monitored, the shortfall accumulates undetected across the shift.
  - Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006, CPU030, CPU031, CPU032, CPU033, CPU034, CPU035]
  - Sensor tags: []

- **Incorrect yield calculation used as proxy for combustible recovery — quality losses masked** — yield is numerically lower than recovery and does not capture changes in ta; a deterioration in separation quality visible only in R (e.g. ta falling from 75% to 55% at constant yield) is invisible to an operator tracking yield alone; decisions to adjust reagents or air rates based on yield can mask or delay correction of real efficiency losses.
  - Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
  - Sensor tags: []

- **Only yield-based recovery formula available due to missing tailings sample — tails breakthrough masked** — when tailings ash is unavailable, R = y × (100 − ca) / (100 − fa) has no ta term; if actual ta has fallen (coal breaking through to tails), the yield-based formula returns a similar R value while the full formula would show a significant drop; tails breakthrough is masked entirely until a tailings sample is recovered.
  - Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
  - Sensor tags: []
