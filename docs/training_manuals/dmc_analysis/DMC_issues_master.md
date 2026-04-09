# DMC Circuit — Process and Equipment Issues (Master)

Recovery definition (ash-based organic efficiency):
- Full: R = 100 × (100 − ca) × (fa − ta) / ((100 − fa) × (ca − ta))
- Yield-based: R = y × (100 − ca) / (100 − fa)
Where: ca = concentrate ash %, fa = feed ash %, ta = tailings ash %, y = yield (0–100)

---

## Section 1: Feed Preparation

- **Raw Coal Distributor failure to position correctly** — Pneumatic actuator failure on CSB001 means coal is not directed to the intended hopper compartment. One compartment overfills while the other starves, producing erratic feed rate to the desliming screens, variable slurry density and size distribution into the DMC, and degraded separation efficiency and recovery.
  - Equipment tags: [CSB001, RCV304, CBN001]
  - Sensor tags: [CSB001-ZS01, CSB001-ZS02, CBN001-LT01, CBN001-LT02]

- **Distributor limit switch misalignment or failure** — If CSB001-ZS01 or CSB001-ZS02 fail or activate spuriously, the control system receives incorrect position confirmation and may command oscillation before travel is complete, directing coal to neither compartment during the transition. The level control loop acts on false feedback and cannot balance compartment fill rates.
  - Equipment tags: [CSB001]
  - Sensor tags: [CSB001-ZS01, CSB001-ZS02]

- **Hopper level transmitter drift or failure** — Incorrect level readings from CBN001-LT01 or CBN001-LT02 cause the control system to misjudge hopper fill state. Compartments may overfill (triggering high-high shutdown and halting CPP feed) or run too low (starving belt feeders at low-low and interrupting plant feed), reducing circuit utilisation and throughput.
  - Equipment tags: [CBN001, CSB001, CFE101, CFE201]
  - Sensor tags: [CBN001-LT01, CBN001-LT02]

- **Blocked chute in hopper causing premature feed shutdown** — Activation of CBN001-BC01 or CBN001-BC02 initiates a full feed shutdown requiring operator restart. During the shutdown, belt feeders continue drawing down the hopper and may run compartments to low-low, stopping the feeders and starving the desliming screens.
  - Equipment tags: [CBN001, RCV304, CFE101, CFE201]
  - Sensor tags: [CBN001-BC01, CBN001-BC02, CBN001-LT01, CBN001-LT02]

- **Feed rate mismatch between Circular Reclaimer and belt feeders** — A persistent imbalance between feed into CBN001 and the rate drawn by CFE101/CFE201 causes progressive hopper level drift. If undetected or control response is slow, the system trends toward high-high shutdown or low-low belt feeder stoppage, degrading mass feedrate accuracy delivered to the desliming screens.
  - Equipment tags: [CBN001, RCV304, CFE101, CFE201]
  - Sensor tags: [CBN001-LT01, CBN001-LT02, CFE101-WT01, CFE201-WT01]

- **Belt feeder weigher inaccuracy** — A drifted or noisy signal from CFE101-WT01 or CFE201-WT01 causes belt speed to target the wrong tonnage. If understated, the belt overloads the desliming screens and increases undersize bypass to the DMC feed, degrading medium stability. If overstated, the belt runs slow, starving the circuit. Either condition shifts the actual yield/recovery operating point from design.
  - Equipment tags: [CFE101, CFE201]
  - Sensor tags: [CFE101-WT01, CFE201-WT01]

- **Single module operation without isolation bar insertion** — During single module operation, if isolation bars are not inserted at the base of the idle compartment and no coal head is present, the idle belt feeder is exposed to direct coal impact. Mechanical damage causes extended downtime. Also risks uncontrolled, unmeasured feed reaching the inactive module's desliming screen.
  - Equipment tags: [CSB001, CBN001, CFE101, CFE201]
  - Sensor tags: [CSB001-ZS01, CSB001-ZS02, CBN001-LT01, CBN001-LT02]

- **Desliming screen collection box blockage** — A blockage in CBX101 or CBX201 triggers a belt feeder and sluice water shutdown. When the blockage clears and the belt feeder restarts, a slug of accumulated material enters the desliming screen as a surge, overloading the static sieves, passing excess fines to the DMC feed, and disrupting medium density control.
  - Equipment tags: [CBX101, CBX201, CFE101, CFE201]
  - Sensor tags: [CFE101-BC01, CFE201-BC01]

- **Desliming screen feed box flow control valve failing to open — belt feeder locked out** — A sticking or failed CSU104-FSV01/CSU204-FSV01 prevents the belt feeder from starting (requires 15 s confirmed open). If the valve closes for more than 5 s during operation the belt feeder trips. Repeated nuisance trips produce intermittent feed interruptions and poor DMC density control.
  - Equipment tags: [CFE101, CFE201, CBX101, CBX201]
  - Sensor tags: [CSU104-FSV01, CSU204-FSV01]

- **Desliming screen feed box static sieve blinding or wear** — If internal static sieves in CBX102/CBX202 blind with clay or near-size particles, pre-desliming efficiency drops and more fines reach the DMC. Excess minus 1.2mm in the medium circuit raises viscosity, increases Ep, and reduces organic efficiency. Worn or gapped sieves can pass oversize to the fines stream, causing product loss.
  - Equipment tags: [CBX102, CBX202, CSC101, CSC201]
  - Sensor tags: [CSU104-FSV01, CSU204-FSV01]

- **Area Sump Pump CSU041 interruption affecting collection box slurry balance** — Reduced or lost CSU041 flow lowers total liquid addition to the collection box, increasing pulp density of the coal/water mix entering CBX102/CBX202 and the desliming screen. Reduced dilution lowers partial fines removal efficiency and delivers a higher-ash fines fraction to the desliming screen, increasing fines bypass to the DMC feed.
  - Equipment tags: [CSU041, CBX101, CBX201, CBX102, CBX202]
  - Sensor tags: [CSU104-FSV01, CSU204-FSV01]

---

## Section 2: Desliming Screen

- **Fines carry-over to DMC feed due to screen blinding or overloading** — Blinded apertures, torn/worn screen panels, excessive feed rate, or insufficient spray water cause minus 2mm fines to carry over the deck into the Wing Tank. In the DMC, fines degrade magnetite medium stability, increase medium viscosity, cause surging, and reduce organic efficiency through erratic density control and increased misplacement of product coal and reject.
  - Equipment tags: [CSC101, CSC201, CBX102, CBX202, CBX103, CBX203, CSU101, CSU201]
  - Sensor tags: [CSC101-YS01, CSC201-YS01]

