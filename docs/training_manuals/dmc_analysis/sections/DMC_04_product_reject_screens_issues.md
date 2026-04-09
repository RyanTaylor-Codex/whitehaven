# DMC Issues — Section 4: Product and Reject Drain and Rinse Screens

- **Screen panel failure — medium bypass or size misclassification** — Polyurethane panel failure on either the top deck (16mm cut) or bottom deck (1.2mm cut) of the product screen allows oversized material to pass through or allows medium to bypass incorrectly between drain and rinse underpan sections. A failed top-deck panel sends +16mm material into the -16mm product stream, raising product ash and collapsing Corex yield. A failed bottom-deck panel contaminates correct medium with dilute medium or vice versa, disrupting magnetite density control and increasing losses.
  - Equipment tags: [CSC102, CSC202]
  - Sensor tags: [CSV105-BC01, CSV205-BC01, CSC102-BC01, CSC202-BC01, CSC102-BC02, CSC202-BC02]

- **Rinse water cross-contamination into drain section — dilution of correct medium** — If spray water from the rinse section migrates back into the drain section underpan — due to excessive spray pressure, dam failure, screen inclination issues, or overloading — clean correct medium is diluted. This lowers medium density in the DMC cyclone feed, shifting separation density and causing either coal loss to reject (yield drop) or reject contamination of product (ash rise), directly degrading recovery R.
  - Equipment tags: [CSC102, CSC202, CSC103, CSC203]
  - Sensor tags: [CPU102-DIT01, CPU202-DIT01]

- **Insufficient spray water volume or pressure — inadequate magnetite rinsing** — Reduced flow to any spray bar (blocked nozzles, low CTK009 head tank level, closed/failed feed valve, blocked inline water filter) causes coal leaving the screen to retain adhering magnetite. This causes elevated magnetite losses to clean coal and reject streams, increasing medium make-up costs, and may contaminate product with extraneous ash from magnetite itself.
  - Equipment tags: [CSC102, CSC202, CSC103, CSC203, CTK009]
  - Sensor tags: [CTK009-FSV01, CTK009-FSV02]

- **Blocked spray nozzles — uneven coal bed rinsing** — Individual duck-foot sprays or nozzles within any spray bar becoming blocked (scale, magnetite build-up) create uneven wetting of the coal bed. The coal bed turnover at screen dams is where spray is most effective — uneven spray means some coal passes a dam without adequate turnover exposure, leaving a magnetite-loaded zone and causing localised magnetite carry-over to product or reject.
  - Equipment tags: [CSC102-CSY001, CSC102-CSY002, CSC102-CSY003, CSC202-CSY001, CSC202-CSY002, CSC202-CSY003, CSC103-CSY001, CSC103-CSY002, CSC203-CSY001, CSC203-CSY002]
  - Sensor tags: [CTK009-FSV01, CTK009-FSV02]

- **Protection screen blockage (correct medium or dilute medium sump) — forced module shutdown** — A blocked chute on CSV105/CSV205 or CSV103/CSV203 triggers a module feed shutdown. The root cause is typically a failed screen panel passing oversize material. Prolonged shutdown reduces throughput and may affect magnetite inventory balance.
  - Equipment tags: [CSV105, CSV205, CSV103, CSV203, CSC102, CSC202]
  - Sensor tags: [CSV105-BC01, CSV205-BC01, CSV103-BC01, CSV203-BC01]

- **Product screen abnormal vibration — structural damage or reduced screening efficiency** — High or low vibration excursions on CSC102/CSC202 indicate loose/broken screen panels, bearing failure, spring/isolator failure, or unbalanced exciter. Low vibration means the screen is not stratifying the coal bed, reducing drainage efficiency and causing wet product. High vibration risks structural damage. Feed shuts down at high-high or low-low.
  - Equipment tags: [CSC102, CSC202]
  - Sensor tags: [CSC102-YS01, CSC202-YS01]

- **Reject screen abnormal vibration — reduced medium drainage** — Identical mechanical failure modes as for the product screen. Poor vibration on CSC103/CSC203 additionally reduces medium drainage from the reject stream, leading to elevated magnetite losses to the rejects conveyor and reduced medium recovery.
  - Equipment tags: [CSC103, CSC203]
  - Sensor tags: [CSC103-YS01, CSC203-YS01]

