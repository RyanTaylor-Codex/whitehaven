# Section 06 — Operations and Sampling: Issues

---

## Startup Issues

**Isolation valves left in wrong state at startup — starving or flooding a circuit section**
An isolation valve left closed when it should be open (or vice versa) at the start of the pre-start check sequence can starve a Microcel of feed slurry, block frother or air supply lines, or allow uncontrolled flooding of a sump. The section explicitly lists "isolation valves are open or closed as required for effective operation" and "sump drain valves are closed or open as required" as pre-start checks, implying these are real failure points. A starved Microcel produces no froth; a flooded sump spills coal to reject. Both reduce yield and recovery. A closed wash-water or air valve mimics low MIBC or air starvation without an obvious instrument alarm.
- Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006, CPU001, CPU002, CPU003, CPU004, CPU005, CPU006, CPU030, CPU031, CPU032, CPU033, CPU034, CPU035, CFI001, CFI002, CSB010, CSU011]
- Sensor tags: [CSB010-LIT01, CSU011-LIC01]

---

**Reagent pumps left in wrong mode or at wrong setpoint from startup — under- or over-dosing from first feed introduction**
The section states "collector and frother pumps and settings correct" as a monitoring check during startup, meaning wrong mode (local vs. remote) or a stale manual setpoint from a previous maintenance intervention are credible failure modes. Under-dosing collector or MIBC from the moment feed is introduced depresses bubble-particle attachment and froth stability; over-dosing wastes reagent and can produce a froth too stable to overflow cleanly, entraining high-ash material. Either shifts the ca or yield term adversely, reducing R.
- Equipment tags: [CPU030, CPU031, CPU032, CPU033, CPU034, CPU035]
- Sensor tags: []

---

**Pre-start checks missed — equipment damage on start causing unplanned shutdown**
The section identifies checking for damaged equipment, maintenance items left on equipment, hoses encroaching on rotating parts, and correct local-switch positions before initiating the remote sequence start. Skipping these checks risks mechanical damage (e.g., a hose drawn into a pump impeller, a filter bat already torn, a drive belt about to fail) that causes an immediate unplanned trip. An unplanned shutdown while the circuit is full of conditioned coal slurry results in coal settled in sumps, filter baths, and Microcel boots — all at risk of being lost to reject on restart or requiring extended flushing before feed can resume, reducing shift recovery.
- Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006, CPU001, CPU002, CPU003, CPU004, CPU005, CPU006, CPU037, CPU038, CFI001, CFI002]
- Sensor tags: [CSB010-LIT01, CSU011-LIC01]

---

**Compressors not operating efficiently at startup — air starvation to Microcels**
The section lists "compressors operating efficiently" as a startup monitoring check. A compressor not at operating pressure or flow before feed is introduced means the Microcels receive insufficient air. Without adequate air, bubble generation in the sparger is impaired, froth volume collapses, and coal reports to the underflow rather than the concentrate overflow. This directly reduces yield and, because the tailings ash falls (more coal in tails), both terms in R = 100 * (100 - ca) * (fa - ta) / ((100 - fa) * (ca - ta)) are adversely affected — fa - ta decreases and ca - ta increases, driving R down.
- Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
- Sensor tags: []

---

## Monitoring and Control Issues

**Frother flow rate not regularly checked with draw-down calibration tube — drift from optimum, undetected yield loss**
The section mandates that operators "regularly check frother flow rate using the draw down calibration tube and adjust frother and air rate as required." The draw-down tube is a manual volumetric check; there is no inline flow meter for MIBC cited in the section. Without this check, a slow drift in MIBC delivery (pump wear, line restriction) goes undetected. Reduced MIBC lowers froth stability and froth depth; coal that would have been carried to the overflow remains in the pulp and reports to tailings. This increases ta, reduces fa - ta, and reduces yield y — both pathways in the recovery formula show a drop in R.
- Equipment tags: [CPU030, CPU031, CPU032, CPU033, CPU034, CPU035]
- Sensor tags: []

---

