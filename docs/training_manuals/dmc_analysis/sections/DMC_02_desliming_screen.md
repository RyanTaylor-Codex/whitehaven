# DMC Circuit — Section 2: Desliming Screen

## Description

Raw feed mixed as a slurry is presented to the Desliming Screen (CSC101 / CSC201) via the Desliming Screen Feed Box (CBX102 / CBX202). Internally, the feed box assists in desliming by using a 15º, 1.2mm aperture, static sieve. The material discharging from the static sieve undergoes further desliming on the 4.2m x 7.3m multi slope Desliming Screen (CSC101 / CSC201) fitted with 1.4mm wedge wire, with-flow, and polyurethane screen deck.

The Desliming Screen is protected by a Desliming Screen Vibration Sensor (CSC101-YS01 / CSC201-YS01) and a Desliming Screen Blocked Chute Switch (CSC101-BC01 / CSC201-BC01) located on the discharge chute. The vibration sensor has an analogue output indicating the vibration or stroke amplitude in millimetres. This sensor is alarmed at high and low levels except for starting up or stopping. The alarm is masked during the first minute of screen start-up and the last minute of screen shutdown to avoid generating nuisance alarms.

Clarified water from one spray bar and one flood box are used to flush solids through the deck apertures. The Desliming Screen Spray Bar (CSC101-CSY001 / CSC202-CSY001) comprise a row of ten (10) duck foot sprays fed by the Clarified Water Head Tank (CTK009). The Desliming Screen Flood Box (CSC101-CSY003 / CSC201-CSY003) is fed with magnetic separator tailings sitting ahead of the spray bar above the screen deck.

The Fines Area Sump Pump (CSU041) discharges to Desliming Screen Collection Boxes (CBX101 / CBX201) and then flowing onto the Desliming Screens (CSC101 / CSC201). An automatic Desliming Screen Feed Valve 1 (CSC101-FSV01 / CSC201-FSV01) allows the system to remain modular such that by opening or closing these valves the operator can direct Fines Area Sump Pump (CSU041) flow as required. Valves are activated by the 'module feed' commands such that by default the discharge is to all active modules. The operator can over-ride by placing the Fines Area Sump Pump (CSU041) in manual. In manual the operator has complete freedom to open and close one or both of the Desliming Screen Feed Valve 1 (CSC101-FSV01 / CSC201-FSV01) — this enables the operator in the field to change manual valves in the pump line down near the Fine Area Pump so that it then pumps across to the Medium Area Floor Sump (CSU022).

Nominal minus 2.0mm (-2.0mm) solid passes through the screen into the Desliming Screen Underpan (CSC101-CHT002 / CSC201-CHT002) and via pipework onto the Classifying Cyclone Feed Sump Protection Screen (CSV104 / CSV204) gravitating to Classifying Cyclone Feed Sump (CSU104 / CSU204). A Classifying Cyclone Feed Sump Protection Screen Blocked Chute Switch (CSU104-BC01 / CSU204-BC01) detects any build-up of oversize material retained on the screen.

Material larger than nominal 2.0mm passes over the Desliming Screen decks into the DMC Sump Feed Launder (CBX103 / CBX203) where it is mixed with correct medium to form a pulp gravitating into the Wing Tank (DMC Feed Sump) (CSU101 / CSU201). This wing tank feeds the DMC Feed Pump (CPU101 / CPU201) pumping the slurry forward to the coarse circuit for further treatment. Additional correct medium is added to the orifice side of the wing tank in order to maintain constant head conditions.

## Key Interfaces

- Undersize (-2mm) reports to Classifying Cyclone Feed Sump (CSU104 / CSU204) via protection screen (CSV104 / CSV204)
- Oversize (+2mm) joins Correct Medium in the Wing Tank (CSU101 / CSU201) for DMC feed
- Magnetic separator tailings used as flood water via Desliming Screen Flood Box (CSC101-CSY003 / CSC201-CSY003)
- Fines Area Sump Pump (CSU041) returns fines circuit water to desliming screen collection boxes
