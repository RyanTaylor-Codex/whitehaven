# DMC Issues — Section 5: Coarse Coal Centrifuge

- **Holed or worn centrifuge basket** — Perforations or wear damage in the wedge wire basket allow coal fines to pass through into the effluent stream rather than discharging onto the product conveyor. This causes direct yield loss (coal reporting to Dilute Medium Sump CSU103/CSU203 instead of product) and increases product moisture because coarser material may bypass the effective dewatering zone. Recovery is reduced as clean coal is lost to the dilute medium circuit.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202]
  - Sensor tags: [CCE101-FSL01, CCE102-FSL01, CCE201-FSL01, CCE202-FSL01]

- **Feed moisture outside the 18–25% TM operating range** — Feed that is too wet accelerates basket wear and floods the basket, reducing dewatering efficiency. Feed that is too dry impedes the transport and dewatering action across the basket surface. Either condition degrades product moisture performance and causes uneven basket loading, shortening basket life and reducing throughput.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202, CSC102-CHT001, CSC202-CHT001]
  - Sensor tags: [none identified for feed moisture — instrumentation gap; online moisture analyser or manual sampling required]

- **Magnetite carry-over into centrifuge product** — Magnetite that bypasses the product screen (CSC102/CSC202) and reaches the centrifuge is permanently lost from the medium circuit once it discharges with product coal onto PCV401. This increases medium consumption and operating cost, and may affect product ash specification.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202, CSC102, CSC202]
  - Sensor tags: [none identified for centrifuge-level magnetite detection — diagnosed by product sampling]

- **Worn or missing accelerator bars** — Accelerator bars at the feed end of the basket bring feed material up to basket speed. Worn or missing bars cause uneven coal distribution across the basket surface, concentrating load in part of the basket, reducing dewatering efficiency (higher product moisture), increasing localised basket wear, and causing feed to pool rather than transport correctly to the discharge lip.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202]
  - Sensor tags: [CCE101-FSL01, CCE102-FSL01, CCE201-FSL01, CCE202-FSL01]

- **Basket speed outside normal operating range** — Operating at too high a rotational speed accelerates basket and machine wear without proportional moisture benefit. Too low a speed reduces centrifugal force and produces elevated product moisture. Basket speed deviation from ~300 RPM degrades either equipment life or dewatering performance.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202]
  - Sensor tags: [none identified for basket speed in this section — instrumentation gap]

- **Vibration stroke amplitude outside 4–6 mm normal range** — Excessive vibration amplitude increases coal transport speed, reducing residence time in the dewatering zone and resulting in higher product moisture. Insufficient vibration causes coal to accumulate on the basket, potentially flooding it, increasing drive load, and reducing throughput.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202]
  - Sensor tags: [none identified for stroke amplitude in this section]

- **Oil pump failure or low oil flow** — Low or lost oil flow triggers a protective centrifuge shutdown. If oil flow is marginal rather than failed, it may indicate a developing lubrication fault that, if undetected, causes bearing or drive damage. Loss of one centrifuge reduces module throughput capacity.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202]
  - Sensor tags: [CCE101-FSL01, CCE102-FSL01, CCE201-FSL01, CCE202-FSL01]

- **Second centrifuge failure causing full module idle** — The sequence logic only allows one centrifuge per module to be offline while the other runs. If the second centrifuge in a module fails, the belt feeder stops and the entire module is idled. This is a complete loss of throughput for that module with no partial-capacity fallback — all feed coal that would have been processed through that circuit is stopped.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202]
  - Sensor tags: [CCE101-FSL01, CCE102-FSL01, CCE201-FSL01, CCE202-FSL01, CCE101-FSV01, CCE102-FSV01, CCE201-FSV01, CCE202-FSV01]

- **Feed isolation valve failure (open or closed)** — CCE101-FSV01/CCE102-FSV01/CCE201-FSV01/CCE202-FSV01 failing closed starves the centrifuge of feed; failing open prevents isolation for maintenance, potentially forcing a module-wide idle rather than an orderly single-machine outage. Either failure mode reduces operational flexibility and throughput.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202]
  - Sensor tags: [CCE101-FSV01, CCE102-FSV01, CCE201-FSV01, CCE202-FSV01]

- **Bypass chute routing product to conveyor undewatered** — If coal is routed via the bypass chute in CSC102-CHT001/CSC202-CHT001 — whether intentionally during a centrifuge outage or due to a chute fault — it reports to PCV401 at high moisture without dewatering. Product total moisture rises well above the 4–9% specification, may cause belt carry-back and chute blockages downstream, and produces non-conforming product.
  - Equipment tags: [CSC102-CHT001, CSC202-CHT001, CCE101, CCE102, CCE201, CCE202, PCV401]
  - Sensor tags: [none identified for bypass position in this section]

- **Dilute medium sump protection screen overload from holed basket** — A holed basket significantly increases solids and liquid load on CSV103/CSV203 and CSU103/CSU203. If the protection screen blinds or the sump is overwhelmed, effluent backs up into the centrifuge bowl, reducing dewatering efficiency and potentially causing spillage or loss of medium recovery.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202, CSV103, CSV203, CSU103, CSU203]
  - Sensor tags: [CSU103-LIC01, CSU203-LIC01]