- **Coarse material bypass to fines circuit via failed screen panel** — If oversize (+2mm) material passes through a failed screen panel and reports to the underpan, it is routed to the classifying cyclone feed sump and ultimately to flotation. The fines circuit cannot effectively treat coarse coal, resulting in direct product loss.
  - Equipment tags: [CSC101, CSC201, CSV104, CSV204, CSU104, CSU204]
  - Sensor tags: [CSU104-BC01, CSU204-BC01]

- **Water carry-over to Wing Tank causing DMC density instability** — Excess water passing over the desliming screen decks dilutes the correct medium in the Wing Tank, reducing density below setpoint. The DMC then operates at an incorrect cut point, resulting in yield loss or high product ash. This is the primary identified cause of erratic DMC density control.
  - Equipment tags: [CSC101, CSC201, CBX103, CBX203, CSU101, CSU201]
  - Sensor tags: [CSC101-YS01, CSC201-YS01]

- **Static sieve blinding in the feed box** — If the 1.2mm static sieve in CBX102/CBX202 blinds, the full fines load is presented to the vibrating screen without pre-desliming. This increases fines carry-over risk to the DMC and overloads the classifying cyclone circuit with excess slimes.
  - Equipment tags: [CBX102, CBX202, CSC101, CSC201]
  - Sensor tags: [CSC101-YS01, CSC201-YS01]

- **Spray bar or flood box failure reducing deck washing efficiency** — Loss of spray pressure from blocked duck-foot nozzles or low CTK009 head tank level, or loss of flood box flow, reduces washing of fines through deck apertures. Partially washed fines are retained with the oversize fraction or apertures blind, causing increased fines carry-over to the DMC or reduced throughput capacity.
  - Equipment tags: [CSC101, CSC201, CTK009]
  - Sensor tags: [CSC101-CSY001, CSC201-CSY001, CSC101-CSY003, CSC201-CSY003]

- **Magnetic separator tailings quality variation contaminating flood box** — The Desliming Screen Flood Box (CSC101-CSY003/CSC201-CSY003) is fed with magnetic separator tailings. If tailings carry elevated magnetite or fine coal solids due to magnet failure or separator overloading, the flood water introduces contamination directly onto the desliming screen deck, increasing fines and magnetite loading to the classifying cyclone circuit.
  - Equipment tags: [CSC101, CSC201, CSU104, CSU204]
  - Sensor tags: [CSC101-CSY003, CSC201-CSY003]

- **Desliming screen vibration amplitude outside normal range** — Low vibration amplitude (broken springs, worn exciters, loose exciter bolts) reduces screening efficiency and increases fines carry-over to the DMC. High amplitude indicates a structural fault risk. High-high or low-low shuts down the module, halting all DMC feed preparation.
  - Equipment tags: [CSC101, CSC201]
  - Sensor tags: [CSC101-YS01, CSC201-YS01]

- **Blocked discharge chute halting screen operation** — A blocked discharge chute detected by CSC101-BC01/CSC201-BC01 causes material to back up onto the screen, flooding the deck and tripping the screen. This stops all DMC feed preparation and forces a circuit shutdown.
  - Equipment tags: [CSC101, CSC201, CBX103, CBX203]
  - Sensor tags: [CSC101-BC01, CSC201-BC01]

- **Blocked chute on classifying cyclone feed sump protection screen** — If CSV104/CSV204 blocks, the undersize flow path is restricted, starving the fines circuit and potentially causing the underpan to back up, blocking the desliming screen underflow and forcing screen shutdown.
  - Equipment tags: [CSV104, CSV204, CSU104, CSU204]
  - Sensor tags: [CSU104-BC01, CSU204-BC01]

- **Uncontrolled or excessive Fines Area Sump Pump flow to collection boxes** — Excessive flow from CSU041 can hydraulically overload the desliming screen, increasing water and fines carry-over to the DMC Wing Tank. Incorrect valve positioning on CSC101-FSV01/CSC201-FSV01 can misroute fines circuit water entirely, disrupting circuit water balance.
  - Equipment tags: [CSU041, CBX101, CBX201]
  - Sensor tags: [CSC101-FSV01, CSC201-FSV01, CSC101-YS01, CSC201-YS01]

- **Insufficient correct medium head in Wing Tank — DMC feed pump starvation** — If desliming screen throughput drops (low feed rate, blinding, or mechanical fault) or correct medium addition fails, the Wing Tank level drops and the DMC Feed Pump may cavitate, causing surging slurry delivery to the DMC and unstable density. Note: no Wing Tank level sensor tag is identified in this section — this is an instrumentation gap given its criticality.
  - Equipment tags: [CSU101, CSU201, CPU101, CPU201, CBX103, CBX203]
  - Sensor tags: [none identified for Wing Tank level — instrumentation gap]

- **Near-size misplacement due to aperture mismatch (1.2mm/1.4mm vs nominal 2mm cut)** — Near-size particles in the 1.4–2.0mm range are subject to significant misplacement in both directions depending on particle shape, feed density, and water flow. This causes coarse coal loss to the fines circuit and fines contamination of the DMC feed simultaneously, degrading organic efficiency on both circuits.
  - Equipment tags: [CBX102, CBX202, CSC101, CSC201]
  - Sensor tags: [CSC101-YS01, CSC201-YS01]

---

## Section 3: Dense Medium Cyclone

- **Insufficient cyclone feed pressure — total spigot bypass of product** — Feed pressure below the threshold needed to sustain the air core causes both vortexes to collapse. All material flows out through the spigot and reports to rejects. Recovery drops to near zero and product ash rises sharply until the air core is re-established.
  - Equipment tags: [CPU101, CPU201, CCY101, CCY201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01]

- **Feed pump wear — loss of pressure control authority** — As the DMC feed pump impeller wears, the pump curve degrades. The VSD compensates by running at higher speed but eventually cannot maintain the setpoint pressure, shifting the diameter head below specification and causing yield loss without a visible trip or alarm.
  - Equipment tags: [CPU101, CPU201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01]

- **Partial pump blockage — pressure instability and reduced flow** — Blockage of the feed pump impeller restricts flow and destabilises pressure. Intermittent blockages cause pressure surging which drives cyclone surging and periodic yield loss.
  - Equipment tags: [CPU101, CPU201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01]

- **Faulty pressure transmitter — incorrect VSD setpoint tracking** — A drifted or failed pressure transmitter causes the VSD loop to chase an erroneous signal. The pump may under- or over-speed relative to true pressure, shifting the diameter head and cut-point. The three-minute time-averaging means a step fault may take several minutes to manifest.
  - Equipment tags: [CPU101, CPU201, CCY101, CCY201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01]

