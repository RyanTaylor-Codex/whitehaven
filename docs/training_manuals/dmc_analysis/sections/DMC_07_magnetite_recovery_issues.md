# DMC Issues — Section 7: Magnetite Recovery Circuit

- **Worn tailings spigots on magnetic separators** — Spigot wear increases the internal diameter, raising downward fluid drag velocity and dislodging magnetite that has been captured on the drum. Magnetics losses to tailings exceed the 0.05 g/L limit and drive overall consumption above the 0.5 kg/tdcf target.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [none identified — diagnosed by periodic tailings sampling; no inline spigot wear sensor]

- **Blockage above tailings spigot** — A blockage accumulating above a spigot restricts flow, alters hydraulic balance inside the separator tank, and causes localised turbulence that dislodges captured magnetite, increasing tailings losses.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [CSB112-LIT01, CSB212-LIT01]

- **Exceeded magnetic loading capacity** — When the mass of magnetics presented to the drum exceeds its removal capacity, surplus magnetite reports to tailings rather than concentrate. This increases magnetite consumption and coarsens the circuit medium grade over time, destabilising DM cyclone performance.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [CSB112-LIT01, CSB212-LIT01]

- **Incorrect drum/magnet angle after maintenance** — If the magnet angle is not reset correctly after any maintenance where the drum shaft is loosened, the concentrate discharge zone is mispositioned. Magnetite is released too early or too late, reducing recovery to correct medium and increasing tailings losses.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [none identified — confirmed by concentrate density sampling and tailings magnetics assay]

- **Squeeze pan gap set incorrectly** — If the gap between the drum and discharge pan is too tight, captured magnetite is forced back into the separator tank and lost to tailings. If too loose, excess water reports to concentrate, diluting the correct medium sump and potentially destabilising medium density in the DMC circuit.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [CPU102-DIT01, CPU202-DIT01]

- **Variable or out-of-range hydraulic flow rate to magnetic separators** — Increasing slurry velocity raises fluid drag force on magnetite held on the drum surface, causing detachment and increased tailings losses. Flow surges (e.g. from DMC surging) periodically overload the separators. Flow must be held constant and within design limits.
  - Equipment tags: [CPU103, CPU203, CSB102, CSB202, CSB112, CSB212, CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [CSB112-LIT01, CSB212-LIT01, CSU103-LIC01, CSU203-LIC01]

- **Slurry percent solids outside operating range** — Too dilute: reduced viscosity increases drag on drum-held particles, worsening magnetite recovery. Too concentrated: excessive viscosity limits throughput and recovery efficiency. Both conditions push losses outside the 0.05 g/L tailings limit.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202, CSU103, CSU203, CPU103, CPU203]
  - Sensor tags: [CSU103-LIC01, CSU203-LIC01]

- **Low magnetics content in separator feed (low magnetic-to-non-magnetic ratio)** — Very low magnetite concentration relative to non-magnetic solids reduces separation efficiency. The drum cannot operate effectively when the magnetic fraction is too small; non-magnetics reporting with concentrate increase and overall recovery drops.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [none identified — feed assay/sampling required; no inline magnetic content sensor]

- **Magnetite seeping into drum via drum fracture** — A fracture in the drum shell allows magnetite-laden slurry to enter the drum interior, bypassing the magnetic field entirely. This short-circuits recovery, causes anomalous consumption increases, and is detected only by periodic drum inspection and magnetic strength checks.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [none identified — detected by drum inspection; no continuous sensor]

- **Dilute medium sump level too low — separator feed dilution** — If CSU103/CSU203 level falls below control setpoint, the level controller adds clarified water to compensate. Excessive water addition dilutes the separator feed, reduces percent solids, increases drag on drum-captured magnetite, and worsens recovery. If the makeup water system fails or CTK009 is empty, pump starvation risk exists.
  - Equipment tags: [CSU103, CSU203, CTK009, CPU103, CPU203]
  - Sensor tags: [CSU103-LIC01, CSU203-LIC01, CSU103-LCV01, CSU203-LCV01]

- **CSU103-FSV03 not switching correctly at startup/shutdown** — During startup, FSV03 must be open to recycle flow back to the dilute medium sump. When material is flowing it must close to divert magnetic separator tails to the desliming screen. Failure to close diverts return water incorrectly, starving the desliming screen of wash water and potentially flooding the sump, disrupting both dilute medium and desliming screen circuits.
  - Equipment tags: [CSU103, CSC101, CSC201]
  - Sensor tags: [CSU103-LIC01, CSU203-LIC01, CSB112-LIT01, CSB212-LIT01]

- **Magnetic separator feed box overflow disruption** — CSB112/CSB212 is designed to overflow back to the dilute medium sump to maintain constant separator flow. If the overflow path is blocked or the sump cannot accept the return (high level), flow to the separators becomes pulsed rather than constant, causing periodic under- and over-loading of the drum and elevated tailings losses.
  - Equipment tags: [CSB112, CSB212, CSU103, CSU203, CPU103, CPU203]
  - Sensor tags: [CSB112-LIT01, CSB212-LIT01, CSU103-LIC01, CSU203-LIC01]

