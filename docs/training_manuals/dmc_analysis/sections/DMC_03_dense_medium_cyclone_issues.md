# DMC Issues — Section 3: Dense Medium Cyclone

- **Insufficient cyclone feed pressure — total spigot bypass of product** — Feed pressure below the threshold needed to sustain the air core causes both vortexes to collapse. All material — including low-ash coal — flows out through the spigot and reports to rejects. Recovery drops to near zero and product ash rises sharply until the air core is re-established.
  - Equipment tags: [CPU101, CPU201, CCY101, CCY201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01]

- **Feed pump wear — loss of pressure control authority** — As the DMC feed pump impeller wears, the pump curve degrades. The VSD compensates by running at higher speed but eventually cannot maintain the setpoint pressure, shifting the diameter head below specification and causing yield loss without a visible trip or alarm if only pressure is monitored.
  - Equipment tags: [CPU101, CPU201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01]

- **Partial pump blockage — pressure instability and reduced flow** — Blockage of the feed pump impeller restricts flow and destabilises pressure. Intermittent blockages cause pressure surging which in turn drives cyclone surging and periodic yield loss.
  - Equipment tags: [CPU101, CPU201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01]

- **Faulty pressure transmitter — incorrect VSD setpoint tracking** — A drifted or failed pressure transmitter causes the VSD loop to chase an erroneous signal. The pump may under- or over-speed relative to true pressure, shifting the diameter head and cut-point without any process change. The three-minute time-averaging dampens the signal, meaning a step fault may take several minutes to manifest.
  - Equipment tags: [CPU101, CPU201, CCY101, CCY201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01]

- **Low wing tank level — pressure and diameter head surging** — When the wing tank level falls below the minimum required to provide stable flooded suction, the feed pump draws air intermittently, causing cyclical pressure surges at the cyclone inlet. This destabilises the air core, produces cyclone surging, and results in yield loss and elevated magnetite losses.
  - Equipment tags: [CPU101, CPU201, CCY101, CCY201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01]

- **Belt slip on feed pump drive — loss of pump speed and pressure** — Slipping drive belts reduce actual pump shaft speed below the VSD setpoint, lowering feed pressure and diameter head. The VSD cannot detect the slip (it sees electrical output, not shaft speed), resulting in sustained under-pressure, cut-point drift, and yield loss.
  - Equipment tags: [CPU101, CPU201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01]

- **Incorrect medium distribution between wing tank sections — poor mixing** — If the split of medium flow between the flushing and overflow sections of the wing tank is wrong, solids and medium are not uniformly mixed before entering the cyclone. Non-uniform feed density fluctuations degrade separation sharpness and increase the probability of surging, particularly with high near-gravity feeds.
  - Equipment tags: [CCY101, CCY201, CSU101, CSU201]
  - Sensor tags: [CPU102-DIT01, CPU202-DIT01]

- **Medium density error — cut-point shift** — The actual cyclone cut-point is substantially higher than the medium density (e.g. medium 1.45 → cut-point ~1.55). An error in density measurement or drift in actual medium density therefore shifts the cut-point by an amplified amount. Too low a density pulls high-ash material into product (product quality loss); too high a density sends clean coal to rejects (yield and recovery loss).
  - Equipment tags: [CPU101, CPU201, CCY101, CCY201]
  - Sensor tags: [CPU102-DIT01, CPU202-DIT01]

- **Surface water on feed coal diluting medium at cyclone inlet** — Free moisture on raw coal feed dilutes the medium immediately ahead of the cyclone, locally reducing medium density below setpoint. This lowers the effective cut-point and allows higher-ash material into the product stream, increasing product ash. The density transmitter is positioned in the medium circuit rather than at the cyclone inlet and will not detect this dilution.
  - Equipment tags: [CCY101, CCY201]
  - Sensor tags: [CPU102-DIT01, CPU202-DIT01]

- **Elevated feed rate reducing medium-to-coal ratio** — Running feed tonnes above design rate dilutes the effective medium with solids, lowering the mass ratio of medium to coal. This impairs the density-based separation mechanism — particles have less time and buoyancy force to segregate — reducing separation sharpness (increasing Ep) and potentially driving cyclone surging if near-gravity content is also elevated.
  - Equipment tags: [CPU101, CPU201, CCY101, CCY201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01, CPU102-DIT01, CPU202-DIT01]

- **Cyclone surging — periodic yield loss and magnetite loss** — Near-gravity material accumulates inside the cyclone and constricts the air core until it collapses, expelling a slug of solids through the spigot onto the reject screen. Consequences: (a) periodic transfer of clean coal to rejects (yield and recovery loss) and (b) heavy screen loading that overwhelms rinsing capacity, causing elevated magnetite carry-over in both product and reject streams.
  - Equipment tags: [CCY101, CCY201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01, CPU102-DIT01, CPU202-DIT01]

- **Excessive diameter head — accelerated cyclone wear** — Operating diameter head above the nominal 9.0 ± 0.5 band does not immediately impair separation but significantly accelerates wear on the body lining, vortex finder, cone, and spigot. Undetected wear then progressively shifts the cut-point and increases the risk of a step-change failure.
  - Equipment tags: [CCY101, CCY201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01]

- **Cyclone internal wear — cut-point drift and separation efficiency loss** — Progressive wear of the body tiles, vortex finder, lower cone, and spigot changes the internal geometry. Spigot enlargement lowers the cut-point and increases underflow volume; vortex finder wear increases short-circuit flow of coarse reject into the overflow. Both effects degrade product quality and yield. Wear is not directly instrumented and must be detected through periodic inspection or trending cut-point calculations from density and ash data.
  - Equipment tags: [CCY101, CCY201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01, CPU102-DIT01, CPU202-DIT01]

- **Wing tank dump valve left open on restart — medium loss** — If CSU101-FSV02/CSU201-FSV02 is not fully closed before a restart attempt, the plant start sequence cannot complete (closed-limit interlock). If the interlock is defeated or fails, medium drains to the floor sump during operation, starving the cyclone of medium volume, destabilising density, and causing significant magnetite loss to CSU022.
  - Equipment tags: [CSU101, CSU201, CSU022]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01, CPU102-DIT01, CPU202-DIT01]

- **Insufficient pump run-on after upstream trip — coarse material blockage on restart** — If the DMC feed pump does not complete its 60-second post-trip run-on, coarse material remains in the pump, pipework, and cyclone inlet. On restart, this can block the impeller or inlet, requiring a manual wing tank dump — an unplanned event causing magnetite loss and extended downtime.
  - Equipment tags: [CPU101, CPU201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01]

- **High near-gravity content combined with other instabilities — compound separation failure** — Near-gravity material is handled adequately under stable conditions but acts as a multiplier when combined with medium instability, incorrect pressure, or elevated feed rate. The compound effect produces surging, high Ep, and significant yield loss disproportionate to any single factor. This interaction requires simultaneous review of density, pressure, feed rate, and product/reject ash — it cannot be diagnosed from any single instrument.
  - Equipment tags: [CCY101, CCY201, CPU101, CPU201]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01, CPU102-DIT01, CPU202-DIT01]