- **Low wing tank level — pressure and diameter head surging** — When the wing tank level falls below the minimum required to provide stable flooded suction, the feed pump draws air intermittently, causing cyclical pressure surges at the cyclone inlet, destabilising the air core, producing cyclone surging, and causing yield loss and elevated magnetite losses.
  - Equipment tags: [CPU101, CPU201, CCY101, CCY201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01]

- **Belt slip on feed pump drive — loss of pump speed and pressure** — Slipping drive belts reduce actual pump shaft speed below the VSD setpoint, lowering feed pressure and diameter head. The VSD cannot detect the slip (it sees electrical output, not shaft speed), resulting in sustained under-pressure, cut-point drift, and yield loss.
  - Equipment tags: [CPU101, CPU201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01]

- **Incorrect medium distribution between wing tank sections — poor mixing** — If the split of medium flow between the flushing and overflow sections of the wing tank is wrong, solids and medium are not uniformly mixed before entering the cyclone. Non-uniform feed density fluctuations degrade separation sharpness and increase the probability of surging, particularly with high near-gravity feeds.
  - Equipment tags: [CCY101, CCY201, CSU101, CSU201]
  - Sensor tags: [CPU102-DIT01, CPU202-DIT01]

- **Medium density error — cut-point shift** — The actual cyclone cut-point is substantially higher than medium density (e.g. medium 1.45 → cut-point ~1.55). A density measurement error therefore shifts the cut-point by an amplified amount. Too low a density pulls high-ash material into product; too high sends clean coal to rejects (yield and recovery loss).
  - Equipment tags: [CPU101, CPU201, CCY101, CCY201]
  - Sensor tags: [CPU102-DIT01, CPU202-DIT01]

- **Surface water on feed coal diluting medium at cyclone inlet** — Free moisture on raw coal dilutes the medium immediately ahead of the cyclone, locally reducing density below setpoint and lowering the effective cut-point, allowing higher-ash material into the product stream. The density transmitter is in the medium circuit and will not detect this dilution.
  - Equipment tags: [CCY101, CCY201]
  - Sensor tags: [CPU102-DIT01, CPU202-DIT01]

- **Elevated feed rate reducing medium-to-coal ratio** — Running feed tonnes above design rate dilutes the effective medium with solids, lowering the mass ratio of medium to coal, impairing the density-based separation mechanism, reducing sharpness (increasing Ep), and potentially driving cyclone surging if near-gravity content is also elevated.
  - Equipment tags: [CPU101, CPU201, CCY101, CCY201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01, CPU102-DIT01, CPU202-DIT01]
  
- **Cyclone surging — periodic yield loss and magnetite loss** — Near-gravity material accumulates inside the cyclone and constricts the air core until it collapses, expelling a slug of solids through the spigot. Consequences: (a) periodic transfer of clean coal to rejects (yield and recovery loss); (b) heavy screen loading that overwhelms rinsing capacity, causing elevated magnetite carry-over.
  - Equipment tags: [CCY101, CCY201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01, CPU102-DIT01, CPU202-DIT01]

- **Excessive diameter head — accelerated cyclone wear** — Operating diameter head above the nominal 9.0 ± 0.5 band significantly accelerates wear on the body lining, vortex finder, cone, and spigot. Undetected wear progressively shifts the cut-point and increases the risk of a step-change failure.
  - Equipment tags: [CCY101, CCY201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01]

- **Cyclone internal wear — cut-point drift and separation efficiency loss** — Progressive wear of the body tiles, vortex finder, lower cone, and spigot changes the internal geometry. Spigot enlargement lowers the cut-point and increases underflow volume; vortex finder wear increases short-circuit flow of coarse reject into the overflow. Wear is not directly instrumented and must be detected through periodic inspection or trending cut-point calculations from density and ash data.
  - Equipment tags: [CCY101, CCY201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01, CPU102-DIT01, CPU202-DIT01]

- **Wing tank dump valve left open on restart — medium loss** — If CSU101-FSV02/CSU201-FSV02 is not fully closed before restart, medium drains to the floor sump during operation, starving the cyclone of medium volume, destabilising density, and causing significant magnetite loss to CSU022.
  - Equipment tags: [CSU101, CSU201, CSU022]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01, CPU102-DIT01, CPU202-DIT01]

- **Insufficient pump run-on after upstream trip — coarse material blockage on restart** — If the DMC feed pump does not complete its 60-second post-trip run-on, coarse material remains in the pump, pipework, and cyclone inlet. On restart, this can block the impeller or inlet, requiring a manual wing tank dump — an unplanned event causing magnetite loss and extended downtime.
  - Equipment tags: [CPU101, CPU201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01]

- **High near-gravity content combined with other instabilities — compound separation failure** — Near-gravity material acts as a multiplier when combined with medium instability, incorrect pressure, or elevated feed rate. The compound effect produces surging, high Ep, and significant yield loss disproportionate to any single factor — cannot be diagnosed from any single instrument.
  - Equipment tags: [CCY101, CCY201, CPU101, CPU201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01, CPU102-DIT01, CPU202-DIT01]

---

## Section 4: Product and Reject Drain and Rinse Screens

- **Screen panel failure — medium bypass or size misclassification** — A failed top-deck panel on CSC102/CSC202 sends +16mm material into the -16mm product stream, raising product ash and collapsing Corex yield. A failed bottom-deck panel contaminates correct medium with dilute medium or vice versa, disrupting magnetite density control.
  - Equipment tags: [CSC102, CSC202]
  - Sensor tags: [CSV105-BC01, CSV205-BC01, CSC102-BC01, CSC202-BC01, CSC102-BC02, CSC202-BC02]

- **Rinse water cross-contamination into drain section — dilution of correct medium** — If spray water from the rinse section migrates back into the drain section underpan, clean correct medium is diluted. This lowers DMC cyclone feed density, shifting separation density and causing yield drop or ash rise, directly degrading recovery R.
  - Equipment tags: [CSC102, CSC202, CSC103, CSC203]
  - Sensor tags: [CPU102-DIT01, CPU202-DIT01]

- **Insufficient spray water volume or pressure — inadequate magnetite rinsing** — Reduced flow to any spray bar (blocked nozzles, low CTK009 level, closed/failed feed valve, blocked inline water filter) causes coal to retain adhering magnetite, elevating magnetite losses to clean coal and reject streams.
  - Equipment tags: [CSC102, CSC202, CSC103, CSC203, CTK009]
  - Sensor tags: [CTK009-FSV01, CTK009-FSV02]

