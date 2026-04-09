# DMC Issues — Section 2: Desliming Screen

- **Fines carry-over to DMC feed due to screen blinding or overloading** — Blinded apertures, torn/worn screen panels, excessive feed rate, or insufficient spray water cause minus 2mm fines to carry over the deck into the Wing Tank with the coarse fraction. In the DMC, fines degrade magnetite medium stability, increase medium viscosity, cause surging, and reduce organic efficiency through erratic density control and increased misplacement of product coal and reject.
  - Equipment tags: [CSC101, CSC201, CBX102, CBX202, CBX103, CBX203, CSU101, CSU201]
  - Sensor tags: [CSC101-YS01, CSC201-YS01]

- **Coarse material bypass to fines circuit via failed screen panel** — If oversize (+2mm) material passes through a failed or damaged screen panel and reports to the underpan, it is routed to the classifying cyclone feed sump and ultimately to flotation. The fines circuit cannot effectively treat coarse coal, resulting in direct product loss. Given the DMC circuit handles 70% of plant feed, even small quantities of misrouted coarse coal represent significant unrecovered yield.
  - Equipment tags: [CSC101, CSC201, CSV104, CSV204, CSU104, CSU204]
  - Sensor tags: [CSU104-BC01, CSU204-BC01]

- **Water carry-over to Wing Tank causing DMC density instability** — Excess water passing over the desliming screen decks dilutes the correct medium in the Wing Tank, reducing density below setpoint. The DMC then operates at an incorrect cut point, resulting in yield loss (recovery of coal to reject) or, if compensated by magnetite addition, potentially high product ash if density overshoots. This is the primary identified cause of erratic DMC density control.
  - Equipment tags: [CSC101, CSC201, CBX103, CBX203, CSU101, CSU201]
  - Sensor tags: [CSC101-YS01, CSC201-YS01]

- **Static sieve blinding in the feed box** — If the 1.2mm static sieve in CBX102/CBX202 blinds, the full fines load is presented to the vibrating screen without pre-desliming. This increases fines carry-over risk to the DMC and overloads the classifying cyclone circuit with excess slimes if the vibrating screen cannot compensate.
  - Equipment tags: [CBX102, CBX202, CSC101, CSC201]
  - Sensor tags: [CSC101-YS01, CSC201-YS01]

- **Spray bar or flood box failure reducing deck washing efficiency** — Loss of spray pressure from blocked duck-foot nozzles or low CTK009 head tank level, or loss of flood box flow, reduces washing of fines through the deck apertures. Partially washed fines are retained with the oversize fraction or apertures blind, causing increased fines carry-over to the DMC or reduced throughput capacity.
  - Equipment tags: [CSC101, CSC201, CTK009]
  - Sensor tags: [CSC101-CSY001, CSC201-CSY001, CSC101-CSY003, CSC201-CSY003]

- **Magnetic separator tailings quality variation contaminating flood box** — The Desliming Screen Flood Box (CSC101-CSY003/CSC201-CSY003) is fed with magnetic separator tailings rather than clean clarified water. If magnetic separator tailings carry elevated magnetite or fine coal solids due to magnet failure or separator overloading, the flood water introduces contamination directly onto the desliming screen deck, increasing fines and magnetite loading to the classifying cyclone circuit.
  - Equipment tags: [CSC101, CSC201, CSU104, CSU204]
  - Sensor tags: [CSC101-CSY003, CSC201-CSY003]

- **Desliming screen vibration amplitude outside normal range** — Low vibration amplitude indicates broken springs, worn exciters, or loose exciter bolts, reducing screening efficiency and increasing fines carry-over to the DMC. High amplitude outside design range indicates a structural fault risk. Either extreme triggers alarms; high-high or low-low shuts down the module, halting all DMC feed preparation.
  - Equipment tags: [CSC101, CSC201]
  - Sensor tags: [CSC101-YS01, CSC201-YS01]

- **Blocked discharge chute halting screen operation** — A blocked discharge chute detected by CSC101-BC01/CSC201-BC01 causes material to back up onto the screen, flooding the screen deck and ultimately tripping the screen. This stops all DMC feed preparation and forces a circuit shutdown.
  - Equipment tags: [CSC101, CSC201, CBX103, CBX203]
  - Sensor tags: [CSC101-BC01, CSC201-BC01]

- **Blocked chute on classifying cyclone feed sump protection screen** — If CSV104/CSV204 blocks (from coarse material bypassing the desliming screen, or debris), the undersize flow path is restricted or stopped. This starves the fines circuit and may cause the underpan to back up, ultimately blocking the desliming screen underflow and forcing screen shutdown.
  - Equipment tags: [CSV104, CSV204, CSU104, CSU204]
  - Sensor tags: [CSU104-BC01, CSU204-BC01]

- **Uncontrolled or excessive Fines Area Sump Pump flow to collection boxes** — Excessive flow from CSU041 can hydraulically overload the desliming screen, increasing water and fines carry-over to the DMC Wing Tank. Incorrect valve positioning on CSC101-FSV01/CSC201-FSV01 can misroute fines circuit water entirely, disrupting circuit water balance.
  - Equipment tags: [CSU041, CBX101, CBX201]
  - Sensor tags: [CSC101-FSV01, CSC201-FSV01, CSC101-YS01, CSC201-YS01]

- **Insufficient correct medium head in Wing Tank causing DMC feed pump starvation** — If the desliming screen throughput drops (low feed rate, blinding, or mechanical fault) or correct medium addition fails, the Wing Tank level drops and the DMC Feed Pump may cavitate, causing surging slurry delivery to the DMC and unstable density — directly reducing separation efficiency and organic efficiency. Note: no Wing Tank level sensor tag is identified in this section, which is an instrumentation gap given its criticality.
  - Equipment tags: [CSU101, CSU201, CPU101, CPU201, CBX103, CBX203]
  - Sensor tags: [none identified for Wing Tank level — instrumentation gap]

- **Near-size misplacement due to aperture mismatch (1.2mm/1.4mm vs nominal 2mm cut)** — Near-size particles in the 1.4–2.0mm range are subject to significant misplacement in both directions depending on particle shape, feed density, and water flow. Platy or elongated particles can blind apertures or pass through above the nominal cut, causing coarse coal loss to the fines circuit and fines contamination of the DMC feed simultaneously, degrading organic efficiency on both circuits.
  - Equipment tags: [CBX102, CBX202, CSC101, CSC201]
  - Sensor tags: [CSC101-YS01, CSC201-YS01]