- **Product screen -16mm chute blockage — fine product backup and screen overloading** — A blockage in the -16mm x 2mm product discharge chute (detected by CSC102-BC01/CSC202-BC01) causes coal to back up onto the screen. If the blockage develops gradually before the switch activates, the deepening coal bed reduces drainage efficiency and may divert coal into the incorrect medium section. A deep bed also impairs rinsing, raising magnetite carry-over.
  - Equipment tags: [CSC102, CSC202]
  - Sensor tags: [CSC102-BC01, CSC202-BC01]

- **+16mm (Corex) chute blockage — forced diversion of coarse coal to centrifuges** — Activation of CSC102-BC02/CSC202-BC02 drives the Product Screen Splitter Gate (CSC102-ZC01) closed, diverting all +16mm coal away from Product Bypass Conveyor (PCV501) and to the Coarse Product Centrifuges (CCE101/CCE102, CCE201/CCE202). The centrifuges are designed for -16mm+2mm material; routing +16mm Corex coal to them risks mechanical damage, may exceed centrifuge capacity, causes coal spillage or wet oversize product, and eliminates Corex as a separate product grade.
  - Equipment tags: [CSC102, CSC202, CSC102-ZC01, CCE101, CCE102, CCE201, CCE202, PCV501]
  - Sensor tags: [CSC102-BC02, CSC202-BC02]

- **Reject screen chute blockage — medium flooding and increased magnetite loss** — Blockage detected by CSC103-BC01/CSC203-BC01 shuts down the module. Before shutdown, accumulating reject on the screen reduces medium drainage area, pushing medium into the rinse compartment and increasing magnetite losses to the dilute medium stream and ultimately to the rejects conveyor.
  - Equipment tags: [CSC103, CSC203]
  - Sensor tags: [CSC103-BC01, CSC203-BC01]

- **Correct medium sump protection screen worn or silently blinded** — If CSV105/CSV205 is worn, blinded, or overloaded with fines, correct medium carrying fine coal or oversize passes to CSU102/CSU202 unscreened. This contaminates circulating medium with fine coal, gradually raising effective medium ash and degrading separation density control. Worn panels may not activate the blocked chute switch, making this a silent degradation mode.
  - Equipment tags: [CSV105, CSV205, CSU102, CSU202]
  - Sensor tags: [CSV105-BC01, CSV205-BC01]

- **Magnetic separator overflow line blockage on reject screen Spray Bar 2** — Reject Screen Spray Bar 2 (CSC103-CSY002/CSC203-CSY002) runs on magnetic separator overflow. If that overflow line blocks and the switch to clarified water is not made promptly, the six nozzles run dry, halving effective rinse capacity on the reject screen and causing significant magnetite carry-over to the rejects conveyor.
  - Equipment tags: [CSC103, CSC203, CSC103-CSY002, CSC203-CSY002]
  - Sensor tags: [none identified for overflow line flow monitoring — instrumentation gap]

- **Static pre-drain sieve wear or blinding in Product Screen Feed Box** — If the 1.2mm aperture static sieve in CBX105/CBX205 blinds, increased liquid load (medium + water) reports to the main product screen, reducing its effective drainage area and risking rinse/drain cross-contamination. If the panels wear and open up, oversized particles contaminate the circulating medium. Neither failure is directly instrumented.
  - Equipment tags: [CBX105, CBX205]
  - Sensor tags: [none identified — instrumentation gap]

- **Clarified water head tank supply interruption — loss of secondary and bottom-deck spray** — Loss of CTK009 supply (empty tank, blocked supply, valve fault) cuts clarified water to the top-deck secondary spray rows and the entire bottom-deck spray on the product screen. The bottom deck has no dirty-water fallback. Magnetite rinsing on -16mm product coal fails, producing high-magnetite centrifuge feed and increasing medium losses.
  - Equipment tags: [CTK009, CSC102, CSC202, CSC103, CSC203]
  - Sensor tags: [CTK009-FSV01, CTK009-FSV02]