- **Blocked spray nozzles — uneven coal bed rinsing** — Individual duck-foot sprays or nozzles becoming blocked create uneven wetting of the coal bed. Coal passing the screen dams without adequate turnover exposure retains a magnetite-loaded zone and causes localised magnetite carry-over to product or reject.
  - Equipment tags: [CSC102-CSY001, CSC102-CSY002, CSC102-CSY003, CSC202-CSY001, CSC202-CSY002, CSC202-CSY003, CSC103-CSY001, CSC103-CSY002, CSC203-CSY001, CSC203-CSY002]
  - Sensor tags: [CTK009-FSV01, CTK009-FSV02]

- **Protection screen blockage (correct medium or dilute medium sump) — forced module shutdown** — A blocked chute on CSV105/CSV205 or CSV103/CSV203 triggers a module feed shutdown. The root cause is typically a failed screen panel passing oversize material. Prolonged shutdown reduces throughput and may affect magnetite inventory balance.
  - Equipment tags: [CSV105, CSV205, CSV103, CSV203, CSC102, CSC202]
  - Sensor tags: [CSV105-BC01, CSV205-BC01, CSV103-BC01, CSV203-BC01]

- **Product screen abnormal vibration — structural damage or reduced screening efficiency** — High or low vibration excursions on CSC102/CSC202 indicate loose/broken screen panels, bearing failure, spring/isolator failure, or unbalanced exciter. Low vibration reduces drainage efficiency and causes wet product. Feed shuts down at high-high or low-low.
  - Equipment tags: [CSC102, CSC202]
  - Sensor tags: [CSC102-YS01, CSC202-YS01]

- **Reject screen abnormal vibration — reduced medium drainage** — Identical mechanical failure modes on CSC103/CSC203. Poor vibration additionally reduces medium drainage from the reject stream, leading to elevated magnetite losses to the rejects conveyor.
  - Equipment tags: [CSC103, CSC203]
  - Sensor tags: [CSC103-YS01, CSC203-YS01]

- **Product screen -16mm chute blockage — fine product backup and screen overloading** — A blockage in the -16mm x 2mm product discharge chute causes coal to back up onto the screen. If the blockage develops gradually before CSC102-BC01/CSC202-BC01 activates, the deepening coal bed reduces drainage efficiency and impairs rinsing, raising magnetite carry-over.
  - Equipment tags: [CSC102, CSC202]
  - Sensor tags: [CSC102-BC01, CSC202-BC01]

- **+16mm (Corex) chute blockage — forced diversion of coarse coal to centrifuges** — Activation of CSC102-BC02/CSC202-BC02 drives the Product Screen Splitter Gate (CSC102-ZC01) closed, diverting all +16mm coal to the Coarse Product Centrifuges. The centrifuges are designed for -16mm+2mm material; routing Corex coal to them risks mechanical damage, may exceed centrifuge capacity, causes wet oversize product, and eliminates Corex as a separate product grade.
  - Equipment tags: [CSC102, CSC202, CSC102-ZC01, CCE101, CCE102, CCE201, CCE202, PCV501]
  - Sensor tags: [CSC102-BC02, CSC202-BC02]

- **Reject screen chute blockage — medium flooding and increased magnetite loss** — Blockage at CSC103-BC01/CSC203-BC01 shuts down the module. Before shutdown, accumulating reject reduces medium drainage area, pushing medium into the rinse compartment and increasing magnetite losses.
  - Equipment tags: [CSC103, CSC203]
  - Sensor tags: [CSC103-BC01, CSC203-BC01]

- **Correct medium sump protection screen silently worn or blinded** — If CSV105/CSV205 is worn, blinded, or overloaded with fines, correct medium carrying fine coal or oversize passes to CSU102/CSU202 unscreened. This contaminates circulating medium with fine coal, gradually raising effective medium ash and degrading separation density control. Worn panels may not activate the blocked chute switch — a silent degradation mode.
  - Equipment tags: [CSV105, CSV205, CSU102, CSU202]
  - Sensor tags: [CSV105-BC01, CSV205-BC01]

- **Magnetic separator overflow line blockage on reject screen Spray Bar 2** — If the overflow line to CSC103-CSY002/CSC203-CSY002 blocks and the switch to clarified water is not made promptly, the six nozzles run dry, halving effective rinse capacity on the reject screen and causing significant magnetite carry-over to the rejects conveyor.
  - Equipment tags: [CSC103, CSC203, CSC103-CSY002, CSC203-CSY002]
  - Sensor tags: [none identified for overflow line flow monitoring — instrumentation gap]

- **Static pre-drain sieve wear or blinding in Product Screen Feed Box** — If the 1.2mm aperture static sieve in CBX105/CBX205 blinds, increased liquid load reports to the main product screen, reducing effective drainage area and risking rinse/drain cross-contamination. Wear passes oversized particles to the circulating medium. Neither failure is directly instrumented.
  - Equipment tags: [CBX105, CBX205]
  - Sensor tags: [none identified — instrumentation gap]

- **Clarified water head tank supply interruption — loss of secondary and bottom-deck spray** — Loss of CTK009 supply cuts clarified water to the top-deck secondary spray rows and the entire bottom-deck spray on the product screen. The bottom deck has no dirty-water fallback. Magnetite rinsing on -16mm product coal fails, producing high-magnetite centrifuge feed and increasing medium losses.
  - Equipment tags: [CTK009, CSC102, CSC202, CSC103, CSC203]
  - Sensor tags: [CTK009-FSV01, CTK009-FSV02]

---

## Section 5: Coarse Coal Centrifuge

- **Holed or worn centrifuge basket** — Perforations or wear damage in the wedge wire basket allow coal fines to pass through into the effluent stream rather than discharging onto the product conveyor. This causes direct yield loss (coal reporting to CSU103/CSU203 instead of product) and increases product moisture.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202]
  - Sensor tags: [CCE101-FSL01, CCE102-FSL01, CCE201-FSL01, CCE202-FSL01]

- **Feed moisture outside the 18–25% TM operating range** — Feed too wet accelerates basket wear and floods the basket. Feed too dry impedes transport and dewatering action. Either condition degrades product moisture performance and shortens basket life.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202, CSC102-CHT001, CSC202-CHT001]
  - Sensor tags: [none identified for feed moisture — instrumentation gap]

- **Magnetite carry-over into centrifuge product** — Magnetite bypassing the product screen (CSC102/CSC202) and reaching the centrifuge is permanently lost from the medium circuit once it discharges with product coal onto PCV401, increasing medium consumption and potentially affecting product ash specification.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202, CSC102, CSC202]
  - Sensor tags: [none at centrifuge level — diagnosed by product sampling]

- **Worn or missing accelerator bars** — Worn or missing accelerator bars at the basket feed end cause uneven coal distribution, concentrating load in part of the basket, reducing dewatering efficiency (higher product moisture), increasing localised basket wear, and causing feed to pool rather than transport to the discharge lip.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202]
  - Sensor tags: [CCE101-FSL01, CCE102-FSL01, CCE201-FSL01, CCE202-FSL01]