**Frother strainer blockage not detected early — equivalent effect to low MIBC supply**
The section instructs operators: "if frother flow appears to be restricted check the main line feed line and any associated strainer." A blocked strainer upstream of the MIBC pump restricts reagent flow in a manner identical to pump under-dosing but is harder to detect because the pump itself may appear to be running normally. The operational consequence is the same as insufficient MIBC: froth collapses, coal recovery to overflow is impaired, tailings ash drops below the target of 50%, and combustible recovery falls. If the draw-down check is not frequent enough, the blockage can persist for an extended period before detection.
- Equipment tags: [CPU030, CPU031, CPU032, CPU033, CPU034, CPU035]
- Sensor tags: []

---

**Sparger pump gland sealing water loss — pump failure, sparging stops, air distribution collapses**
The section states: "ensure the sparger pumps have gland sealing water applied at all times." Loss of gland sealing water causes the mechanical seal or gland packing to run dry, leading to rapid seal failure, slurry ingress into the bearing housing, and ultimately pump seizure or trip. The sparger pump circulates slurry through the Microcel sparger to generate fine bubbles from compressed air. If the pump fails, air is no longer dispersed as microbubbles — coarse air simply passes through without effective bubble-particle contact. The affected Microcel(s) lose separation efficiency entirely; coal reports to tailings, reducing yield and R. With multiple Microcels sharing a pump arrangement, a single pump failure can affect several columns simultaneously.
- Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006, CPU001, CPU002, CPU003, CPU004, CPU005, CPU006]
- Sensor tags: []

---

**Sump level misread versus DCS display — wrong operator response to a level instrument fault**
The section instructs operators to verify that "sump levels correspond with level readouts in the control room." A discrepancy means either the physical level or the instrument reading is wrong. If the DCS shows a safe level but the actual sump is high, the control room operator will not intervene — the sump overflows, spilling coal-laden slurry to drain or reject. If the DCS shows high but the sump is actually low, the control room operator may reduce feed or divert flow unnecessarily, cutting throughput and recovery. The seal sump (CSU011) is particularly critical: overflow from CSU011 at the time of a filter dump can flood the filter area and send concentrated product to reject.
- Equipment tags: [CSU011, CFI001, CFI002, CSB010]
- Sensor tags: [CSU011-LIC01, CSB010-LIT01]

---

## Shutdown Issues

**Premature shutdown while coal remains in the circuit — coal lost to reject or unrecovered**
The section states that shutdown "should be seen as a controlled exercise" and that operators must "allow all circuits to run allowing screens, sumps and Microcels to clear of coal and reject" and "ensure sufficient time is taken during shutdown of the plant to reclaim all coal possible from the flotation circuit." Premature shutdown — stopping pumps or Microcels before the circuit has cleared — leaves conditioned coal slurry in Microcel boots, recycle pump sumps, and interconnecting pipework. On the next startup this material may be flushed to reject, or if the shutdown is extended, the solids settle and must be manually cleared. Either outcome represents a direct, unrecoverable yield loss.
- Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006, CPU001, CPU002, CPU003, CPU004, CPU005, CPU006, CPU037, CPU038, CFI001, CFI002, CSB010, CSU011, CTH002]
- Sensor tags: [CSB010-LIT01, CSU011-LIC01]

---

