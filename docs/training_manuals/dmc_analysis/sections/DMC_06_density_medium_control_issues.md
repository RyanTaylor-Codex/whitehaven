# DMC Issues — Section 6: Correct Medium and Density Control

- **Correct Medium Pump wear causing reduced flow** — As the CPU102/CPU202 impeller wears, flow output drops. The distributor overflow back to the correct medium sump diminishes and eventually stops, meaning less medium reaches the wing tank and DMC feed sump. Separation density becomes unstable and DMC throughput is constrained. The Correct Medium Distributor Level Transmitter (CSB101-LT01/CSB201-LT01) can indicate pump wear before performance degrades significantly.
  - Equipment tags: [CPU102, CPU202, CSB101, CSB201, CSU102, CSU202]
  - Sensor tags: [CSB101-LT01, CSB201-LT01]

- **DMC feed pump cavitation due to insufficient medium supply to wing tank** — If the correct medium pump flow to the wing tank is insufficient (pump wear, weir bar misadjustment, reduced feed rate), the wing tank level drops, the DMC feed pump draws in air, and cyclone inlet pressure becomes erratic. Cavitation damages the pump and causes unstable cyclone separation, degrading sharpness and recovery.
  - Equipment tags: [CPU102, CPU202, CPU101, CPU201, CSB101, CSB201, CSU102, CSU202]
  - Sensor tags: [CSB101-LT01, CSB201-LT01, CPU102-DIT01, CPU202-DIT01, CCY101-PIT01, CCY201-PIT01]

- **Incorrect weir bar settings allowing raw feed bypass to clean side of wing tank** — Incorrectly set weir bars in the correct medium distributor allow raw feed discharging from the desliming screen to pass back through the 350mm orifice plate to the clean side of the wing tank and onto the oversize protection screen on top of the correct medium sump. This contaminates the correct medium circuit with unclassified coal and fine refuse, progressively destabilising medium density and fouling the circuit.
  - Equipment tags: [CSB101, CSB201, CSU102, CSU202]
  - Sensor tags: [CSB101-LT01, CSB201-LT01]

- **Wing tank level collapse at reduced feed rate — DMC pump cavitation** — Wet feed or high clay content limits reclaimer rate to ~700 tph. Reduced coal and rock mass to the coal side of the wing tank lowers the wing tank level. The DMC pump ramps to 100% speed, draws in air, and pressure becomes erratic. The wing tank ceases to overflow to the correct medium sump, breaking normal density circulation and impairing cyclone separation performance.
  - Equipment tags: [CPU102, CPU202, CPU101, CPU201, CSB101, CSB201, CSU102, CSU202]
  - Sensor tags: [CSB101-LT01, CSB201-LT01, CPU102-DIT01, CPU202-DIT01, CCY101-PIT01, CCY201-PIT01]

- **Regurgitation in the wing tank — coal bypass to clean side** — Excess medium on the coal side of the wing tank pushes buoyant coal up and through the 350mm orifice plate to the clean side. This manifests as erratic overflow back to the correct medium sump and ultimately triggers the CM block chute alarm. Coal lost to the clean side reduces yield and can block downstream correct medium handling.
  - Equipment tags: [CSB101, CSB201, CSU102, CSU202]
  - Sensor tags: [CSB101-LT01, CSB201-LT01]

- **Fluctuating correct medium density from manual butterfly valve misposition** — The automatic water addition valve (CPU102-FCV01/CPU202-FCV01) relies on an upstream manual butterfly valve to limit its operating range. If the manual valve is set too open or too closed, effective water addition swings beyond the automatic controller's ability to correct, causing density to oscillate. Unstable density directly shifts the effective separation SG, producing ash excursions in either concentrate or tailings and degrading organic efficiency.
  - Equipment tags: [CPU102, CPU202, CSU102, CSU202]
  - Sensor tags: [CPU102-DIT01, CPU102-DIC01, CPU202-DIT01, CPU202-DIC01, CPU102-FCV01, CPU202-FCV01]

- **Correct medium density too high — water addition lag or valve failure** — If the density controller fails to open CPU102-FCV01/CPU202-FCV01 in response to high density (valve fault, instrument fault, or controller in manual), medium SG rises above setpoint. The effective cut-point shifts upward, misplacing near-density material: clean coal reports to tailings, reducing yield and recovery.
  - Equipment tags: [CPU102, CPU202, CSU102, CSU202]
  - Sensor tags: [CPU102-DIT01, CPU102-DIC01, CPU202-DIT01, CPU202-DIC01, CPU102-FCV01, CPU202-FCV01]

- **Correct medium density too low — over-dilution** — Excess clarified water addition (manual valve too open, FCV01 stuck open, or splitter returning too much medium to correct medium sump) dilutes the medium below setpoint. The effective cut-point falls, causing dense refuse particles to misplace into the concentrate, raising product ash and degrading recovery.
  - Equipment tags: [CPU102, CPU202, CSU102, CSU202, CSB110, CSB210]
  - Sensor tags: [CPU102-DIT01, CPU102-DIC01, CPU202-DIT01, CPU202-DIC01, CPU102-FCV01, CPU202-FCV01, CSB110-ZSC01, CSB210-ZSC01]

- **Correct Medium Splitter Box misoperation or limit switch fault** — The splitter box (CSB110/CSB210) is the primary mechanism for stabilising density. If CSB110-ZSC01/CSB210-ZSC01 fails, the position of the splitter is unknown and the automatic density control loop cannot determine whether medium is being directed correctly. CPU102-FCV01/CPU202-FCV01 may then operate outside its effective band (nominally 15–30% open), causing density to drift uncorrected.
  - Equipment tags: [CSB110, CSB210, CSU102, CSU202, CSU103, CSU203, CPU102, CPU202]
  - Sensor tags: [CSB110-ZSC01, CSB210-ZSC01, CPU102-DIT01, CPU202-DIT01, CPU102-FCV01, CPU202-FCV01]

- **Magnetite addition pump or distribution system failure** — If CPU039, CSB002, or the splitter (CSB002-ZIC01) fails mid-addition, medium density cannot be built up or replenished after losses. Without magnetite make-up, medium density falls as magnetite is lost to product and tailings drains, causing the cut-point to drift downward, raising concentrate ash and reducing recovery. Protection screens (CSV105, CSV205) also risk oversize magnetite lumps entering the sumps if bypassed or blinded.
  - Equipment tags: [CSU007, CPU039, CSB002, CSU102, CSU202, CSV105, CSV205]
  - Sensor tags: [CSB002-ZIC01, CPU102-DIT01, CPU202-DIT01]

- **Nuclear density gauge drift or calibration error** — The gamma-source density gauge provides the primary feedback signal to the density controller. If drift compensation fails or the scintillation detector degrades beyond its stated ±0.1% relative stability, the displayed density diverges from actual medium density. The controller then adds water or diverts medium to compensate for a density error that does not exist, causing real density to deviate from setpoint in either direction — shifting the cut-point and impacting both ash and recovery without any process alarm indicating the true cause.
  - Equipment tags: [CPU102, CPU202]
  - Sensor tags: [CPU102-DIT01, CPU202-DIT01]