- **Basket speed outside normal operating range** — Too high a rotational speed accelerates basket and machine wear without proportional moisture benefit. Too low a speed produces elevated product moisture. Basket speed deviation from ~300 RPM degrades either equipment life or dewatering performance.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202]
  - Sensor tags: [none identified for basket speed — instrumentation gap]

- **Vibration stroke amplitude outside 4–6 mm normal range** — Excessive vibration amplitude increases coal transport speed, reducing dewatering residence time and producing higher product moisture. Insufficient vibration causes coal accumulation on the basket, increasing drive load and reducing throughput.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202]
  - Sensor tags: [none identified for stroke amplitude in this section]

- **Oil pump failure or low oil flow** — Low or lost oil flow triggers a protective centrifuge shutdown. If oil flow is marginal, it may indicate a developing lubrication fault that, if undetected, causes bearing or drive damage.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202]
  - Sensor tags: [CCE101-FSL01, CCE102-FSL01, CCE201-FSL01, CCE202-FSL01]

- **Second centrifuge failure causing full module idle** — If the second centrifuge in a module fails, the belt feeder stops and the entire module is idled with no partial-capacity fallback — complete loss of throughput for that module.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202]
  - Sensor tags: [CCE101-FSL01, CCE102-FSL01, CCE201-FSL01, CCE202-FSL01, CCE101-FSV01, CCE102-FSV01, CCE201-FSV01, CCE202-FSV01]

- **Feed isolation valve failure (open or closed)** — CCE-FSV01 failing closed starves the centrifuge of feed; failing open prevents isolation for maintenance, potentially forcing a module-wide idle rather than an orderly single-machine outage.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202]
  - Sensor tags: [CCE101-FSV01, CCE102-FSV01, CCE201-FSV01, CCE202-FSV01]

- **Bypass chute routing product to conveyor undewatered** — Coal routed via the bypass chute in CSC102-CHT001/CSC202-CHT001 reports to PCV401 at high moisture without dewatering. Product total moisture rises well above the 4–9% specification and may cause belt carry-back and chute blockages downstream.
  - Equipment tags: [CSC102-CHT001, CSC202-CHT001, CCE101, CCE102, CCE201, CCE202, PCV401]
  - Sensor tags: [none identified for bypass position in this section]

- **Dilute medium sump protection screen overload from holed basket** — A holed basket significantly increases solids and liquid load on CSV103/CSV203 and CSU103/CSU203. If the protection screen blinds or the sump is overwhelmed, effluent backs up into the centrifuge bowl, reducing dewatering efficiency and potentially causing spillage or loss of medium recovery.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202, CSV103, CSV203, CSU103, CSU203]
  - Sensor tags: [CSU103-LIC01, CSU203-LIC01]

---

## Section 6: Correct Medium and Density Control

- **Correct Medium Pump wear causing reduced flow** — As the CPU102/CPU202 impeller wears, flow output drops. The distributor overflow back to the correct medium sump diminishes, meaning less medium reaches the wing tank and DMC feed sump. Separation density becomes unstable and DMC throughput is constrained.
  - Equipment tags: [CPU102, CPU202, CSB101, CSB201, CSU102, CSU202]
  - Sensor tags: [CSB101-LT01, CSB201-LT01]

- **DMC feed pump cavitation due to insufficient medium supply to wing tank** — If the correct medium pump flow to the wing tank is insufficient (pump wear, weir bar misadjustment, reduced feed rate), the wing tank level drops, the DMC feed pump draws in air, and cyclone inlet pressure becomes erratic, damaging the pump and degrading separation.
  - Equipment tags: [CPU102, CPU202, CPU101, CPU201, CSB101, CSB201, CSU102, CSU202]
  - Sensor tags: [CSB101-LT01, CSB201-LT01, CPU102-DIT01, CPU202-DIT01, CCY101-PIT01, CCY201-PIT01]

- **Incorrect weir bar settings allowing raw feed bypass to clean side of wing tank** — Incorrectly set weir bars allow raw feed from the desliming screen to pass back through the 350mm orifice plate to the clean side of the wing tank and onto the oversize protection screen. This contaminates the correct medium circuit with unclassified coal and fine refuse, progressively destabilising medium density.
  - Equipment tags: [CSB101, CSB201, CSU102, CSU202]
  - Sensor tags: [CSB101-LT01, CSB201-LT01]

- **Wing tank level collapse at reduced feed rate — DMC pump cavitation** — Wet feed or high clay content limits reclaimer rate to ~700 tph. Reduced coal and rock mass to the coal side of the wing tank lowers the wing tank level, causing the DMC pump to cavitate, pressure to become erratic, and the wing tank to cease overflowing to the correct medium sump.
  - Equipment tags: [CPU102, CPU202, CPU101, CPU201, CSB101, CSB201, CSU102, CSU202]
  - Sensor tags: [CSB101-LT01, CSB201-LT01, CPU102-DIT01, CPU202-DIT01, CCY101-PIT01, CCY201-PIT01]

- **Regurgitation in the wing tank — coal bypass to clean side** — Excess medium on the coal side pushes buoyant coal up and through the 350mm orifice plate to the clean side. This manifests as erratic overflow back to the correct medium sump and ultimately triggers the CM block chute alarm.
  - Equipment tags: [CSB101, CSB201, CSU102, CSU202]
  - Sensor tags: [CSB101-LT01, CSB201-LT01]

- **Fluctuating correct medium density from manual butterfly valve misposition** — The automatic water addition valve (CPU102-FCV01/CPU202-FCV01) relies on an upstream manual butterfly valve to limit its operating range. If the manual valve is set incorrectly, water addition swings beyond the automatic controller's ability to correct, causing density to oscillate and producing ash excursions in either concentrate or tailings.
  - Equipment tags: [CPU102, CPU202, CSU102, CSU202]
  - Sensor tags: [CPU102-DIT01, CPU102-DIC01, CPU202-DIT01, CPU202-DIC01, CPU102-FCV01, CPU202-FCV01]

- **Correct medium density too high — water addition lag or valve failure** — If CPU102-FCV01/CPU202-FCV01 fails to open in response to high density, medium SG rises above setpoint, shifting the cut-point upward and causing clean coal to report to tailings, reducing yield and recovery.
  - Equipment tags: [CPU102, CPU202, CSU102, CSU202]
  - Sensor tags: [CPU102-DIT01, CPU102-DIC01, CPU202-DIT01, CPU202-DIC01, CPU102-FCV01, CPU202-FCV01]