- **Orifice plate blockage on primary drop pipes** — The three smaller primary drop pipes have orifice plates to control separator level and remove non-magnetic solids. Blockage raises the separator tank level, alters hydraulic retention and drainage, and allows non-magnetic solids to accumulate, degrading separation efficiency and increasing magnetite carry-over to tailings.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [CSB112-LIT01, CSB212-LIT01]

- **Inadequate or blocked product screen spray coverage — high magnetite in product** — Blocked or insufficient spray nozzles on product screen spray bars fail to rinse magnetite from the product coal. Magnetite exceeding 0.2 kg/tds reports on product, increasing consumption and potentially affecting product quality at the point of sale.
  - Equipment tags: [CSC102, CSC202]
  - Sensor tags: [none at screen spray level — diagnosed by product sampling]

- **Incorrect pre-drain to rinse section boundary on product screen** — If the boundary between pre-drain and rinse sections on the product screen is incorrectly set, magnetite-laden medium drains into the rinse section (or rinse water contaminates the correct medium return), reducing rinsing efficiency and allowing magnetite above 0.2 kg/tds to remain on the product.
  - Equipment tags: [CSC102, CSC202]
  - Sensor tags: [none identified — diagnosed by product sampling]

- **Inadequate or blocked reject screen spray coverage — high magnetite in reject** — Blocked nozzles or insufficient spray water on reject screen spray bars fail to rinse magnetite from the reject stream, causing reject magnetite content to exceed 0.2 kg/tds and increasing overall circuit losses.
  - Equipment tags: [CSC103, CSC203]
  - Sensor tags: [none at screen spray level — diagnosed by reject sampling]

- **Heavy reject screen loading due to DMC surging — rinsing overwhelmed** — Surging in the dense medium cyclone causes periodic overloading of the reject screen with high-density solids. This overwhelms the rinsing capacity of the spray bars intermittently, allowing magnetite-contaminated reject to bypass adequate rinsing and increasing reject-stream magnetite losses above 0.2 kg/tds.
  - Equipment tags: [CSC103, CSC203, CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [CSU103-LIC01, CSU203-LIC01, CSB112-LIT01, CSB212-LIT01]

- **Incorrect pre-drain to rinse section boundary on reject screen** — If the boundary is incorrectly positioned on CSC103/CSC203, magnetite-laden medium is not fully captured before the rinse zone, increasing reject-stream magnetite losses.
  - Equipment tags: [CSC103, CSC203]
  - Sensor tags: [none identified — diagnosed by reject sampling]

- **Magnetite grade coarsening from persistent high losses** — If magnetite consumption consistently exceeds 2 kg/t, finer magnetite particles are preferentially lost (harder to recover magnetically). The remaining circuit medium becomes coarser, reducing medium stability and causing surging in the DM cyclone. This is self-reinforcing: surging causes further losses, accelerating grade coarsening.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202, CSU102, CSU202, CSC103, CSC203, CCE101, CCE102, CCE201, CCE202]
  - Sensor tags: [CSU103-LIC01, CSU203-LIC01]

- **Magnetite grade coarsening from very low consumption** — At very low consumption (< 0.3 kg/t), no fresh fine magnetite is added to replace fine fractions that are naturally lost. The medium progressively coarsens, destabilising DM cyclone separation — the same endpoint as high-loss coarsening but less obvious because gross consumption figures appear acceptable.
  - Equipment tags: [CMS101, CMS201, CMS102, CMS202, CSU102, CSU202]
  - Sensor tags: [none identified — monitored by medium grade sampling and rheology checks]

- **Coarse centrifuge effluent increasing magnetite load on dilute circuit** — Magnetite entrained in centrifuge effluent (CCE101/CCE102, CCE201/CCE202) reports to CSU103/CSU203. If centrifuge performance degrades or effluent flow increases abnormally (e.g. holed basket), magnetite loading on the dilute circuit rises, potentially exceeding separator loading capacity and driving up tailings losses.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202, CSU103, CSU203, CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [CSU103-LIC01, CSU203-LIC01, CSB112-LIT01, CSB212-LIT01]

- **Correct medium distributor or sump disruption blocking concentrate return** — If CSB101/CSB201 or CSU102/CSU202 is blocked or overflowing, magnetic separator concentrate cannot gravitate freely back to the correct medium circuit. This backs up concentrate into the separator, interferes with concentrate discharge, and can cause concentrate re-entrainment into the tailings stream.
  - Equipment tags: [CSB101, CSB201, CSU102, CSU202, CMS101, CMS201, CMS102, CMS202]
  - Sensor tags: [CSB101-LT01, CSB201-LT01]
