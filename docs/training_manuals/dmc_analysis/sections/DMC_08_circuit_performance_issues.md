# DMC Issues — Section 8: Circuit Performance and Limitations

- **Plant feed too coarse** — Oversized feed reduces the medium-to-coal ratio in the DMC feed, increases screen loadings on product and reject screens (driving magnetite losses), and risks overloading the coarse coal centrifuges. Given the DMC circuit handles up to 70% of plant feed, and a 1% DMC yield loss is equivalent to 4–5% flotation yield loss, even modest coarseness has outsized consequences on overall recovery.
  - Equipment tags: [CFE101, CFE201, CSC101, CSC201, CSC102, CSC202, CSC103, CSC203, CCE101, CCE102, CCE201, CCE202]
  - Sensor tags: [CFE101-WT01, CFE201-WT01, CSC101-YS01, CSC201-YS01, CSC102-YS01, CSC202-YS01, CSC103-YS01, CSC203-YS01, CCY101-PIT01, CCY201-PIT01]

- **Water carry-over from the desliming screen causing erratic density control** — Excess water passing forward from the desliming screen dilutes the circulating medium and destabilises the density control loop. Erratic density directly translates to erratic separation density in the DMC cyclone, shifting the partition curve and causing misplacement of near-gravity particles — reducing yield and organic efficiency.
  - Equipment tags: [CSC101, CSC201, CPU101, CPU201, CPU102, CPU202, CSU102, CSU202, CCY101, CCY201]
  - Sensor tags: [CSC101-YS01, CSC201-YS01, CPU102-DIT01, CPU202-DIT01, CSU102-LIT01, CSU202-LIT01, CCY101-PIT01, CCY201-PIT01]

- **Excess near-gravity material in feed — cyclone surging and yield loss** — When the proportion of particles with density close to the operating separation density is high, the DMC cyclone is susceptible to surging and reduced separation efficiency. Near-gravity material is the most sensitive fraction to any instability; misplacement of these particles has a disproportionate effect on both ash and yield. Small changes in product ash (ca) or feed ash (fa) at near-gravity conditions cause large swings in organic efficiency R.
  - Equipment tags: [CCY101, CCY201, CPU101, CPU201, CPU102, CPU202]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01, CPU102-DIT01, CPU202-DIT01]

- **Elevated magnetite losses (above 2 kg/t) causing medium grade coarsening** — Persistent high magnetite losses cause the circulating magnetite to coarsen in grade as finer particles are preferentially lost through screens and magnetic separators. A coarser magnetite medium is less stable, prone to settling and surging in the DMC cyclone, degrading separation efficiency and increasing misplacement of product or reject.
  - Equipment tags: [CSC102, CSC202, CSC103, CSC203, CMS101, CMS102, CMS201, CMS202, CCY101, CCY201, CPU102, CPU202, CSU102, CSU202, CSU103, CSU203]
  - Sensor tags: [CSC102-YS01, CSC202-YS01, CSC103-YS01, CSC203-YS01, CPU102-DIT01, CPU202-DIT01, CSU102-LIT01, CSU202-LIT01, CCY101-PIT01, CCY201-PIT01]

- **Very low magnetite consumption (below 0.3 kg/t) causing medium grade coarsening** — At very low consumption, ultra-fine magnetite fractions are lost through normal attrition with no fresh magnetite added to replenish them. The medium becomes progressively finer, increasing viscosity and reducing medium stability, leading to cyclone instability and separation inefficiency — the same endpoint as elevated losses but via the opposite mechanism. This failure mode is silent because gross consumption figures appear acceptable.
  - Equipment tags: [CMS101, CMS102, CMS201, CMS202, CCY101, CCY201, CPU102, CPU202, CSU102, CSU202, CSU103, CSU203]
  - Sensor tags: [CPU102-DIT01, CPU202-DIT01, CSU102-LIT01, CSU202-LIT01, CCY101-PIT01, CCY201-PIT01]

- **Inadequate or uneven screen spray coverage — magnetite losses and medium contamination** — Insufficient rinsing of medium from coal and reject particles causes magnetite to carry forward with product or reject streams. Uneven coverage across screen width creates channelling — some material is under-rinsed while adjacent zones may be over-sprayed. Both increase magnetite losses and contaminate product or reject with medium, distorting plant density control.
  - Equipment tags: [CSC102, CSC202, CSC103, CSC203, CMS101, CMS102, CMS201, CMS202]
  - Sensor tags: [CSC102-YS01, CSC202-YS01, CSC103-YS01, CSC203-YS01, CPU102-DIT01, CPU202-DIT01]

- **Non-magnetics contamination in spray rinsing water — product ash degradation** — Non-magnetic solids present in the rinse spray water are introduced directly onto the product or reject screens, adding extraneous ash-bearing material to the product stream. This raises concentrate ash (ca) and directly worsens organic efficiency R for a given yield, regardless of DMC separation performance.
  - Equipment tags: [CSC102, CSC202, CSC103, CSC203, CSU102, CSU202, CSU103, CSU203]
  - Sensor tags: [CSC102-YS01, CSC202-YS01, CSC103-YS01, CSC203-YS01, CPU102-DIT01, CPU202-DIT01]

- **Feed misaligned across screen width** — Feed not distributed across the full screen width creates uneven bed depth and loading, reducing screening efficiency and increasing magnetite carry-over. Localised overloading can cause screen blinding or panel damage while underloaded sections do not rinse effectively.
  - Equipment tags: [CSC101, CSC201, CSC102, CSC202, CSC103, CSC203, CFE101, CFE201]
  - Sensor tags: [CFE101-WT01, CFE201-WT01, CSC101-YS01, CSC201-YS01, CSC102-YS01, CSC202-YS01, CSC103-YS01, CSC203-YS01]