- **Correct medium density too low — over-dilution** — Excess clarified water addition (manual valve too open, FCV01 stuck open, or splitter returning too much medium to correct medium sump) dilutes the medium below setpoint, lowering the effective cut-point, causing dense refuse to misplace into concentrate, raising product ash, and degrading recovery.
  - Equipment tags: [CPU102, CPU202, CSU102, CSU202, CSB110, CSB210]
  - Sensor tags: [CPU102-DIT01, CPU102-DIC01, CPU202-DIT01, CPU202-DIC01, CPU102-FCV01, CPU202-FCV01, CSB110-ZSC01, CSB210-ZSC01]

- **Correct Medium Splitter Box misoperation or limit switch fault** — If CSB110-ZSC01/CSB210-ZSC01 fails, the position of the splitter is unknown and the automatic density control loop cannot determine whether medium is being directed correctly. CPU102-FCV01/CPU202-FCV01 may then operate outside its effective band (15–30% open), causing density to drift uncorrected.
  - Equipment tags: [CSB110, CSB210, CSU102, CSU202, CSU103, CSU203, CPU102, CPU202]
  - Sensor tags: [CSB110-ZSC01, CSB210-ZSC01, CPU102-DIT01, CPU202-DIT01, CPU102-FCV01, CPU202-FCV01]

- **Magnetite addition pump or distribution system failure** — If CPU039, CSB002, or CSB002-ZIC01 fails mid-addition, medium density cannot be built up or replenished after losses. Without magnetite make-up, density falls, cut-point drifts downward, concentrate ash rises, and recovery is reduced.
  - Equipment tags: [CSU007, CPU039, CSB002, CSU102, CSU202, CSV105, CSV205]
  - Sensor tags: [CSB002-ZIC01, CPU102-DIT01, CPU202-DIT01]

- **Nuclear density gauge drift or calibration error** — If drift compensation fails or the scintillation detector degrades beyond its stated ±0.1% relative stability, the displayed density diverges from actual medium density. The controller then compensates for a density error that does not exist, causing real density to deviate from setpoint in either direction — shifting the cut-point and impacting ash and recovery without any process alarm indicating the true cause.
  - Equipment tags: [CPU102, CPU202]
  - Sensor tags: [CPU102-DIT01, CPU202-DIT01]

---

## Section 7: Magnetite Recovery Circuit

- **Worn tailings spigots on magnetic separators** — Spigot wear increases the internal diameter, raising downward fluid drag velocity and dislodging captured magnetite. Magnetics losses to tailings exceed the 0.05 g/L limit and drive overall consumption above the 0.5 kg/tdcf target.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [none identified — diagnosed by periodic tailings sampling]

- **Blockage above tailings spigot** — A blockage accumulating above a spigot causes localised turbulence that dislodges captured magnetite, increasing tailings losses.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [CSB112-LIT01, CSB212-LIT01]

- **Exceeded magnetic loading capacity** — When the mass of magnetics presented to the drum exceeds its removal capacity, surplus magnetite reports to tailings, increasing consumption and coarsening the circuit medium grade over time, destabilising DMC performance.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [CSB112-LIT01, CSB212-LIT01]

- **Incorrect drum/magnet angle after maintenance** — If the magnet angle is not reset correctly after any maintenance where the drum shaft is loosened, the concentrate discharge zone is mispositioned, reducing recovery to correct medium and increasing tailings losses.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [none identified — confirmed by concentrate density sampling and tailings magnetics assay]

- **Squeeze pan gap set incorrectly** — If the gap between the drum and discharge pan is too tight, captured magnetite is forced back into the tank and lost to tailings. If too loose, excess water reports to concentrate, diluting the correct medium sump and potentially destabilising DMC density.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [CPU102-DIT01, CPU202-DIT01]

- **Variable or out-of-range hydraulic flow rate to magnetic separators** — Increasing slurry velocity raises fluid drag on drum-held magnetite, causing detachment and increased tailings losses. Flow surges from DMC surging periodically overload the separators.
  - Equipment tags: [CPU103, CPU203, CSB102, CSB202, CSB112, CSB212, CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [CSB112-LIT01, CSB212-LIT01, CSU103-LIC01, CSU203-LIC01]

- **Slurry percent solids outside operating range** — Too dilute: increased drag on drum-held particles worsens recovery. Too concentrated: excessive viscosity limits throughput and recovery efficiency. Both push losses outside the 0.05 g/L tailings limit.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202, CSU103, CSU203, CPU103, CPU203]
  - Sensor tags: [CSU103-LIC01, CSU203-LIC01]

- **Low magnetics content in separator feed** — Very low magnetite concentration relative to non-magnetic solids reduces separation efficiency; the drum cannot operate effectively when the magnetic fraction is too small.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [none identified — feed assay/sampling required]

- **Magnetite seeping into drum via drum fracture** — A fracture in the drum shell allows magnetite-laden slurry to enter the drum interior, bypassing the magnetic field entirely, short-circuiting recovery. Detected only by periodic drum inspection and magnetic strength checks.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [none identified — detected by drum inspection only]

- **Dilute medium sump level too low — separator feed dilution** — If CSU103/CSU203 level falls below control setpoint, clarified water is added to compensate. Excessive water addition dilutes separator feed, reduces percent solids, increases drag on drum-captured magnetite, and worsens recovery.
  - Equipment tags: [CSU103, CSU203, CTK009, CPU103, CPU203]
  - Sensor tags: [CSU103-LIC01, CSU203-LIC01, CSU103-LCV01, CSU203-LCV01]

- **CSU103-FSV03 not switching correctly at startup/shutdown** — Failure to close FSV03 when material is flowing diverts return water incorrectly, starving the desliming screen of wash water and potentially flooding the sump, disrupting both dilute medium and desliming screen circuits.
  - Equipment tags: [CSU103, CSC101, CSC201]
  - Sensor tags: [CSU103-LIC01, CSU203-LIC01, CSB112-LIT01, CSB212-LIT01]

- **Magnetic separator feed box overflow disruption** — If the CSB112/CSB212 overflow path is blocked or the sump cannot accept the return, flow to the separators becomes pulsed rather than constant, causing periodic under- and over-loading of the drum and elevated tailings losses.
  - Equipment tags: [CSB112, CSB212, CSU103, CSU203, CPU103, CPU203]
  - Sensor tags: [CSB112-LIT01, CSB212-LIT01, CSU103-LIC01, CSU203-LIC01]

- **Orifice plate blockage on primary drop pipes** — Blockage of the three primary drop pipe orifice plates raises the separator tank level, alters hydraulic retention, and allows non-magnetic solids to accumulate, degrading separation efficiency and increasing magnetite carry-over to tailings.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [CSB112-LIT01, CSB212-LIT01]