**Filter feed stopped before Microcels are cleared — solids settle in filter bath, disc damage**
The section identifies a specific operator responsibility during shutdown: observe when filter feed becomes insufficient to produce cake that sticks to filter bats, then advise the control room to redirect remaining feed to the belt filter before stopping vacuum pumps and draining the disc filters. If the sequence is reversed — disc filters stopped while slurry still arrives from the Microcels — solids accumulate in the filter bath without agitation. Settled solids can jam the rotating disc mechanism, damage filter bats, or block the bath drain. Damaged filter bats reduce filtration area and increase filter cake moisture and ash on the next shift.
- Equipment tags: [CFI001, CFI002, CSB010, CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
- Sensor tags: [CSB010-LIT01]

---

**Uncontrolled simultaneous filter dump at high seal sump level — seal sump overflow**
The section identifies the seal sump (CSU011) level as a control point during shutdown. When disc filters dump their filtrate simultaneously (a timed sequence event), a large instantaneous volume of water reports to the seal sump. If CSU011 is already near its high-level limit — for example, because a level instrument fault has gone undetected (see sump level misread issue above) or because shutdown sequencing has not allowed the sump to draw down — the dump volume causes overflow. Seal sump overflow discharges product or process water to drain, representing a direct loss of recovered fine coal and potential environmental release.
- Equipment tags: [CFI001, CFI002, CSU011]
- Sensor tags: [CSU011-LIC01]

---

## Sampling Issues

**Automatic sampler failure on feed, product, or tailings stream — no combustible recovery calculation possible, circuit operated blind**
The section states that automatic samplers are used to collect representative samples of flotation feed, product, and tailings, with the objective of estimating yield and combustible recovery. It further states "it is in the best interest of the process to ensure all sampling equipment is maintained to provide reliable operation so consistent and accurate feedback can be provided." If any one of the three samplers fails, the full three-stream recovery formula R = 100 * (100 - ca) * (fa - ta) / ((100 - fa) * (ca - ta)) cannot be computed. Without R, operators and control room personnel have no quantitative basis for adjusting reagent rates, air rates, or wash water — the circuit is operated on visual froth observation alone, and systematic efficiency losses may go undetected for an entire shift or longer.
- Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
- Sensor tags: [CSB010-LIT01]

---

**Tailings ash below 50% not flagged by sampling — poor separation efficiency undetected**
The section states: "for the Microcel circuit, an appropriate flotation tailings ash% is 50 or higher." A tailings ash below 50% means coal is reporting to the tailings stream at a rate that exceeds normal circuit losses — either MIBC is insufficient, air rate is wrong, feed loading is excessive, or collector dosage is inadequate. In the recovery formula, a lower ta value directly reduces the (fa - ta) numerator term, reducing R even if the concentrate ash ca remains unchanged. If the sampling programme does not flag this condition promptly — because sampling frequency is too low, or because the result is not compared against the 50% threshold — the circuit continues to operate sub-optimally and the shortfall in recovery accumulates undetected over the shift.
- Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006, CPU030, CPU031, CPU032, CPU033, CPU034, CPU035]
- Sensor tags: []

---

**Incorrect yield calculation — operating decisions based on wrong performance metric**
The section provides a worked example: 70 tph product from 100 tph feed gives a yield of 70%, with a combustible recovery of 84.7% at the stated ash values. Yield is a mass-balance figure; combustible recovery accounts for the ash content of each stream. Conflating yield with recovery is explicitly corrected by the section ("combustible recovery will always be numerically larger than the yield"). If an operator or shift supervisor treats the yield percentage as the recovery percentage, they will systematically underestimate true recovery when ash values are favourable, or — more critically — fail to detect a deterioration in separation quality that shows up in recovery but not in yield (e.g., a rise in tailings ash from 75% to 55% at constant yield still indicates a problem, visible only in R). Decisions to adjust reagents or air rates based on yield alone can mask or delay correction of real efficiency losses.
- Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
- Sensor tags: []

---

**Only yield-based recovery formula available due to missing tailings sample — incomplete recovery picture, high-ash tails breakthrough may go undetected**
When the tailings sampler fails or a tailings ash result is unavailable, operators are limited to the yield-based approximation: R = y * (100 - ca) / (100 - fa). This formula requires only concentrate ash and feed ash, and assumes an implicit tailings ash derived from the mass balance. If actual tailings ash has dropped (coal breaking through to tails), the yield-based formula will understate the true recovery loss because it does not capture the change in ta directly. Specifically, (fa - ta) in the full formula shrinks when ta falls, but the yield-based formula has no ta term — it will return a similar R value as long as y and ca are unchanged, masking the tails breakthrough entirely. The circuit can therefore appear to be performing acceptably while a significant fraction of coal is being lost.
- Equipment tags: [CFC001, CFC002, CFC003, CFC004, CFC005, CFC006]
- Sensor tags: []
