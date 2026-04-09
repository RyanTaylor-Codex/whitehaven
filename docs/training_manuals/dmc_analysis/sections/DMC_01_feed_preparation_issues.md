# DMC Issues — Section 1: Feed Preparation

- **Raw Coal Distributor failure to position correctly** — Pneumatic actuator failure on CSB001 means coal is not directed to the intended hopper compartment. One compartment overfills while the other starves, producing erratic feed rate to the desliming screens, variable slurry density and size distribution into the DMC, and degraded separation efficiency and recovery.
  - Equipment tags: [CSB001, RCV304, CBN001]
  - Sensor tags: [CSB001-ZS01, CSB001-ZS02, CBN001-LT01, CBN001-LT02]

- **Distributor limit switch misalignment or failure** — If CSB001-ZS01 or CSB001-ZS02 fail or activate spuriously, the control system receives incorrect position confirmation and may command oscillation before travel is complete, directing coal to neither compartment during the transition. The level control loop acts on false feedback and cannot balance compartment fill rates.
  - Equipment tags: [CSB001]
  - Sensor tags: [CSB001-ZS01, CSB001-ZS02]

- **Hopper level transmitter drift or failure** — Incorrect level readings from CBN001-LT01 or CBN001-LT02 cause the control system to misjudge hopper fill state. Oscillation frequency tuning of CSB001 becomes incorrect — compartments may overfill (triggering high-high shutdown and halting CPP feed) or run too low (starving belt feeders at low-low and interrupting plant feed), reducing circuit utilisation and throughput.
  - Equipment tags: [CBN001, CSB001, CFE101, CFE201]
  - Sensor tags: [CBN001-LT01, CBN001-LT02]

- **Blocked chute in hopper causing premature feed shutdown** — Activation of CBN001-BC01 or CBN001-BC02 (true or spurious) initiates a full feed shutdown requiring operator restart. During the shutdown, belt feeders continue drawing down the hopper and may run compartments to low-low, stopping the feeders and starving the desliming screens.
  - Equipment tags: [CBN001, RCV304, CFE101, CFE201]
  - Sensor tags: [CBN001-BC01, CBN001-BC02, CBN001-LT01, CBN001-LT02]

- **Feed rate mismatch between Circular Reclaimer and belt feeders** — A persistent imbalance between feed into CBN001 and the rate drawn by CFE101/CFE201 causes progressive hopper level drift. If undetected or control response is slow, the system trends toward high-high shutdown or low-low belt feeder stoppage, degrading the mass feedrate accuracy delivered to the desliming screens.
  - Equipment tags: [CBN001, RCV304, CFE101, CFE201]
  - Sensor tags: [CBN001-LT01, CBN001-LT02, CFE101-WT01, CFE201-WT01]

- **Belt feeder weigher inaccuracy** — A drifted or noisy signal from CFE101-WT01 or CFE201-WT01 causes belt speed to target the wrong tonnage. If understated, the belt overloads the desliming screens and increases undersize bypass to the DMC feed, degrading medium stability. If overstated, the belt runs slow, starving the circuit. Either condition shifts the actual yield/recovery operating point from design.
  - Equipment tags: [CFE101, CFE201]
  - Sensor tags: [CFE101-WT01, CFE201-WT01]

- **Single module operation without isolation bar insertion** — During single module operation, if isolation bars are not inserted at the base of the idle compartment and no coal head is present, the idle belt feeder is exposed to direct coal impact if feed is inadvertently directed there. Mechanical damage causes extended repair downtime. Also risks uncontrolled, unmeasured feed reaching the inactive module's desliming screen.
  - Equipment tags: [CSB001, CBN001, CFE101, CFE201]
  - Sensor tags: [CSB001-ZS01, CSB001-ZS02, CBN001-LT01, CBN001-LT02]

- **Desliming screen collection box blockage** — A blockage in CBX101 or CBX201 triggers a belt feeder and sluice water shutdown. When the blockage clears and the belt feeder restarts, a slug of accumulated material enters the desliming screen as a surge, overloading the static sieves and passing excess fines to the DMC feed, disrupting medium density control and degrading separation.
  - Equipment tags: [CBX101, CBX201, CFE101, CFE201]
  - Sensor tags: [CFE101-BC01, CFE201-BC01]

- **Desliming screen feed box flow control valve failing to open — belt feeder locked out** — A slow-opening, sticking, or failed CSU104-FSV01 or CSU204-FSV01 prevents the belt feeder from starting (requires 15 s confirmed open). If the valve closes for more than 5 s during operation the belt feeder trips. Repeated nuisance trips produce intermittent feed interruptions to the desliming screens and poor DMC density control.
  - Equipment tags: [CFE101, CFE201, CBX101, CBX201]
  - Sensor tags: [CSU104-FSV01, CSU204-FSV01]

- **Desliming screen feed box static sieve blinding or wear** — If the internal static sieves in CBX102/CBX202 blind with clay or near-size particles, pre-desliming efficiency drops and more fines reach the desliming screen, increasing fines carry-over to the DMC. Excess minus 1.2 mm in the medium circuit raises viscosity, increases Ep, and reduces organic efficiency and recovery. Worn or gapped sieves can pass oversize to the fines stream, causing product loss.
  - Equipment tags: [CBX102, CBX202, CSC101, CSC201]
  - Sensor tags: [CSU104-FSV01, CSU204-FSV01]

- **Area sump pump CSU041 interruption affecting collection box slurry balance** — Reduced or lost CSU041 flow lowers total liquid addition to the collection box, increasing pulp density of the coal/water mix entering CBX102/CBX202 and the desliming screen. Reduced dilution reduces partial fines removal efficiency and delivers a higher-ash fines fraction to the desliming screen, increasing fines bypass to the DMC feed.
  - Equipment tags: [CSU041, CBX101, CBX201, CBX102, CBX202]
  - Sensor tags: [CSU104-FSV01, CSU204-FSV01]