- **Inadequate or blocked product screen spray coverage — high magnetite in product** — Blocked or insufficient spray nozzles on product screen spray bars fail to rinse magnetite from the product coal, causing magnetite exceeding 0.2 kg/tds to report on product.
  - Equipment tags: [CSC102, CSC202]
  - Sensor tags: [none at screen spray level — diagnosed by product sampling]

- **Incorrect pre-drain to rinse section boundary on product screen** — Incorrectly positioned boundary on CSC102/CSC202 reduces rinsing efficiency and allows magnetite above 0.2 kg/tds to remain on the product.
  - Equipment tags: [CSC102, CSC202]
  - Sensor tags: [none identified — diagnosed by product sampling]

- **Inadequate or blocked reject screen spray coverage — high magnetite in reject** — Blocked nozzles or insufficient spray water on reject screen spray bars causes reject magnetite content to exceed 0.2 kg/tds and increases overall circuit losses.
  - Equipment tags: [CSC103, CSC203]
  - Sensor tags: [none at screen spray level — diagnosed by reject sampling]

- **Heavy reject screen loading due to DMC surging — rinsing overwhelmed** — Surging in the dense medium cyclone causes periodic overloading of the reject screen, overwhelming the rinsing capacity of the spray bars and allowing magnetite-contaminated reject to bypass adequate rinsing.
  - Equipment tags: [CSC103, CSC203, CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [CSU103-LIC01, CSU203-LIC01, CSB112-LIT01, CSB212-LIT01]

- **Incorrect pre-drain to rinse section boundary on reject screen** — Incorrectly positioned boundary on CSC103/CSC203 causes magnetite-laden medium not to be fully captured before the rinse zone, increasing reject-stream magnetite losses.
  - Equipment tags: [CSC103, CSC203]
  - Sensor tags: [none identified — diagnosed by reject sampling]

- **Magnetite grade coarsening from persistent high losses** — If consumption consistently exceeds 2 kg/t, finer particles are preferentially lost and the remaining circuit medium becomes coarser, reducing medium stability and causing DMC surging. This is self-reinforcing: surging causes further losses, accelerating grade coarsening.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202, CSU102, CSU202, CSC103, CSC203, CCE101, CCE102, CCE201, CCE202]
  - Sensor tags: [CSU103-LIC01, CSU203-LIC01]

- **Magnetite grade coarsening from very low consumption** — At very low consumption (< 0.3 kg/t), no fresh fine magnetite is added to replace naturally lost fine fractions. The medium progressively coarsens and destabilises DMC separation — the same endpoint as high-loss coarsening but silent because gross consumption figures appear acceptable.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202, CSU102, CSU202]
  - Sensor tags: [none identified — monitored by medium grade sampling and rheology checks]

- **Coarse centrifuge effluent increasing magnetite load on dilute circuit** — Magnetite entrained in centrifuge effluent (CCE101/CCE102, CCE201/CCE202) reports to CSU103/CSU203. If centrifuge performance degrades (e.g. holed basket), magnetite loading on the dilute circuit rises, potentially exceeding separator loading capacity and driving up tailings losses.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202, CSU103, CSU203, CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [CSU103-LIC01, CSU203-LIC01, CSB112-LIT01, CSB212-LIT01]

- **Correct medium distributor or sump disruption blocking concentrate return** — If CSB101/CSB201 or CSU102/CSU202 is blocked or overflowing, magnetic separator concentrate cannot gravitate freely back to the correct medium circuit. This backs up concentrate into the separator, interferes with discharge, and can cause concentrate re-entrainment into the tailings stream.
  - Equipment tags: [CSB101, CSB201, CSU102, CSU202, CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [CSB101-LT01, CSB201-LT01]

---

## Section 8: Circuit Performance and Limitations

- **Plant feed too coarse** — Oversized feed reduces the medium-to-coal ratio in the DMC feed, increases screen loadings on product and reject screens (driving magnetite losses), and risks overloading the coarse coal centrifuges. A 1% DMC yield loss is equivalent to 4–5% flotation yield loss.
  - Equipment tags: [CFE101, CFE201, CSC101, CSC201, CSC102, CSC202, CSC103, CSC203, CCE101, CCE102, CCE201, CCE202]
  - Sensor tags: [CFE101-WT01, CFE201-WT01, CSC101-YS01, CSC201-YS01, CSC102-YS01, CSC202-YS01, CSC103-YS01, CSC203-YS01, CCY101-PIT01, CCY201-PIT01]

- **Water carry-over from the desliming screen causing erratic density control** — Excess water passing forward from the desliming screen dilutes the circulating medium and destabilises the density control loop, shifting the partition curve and causing misplacement of near-gravity particles.
  - Equipment tags: [CSC101, CSC201, CPU101, CPU201, CPU102, CPU202, CSU102, CSU202, CCY101, CCY201]
  - Sensor tags: [CSC101-YS01, CSC201-YS01, CPU102-DIT01, CPU202-DIT01, CSU102-LIT01, CSU202-LIT01, CCY101-PIT01, CCY201-PIT01]

- **Excess near-gravity material in feed — cyclone surging and yield loss** — When the proportion of particles close to the operating separation density is high, the DMC cyclone is susceptible to surging and reduced separation efficiency. Small changes in ca or fa at near-gravity conditions cause large swings in organic efficiency R.
  - Equipment tags: [CCY101, CCY201, CPU101, CPU201, CPU102, CPU202]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01, CPU102-DIT01, CPU202-DIT01]

- **Elevated magnetite losses (above 2 kg/t) causing medium grade coarsening** — Persistent high magnetite losses cause the circulating magnetite to coarsen, reducing medium stability, causing DMC surging, and degrading separation efficiency.
  - Equipment tags: [CSC102, CSC202, CSC103, CSC203, CMS101, CMS102, CMS201, CMS202, CCY101, CCY201, CPU102, CPU202, CSU102, CSU202, CSU103, CSU203]
  - Sensor tags: [CSC102-YS01, CSC202-YS01, CSC103-YS01, CSC203-YS01, CPU102-DIT01, CPU202-DIT01, CSU102-LIT01, CSU202-LIT01, CCY101-PIT01, CCY201-PIT01]

- **Very low magnetite consumption (below 0.3 kg/t) causing medium grade coarsening** — At very low consumption, ultra-fine magnetite fractions are lost through normal attrition with no fresh magnetite added, causing the medium to become progressively finer, increasing viscosity and reducing medium stability — same endpoint as elevated losses but silent because consumption figures look acceptable.
  - Equipment tags: [CMS101, CMS102, CMS201, CMS202, CCY101, CCY201, CPU102, CPU202, CSU102, CSU202, CSU103, CSU203]
  - Sensor tags: [CPU102-DIT01, CPU202-DIT01, CSU102-LIT01, CSU202-LIT01, CCY101-PIT01, CCY201-PIT01]

