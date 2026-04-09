# DMC Circuit — Section 4: Product and Reject Drain and Rinse Screens

## Product Screen

DMC product coal and medium feeds to the Product Screen Feed Box (CBX105 / CBX205) where it is pre-drained over a 3.4m x 1.2m, 15°, 1.2mm aperture, static sieve. The underflow from the sieve is collected and fed to the Correct Medium Splitter Box (CSB110 / CSB210). The partially pre-drained product pulp then feeds onto one (1) 3.6m x 7.3m double deck multi slope Product Screen (CSC102 / CSC202).

- Top deck: modular polylok polyurethane deck panels providing a size cut at 16mm → produces **+16mm Corex product**
- Bottom deck: modular polylok polyurethane panels of 1.2mm aperture (with-flow) → produces **-16mm + 1.2mm w/w clean coal**

Medium drains through the screen into the Product Screen Underpan (CSC102-CHT002 / CSC202-CHT002), split into two sections:
- **First section (drain):** collects correct medium, directing it back to Correct Medium Sump (CSU102 / CSU202) via the Correct Medium Sump Protection Screen (CSV105 / CSV205). Correct Medium Protection Screen Blocked Chute Switch (CSV105-BC01 / CSV205-BC01) detects build-up of oversize material (e.g. from a failed screen panel). If blockage is detected, feed to that module is stopped in a rapid yet controlled manner.
- **Second section (rinse):** collects dilute medium (spray water and magnetite) draining to Dilute Medium Sump Protection Screen (CSV103 / CSV203) and Dilute Medium Sump (CSU103 / CSU203). Dilute Medium Sump Protection Screen Blocked Chute Switch (CSV103-BC01 / CSV203-BC01) detects build-up of oversize material. If blockage is detected, feed to that module is stopped.

Coal drained of correct medium progresses to the rinse section where adhering magnetite is rinsed off by five (5) rows of water sprays directed at dams on the screen. It is at these dams that the coal bed is turned over and the spray water is most effective at rinsing off the magnetite.

### Spray Water — Top Deck
- **Primary spray (dirty water):** magnetic separator overflow spread by eight (8) duck foot sprays via Product Screen Spray Bar 3 (CSC102-CSY003 / CSC202-CSY003)
- **Secondary spray (clarified water):** from Clarified Water Head Tank (CTK009) via Feed Valves (CTK009-FSV01 / CTK009-FSV02), distributed by two rows of duck foot sprays via Product Screen Spray Bars 2 and 1 (CSC102-CSY002, CSC102-CSY001 / CSC202-CSY001)

### Spray Water — Bottom Deck
- Clarified water from CTK009, after passing through inline Water Filters beside the Product Screen, distributed across the bottom screen deck by two rows of sprays fed by clarified water going to Product Screen Spray Bars 2 and 1.

### Instrumentation and Interlocks
The product screen is fitted with:
- **Product Screen Vibration Sensor (CSC102-YS01 / CSC202-YS01):** alarms at high/low levels (operator inspects). High-high or low-low triggers feed shutdown to the module while equipment keeps running. Operator must re-set via Citect.
- **Product Screen Blocked Chute Switch 1 (CSC102-BC01 / CSC202-BC01):** located in the -16mm x 2mm product chute. Activation shuts down module feed.
- **Product Screen Blocked Chute Switch 2 (CSC102-BC02 / CSC202-BC02):** located in the +16mm (Corex) chute. Activation drives Product Screen Splitter Gate (CSC102-ZC01) closed (shutting off feed to Product Bypass Conveyor PCV501) and directs all +16mm coal to Coarse Product Centrifuges (CCE101/CCE102 and CCE201/CCE202).

Wet product coal in the 16 x 2mm fraction reports to horizontal shaft 1400mm diameter Coarse Product Centrifuges (CCE101 / CCE102 and CCE201 / CCE202). Wet product coal in the +16mm fraction may report direct to Product Bypass Conveyor (PCV501) or be diverted to the centrifuge via a splitter door.

## Reject Screen

DMC underflow reject material and medium feeds to the Reject Screen Feed Box (CBX107 / CBX207), feeding the pulp onto one (1) multi slope 2.4m x 6.1m Reject Screen (CSC103 / CSC203) fitted with modular polylok polyurethane deck panels of 1.2mm aperture (with flow). Reject material travels along the screen as medium drains through the screen into the underpan.

The reject drain and rinse screen underflow is collected in two compartments:
- **First underpan compartment:** circulating dense medium drained from the coal, reports to Correct Medium Sump (CSU102 / CSU202) via Correct Medium Sump Protection Screen (CSV105 / CSV205).
- **Second underpan compartment:** spray water and magnetite rinsed off the drained reject gravitates via Dilute Medium Sump Protection Screen (CSV103) to Dilute Medium Sump (CSU103 / CSU203).

### Spray Water — Reject Screen
- **Reject Screen Spray Bar 2 (CSC103-CSY002 / CSC203-CSY002):** one row of magnetic separator overflow water to six (6) spray nozzles. Can be switched from magnetic separator overflow to clarified water if the overflow line is blocked.
- **Reject Screen Spray Bar 1 (CSC103-CSY001 / CSC203-CSY001):** clarified spray water to five (5) spray nozzles. Controlled by Clarified Water Head Tank Feed Valves 1 and 2 (CTK009-FSV01 / CTK009-FSV02) as on/off with module feed.

### Instrumentation and Interlocks
- **Reject Screen Vibration Sensor (CSC103-YS01 / CSC203-YS01):** low and high alarms for operator information (masked at startup/shutdown). High-high and low-low trigger module feed shutdown.
- **Reject Screen Blocked Chute Switch (CSC103-BC01 / CSC203-BC01):** activation shuts down feed to the module.

Coarse reject discharges the reject screen onto Rejects Conveyor (WCV701).

## Critical Operating Note

As there are two separate sections to both product and reject screens, each reporting to different locations, it is critical that no water from the rinse section enters the drain section. It is also important to ensure sprays are kept clear of blockages — insufficient water leads to inadequate magnetite rinsing.