- **Heavy or uneven screen loadings across modules** — Uneven distribution of feed between modules indicates hydraulic or feed imbalance. Overloaded modules experience reduced rinsing efficiency and potential panel damage; underloaded modules operate below design, reducing overall circuit efficiency. Detectable by comparing reject screen loadings across modules and against each other during walk-throughs.
  - Equipment tags: [CSC101, CSC201, CSC102, CSC202, CSC103, CSC203, CFE101, CFE201, CPU101, CPU201]
  - Sensor tags: [CFE101-WT01, CFE201-WT01, CSC101-YS01, CSC201-YS01, CSC102-YS01, CSC202-YS01, CSC103-YS01, CSC203-YS01, CCY101-PIT01, CCY201-PIT01]

- **Blocked magnetic separator tailings discharge points** — Blockages prevent recovered magnetite from flowing freely back into the circuit. Magnetite backs up, reduces separator efficiency, and allows medium to bypass recovery — increasing net magnetite loss and potentially starving the circuit of medium volume.
  - Equipment tags: [CMS101, CMS102, CMS201, CMS202, CSU102, CSU202, CSU103, CSU203]
  - Sensor tags: [CSU102-LIT01, CSU202-LIT01, CPU102-DIT01, CPU202-DIT01]

- **Insufficient level in magnetic separator tub** — If the tub level is too low, the drum lifts magnetite from insufficient slurry depth, reducing magnetite capture efficiency. This increases net magnetite losses to the dilute medium and eventually to the tailings stream.
  - Equipment tags: [CMS101, CMS102, CMS201, CMS202, CSU103, CSU203]
  - Sensor tags: [CSU102-LIT01, CSU202-LIT01, CPU102-DIT01, CPU202-DIT01]

- **Magnetic separator drum not turning freely** — A seized, stalled, or slow-running drum fails to lift and discharge magnetite concentrate properly, causing magnetite to accumulate in the tub and carry over to tailings. Loss of drum rotation effectively bypasses magnetic recovery for that separator, sharply increasing magnetite loss rate.
  - Equipment tags: [CMS101, CMS102, CMS201, CMS202]
  - Sensor tags: [CPU102-DIT01, CPU202-DIT01, CSU102-LIT01, CSU202-LIT01]

- **Magnetic separator concentrate not entering correct medium sump** — If concentrate discharge from the magnetic separators is misrouted or overflowing, recovered magnetite does not return to CSU102/CSU202. This disrupts medium inventory and density balance, causing incorrect operating density in the DMC cyclone and consequent yield or ash penalty.
  - Equipment tags: [CMS101, CMS102, CMS201, CMS202, CSU102, CSU202]
  - Sensor tags: [CSU102-LIT01, CSU202-LIT01, CPU102-DIT01, CPU202-DIT01]

- **Density gauge discrepancy between Marcy/lab and online transmitter** — A divergence between the online density transmitter reading and an independent Marcy or laboratory check indicates instrument drift, fouling, or failure. Operating on an incorrect displayed density means the DMC is running at the wrong separation density without the operator knowing, causing systematic misplacement of near-gravity material — a silent yield or ash loss.
  - Equipment tags: [CPU102, CPU202, CCY101, CCY201]
  - Sensor tags: [CPU102-DIT01, CPU202-DIT01, CCY101-PIT01, CCY201-PIT01]

- **Coal present on reject screens — product misplacement to reject** — Visual presence of coal on the reject screen indicates float material is reporting to the DMC cyclone underflow. This is a direct yield loss — recoverable coal is discarded to tailings, reducing R in both the full and yield-based recovery formula.
  - Equipment tags: [CCY101, CCY201, CSC103, CSC203, CPU102, CPU202]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01, CPU102-DIT01, CPU202-DIT01, CSC103-YS01, CSC203-YS01]

- **Reject present on product screens — misplacement of reject to product** — Visible reject material (shale/rock) on the product screen indicates sink material is reporting to the DMC cyclone overflow. This raises product ash (ca), reducing organic efficiency R for the achieved yield and may cause product specification failures.
  - Equipment tags: [CCY101, CCY201, CSC102, CSC202, CPU102, CPU202]
  - Sensor tags: [CCY101-PIT01, CCY201-PIT01, CPU102-DIT01, CPU202-DIT01, CSC102-YS01, CSC202-YS01]

- **Holed centrifuge basket — coal loss to effluent circuit** — A hole or failure in a Coarse Product Centrifuge basket allows sized coal particles to pass through into the effluent stream rather than being retained as dry product, causing coal loss to the dilute medium circuit and reducing saleable yield.
  - Equipment tags: [CCE101, CCE102, CCE201, CCE202]
  - Sensor tags: [CSC102-YS01, CSC202-YS01, CFE101-WT01, CFE201-WT01]

- **Desliming screen inefficiency — fines carry-over degrading DMC medium** — Poor desliming performance allows excess fines and slimes to carry forward into the DMC circuit. Fine clay and slime particles increase medium viscosity, destabilise the cyclone medium, and degrade separation efficiency. They also blind product/reject screens and increase non-magnetic contamination, compounding density control and screen rinsing problems.
  - Equipment tags: [CSC101, CSC201, CPU101, CPU201, CCY101, CCY201]
  - Sensor tags: [CSC101-YS01, CSC201-YS01, CCY101-PIT01, CCY201-PIT01, CPU102-DIT01, CPU202-DIT01]