- **Inadequate or uneven screen spray coverage — magnetite losses and medium contamination** — Insufficient rinsing causes magnetite to carry forward with product or reject streams. Uneven coverage creates channelling. Both increase magnetite losses and contaminate product or reject with medium, distorting plant density control.
  - Equipment tags: [CSC102, CSC202, CSC103, CSC203, CMS101, CMS102, CMS201, CMS202]
  - Sensor tags: [CSC102-YS01, CSC202-YS01, CSC103-YS01, CSC203-YS01, CPU102-DIT01, CPU202-DIT01]

- **Non-magnetics contamination in spray rinsing water — product ash degradation** — Non-magnetic solids present in the rinse spray water are introduced directly onto the product screens, adding extraneous ash-bearing material to the product stream, raising concentrate ash (ca) and directly worsening organic efficiency R.
  - Equipment tags: [CSC102, CSC202, CSC103, CSC203, CSU102, CSU202, CSU103, CSU203]
  - Sensor tags: [CSC102-YS01, CSC202-YS01, CSC103-YS01, CSC203-YS01, CPU102-DIT01, CPU202-DIT01]

- **Feed misaligned across screen width** — Feed not distributed across the full screen width creates uneven bed depth, reducing screening efficiency and increasing magnetite carry-over. Localised overloading can cause screen blinding or panel damage.
  - Equipment tags: [CSC101, CSC201, CSC102, CSC202, CSC103, CSC203, CFE101, CFE201]
  - Sensor tags: [CFE101-WT01, CFE201-WT01, CSC101-YS01, CSC201-YS01, CSC102-YS01, CSC202-YS01, CSC103-YS01, CSC203-YS01]

- **Heavy or uneven screen loadings across modules** — Uneven feed distribution between modules creates overloaded and underloaded modules simultaneously, reducing overall circuit efficiency. Detectable by comparing reject screen loadings across modules during walk-throughs.
  - Equipment tags: [CSC101, CSC201, CSC102, CSC202, CSC103, CSC203, CFE101, CFE201, CPU101, CPU201]
  - Sensor tags: [CFE101-WT01, CFE201-WT01, CSC101-YS01, CSC201-YS01, CSC102-YS01, CSC202-YS01, CSC103-YS01, CSC203-YS01, CCY101-PIT01, CCY201-PIT01]

- **Blocked magnetic separator tailings discharge points** — Blockages prevent recovered magnetite from flowing freely back into the circuit, reducing separator efficiency and allowing medium to bypass recovery, increasing net magnetite loss.
  - Equipment tags: [CMS101, CMS102, CMS201, CMS202, CSU102, CSU202, CSU103, CSU203]
  - Sensor tags: [CSU102-LIT01, CSU202-LIT01, CPU102-DIT01, CPU202-DIT01]

- **Insufficient level in magnetic separator tub** — If the tub level is too low, the drum lifts magnetite from insufficient slurry depth, reducing capture efficiency and increasing net magnetite losses to the dilute medium and tailings stream.
  - Equipment tags: [CMS101, CMS102, CMS201, CMS202, CSU103, CSU203]
  - Sensor tags: [CSU102-LIT01, CSU202-LIT01, CPU102-DIT01, CPU202-DIT01]

- **Magnetic separator drum not turning freely** — A seized, stalled, or slow-running drum fails to lift and discharge magnetite concentrate, causing magnetite accumulation in the tub and carry-over to tailings. Loss of drum rotation effectively bypasses magnetic recovery for that separator.
  - Equipment tags: [CMS101, CMS102, CMS201, CMS202]
  - Sensor tags: [CPU102-DIT01, CPU202-DIT01, CSU102-LIT01, CSU202-LIT01]

- **Magnetic separator concentrate not entering correct medium sump** — If concentrate discharge from the magnetic separators is misrouted or overflowing, recovered magnetite does not return to CSU102/CSU202, disrupting medium inventory and density balance.
  - Equipment tags: [CMS101, CMS102, CMS201, CMS202, CSU102, CSU202]
  - Sensor tags: [CSU102-LIT01, CSU202-LIT01, CPU102-DIT01, CPU202-DIT01]

- **Density gauge discrepancy between Marcy/lab and online transmitter** — A divergence between the online density transmitter and an independent Marcy or laboratory check indicates instrument drift, fouling, or failure. Operating on incorrect displayed density causes systematic misplacement of near-gravity material — a silent yield or ash loss.
  - Equipment tags: [CPU102, CPU202, CCY101, CCY201]
  - Sensor tags: [CPU102-DIT01, CPU202-DIT01, CCY101-PIT01, CCY201-PIT01]

- **Coal present on reject screens — product misplacement to reject** — Visual presence of coal on the reject screen indicates float material is reporting to the DMC cyclone underflow. Direct yield loss — recoverable coal is discarded to tailings, reducing R in both the full and yield-based recovery formula.
  - Equipment tags: [CCY101, CCY201, CSC103, CSC203, CPU102, CPU202]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01, CPU102-DIT01, CPU202-DIT01, CSC103-YS01, CSC203-YS01]

- **Reject present on product screens — misplacement of reject to product** — Visible reject material (shale/rock) on the product screen indicates sink material is reporting to the DMC cyclone overflow. Raises product ash (ca), reducing organic efficiency R and may cause product specification failures.
  - Equipment tags: [CCY101, CCY201, CSC102, CSC202, CPU102, CPU202]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01, CPU102-DIT01, CPU202-DIT01, CSC102-YS01, CSC202-YS01]

- **Holed centrifuge basket — coal loss to effluent circuit** — A hole or failure in a Coarse Product Centrifuge basket allows sized coal particles to pass through into the effluent stream rather than being retained as dry product, causing coal loss to the dilute medium circuit and reducing saleable yield.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202]
  - Sensor tags: [CSC102-YS01, CSC202-YS01, CFE101-WT01, CFE201-WT01]

- **Desliming screen inefficiency — fines carry-over degrading DMC medium** — Poor desliming performance allows excess fines and slimes to carry forward into the DMC circuit, increasing medium viscosity, destabilising the cyclone medium, degrading separation efficiency, blinding product/reject screens, and increasing non-magnetic contamination.
  - Equipment tags: [CSC101, CSC201, CPU101, CPU201, CCY101, CCY201]
  - Sensor tags: [CSC101-YS01, CSC201-YS01, CCY101-PIT01, CCY201-PIT01, CPU102-DIT01, CPU202-DIT01]
