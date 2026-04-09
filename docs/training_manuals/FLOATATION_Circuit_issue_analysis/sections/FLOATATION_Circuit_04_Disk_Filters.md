# Disk Filters

## Filter Feed and Bath Level Control

As previously mentioned, the mass feed rate to the Disc Filters is controlled to an operator selected setpoint and modified over time by the density control loop so as to meet the expectation of a slowly varying solids feed rate into the Coal Thickener (CTH002). As the mass feed rate to the Disc Filters falls with all other operating parameters remaining constant, the Disc Filter bath level also drops. The level in the filter baths is monitored by Disc Filter Level Transmitters (CFI001-LIT01/CFI002-LIT02). As the bath level falls, the rotational speed of the filters decreases via the Disc Filter Level Controller (CFI001-LIC01/CFI002-LIC01) acting on Disc Filter Speed Controller (CFI001-SIC01/CFI002-SIC01). Conversely, if the mass feed rate to the Disc Filter rises with all other parameters remaining constant, the Disc Filter bath level also rises. As the bath level rises, the rotational speed of the filters will increase.

## Flocculant Dosing to Filter Bath

The filter slurry is dosed with flocculant using the Anionic Flocculant Pump (CPU045). This reagent addition becomes particularly important if a significant amount of ultrafine material is present. It assists filtration due to the more open structure of the filter cake bed during the form zone on the filters. Whilst flocculant addition may be omitted (especially where the fines are found to filter easily without flocculant addition), a small amount of anionic flocculant still assists in slowing the blockage of filter cloth pores by the migration of ultra-fines through the filter cake. The speed of the Anionic Flocculant Pump (CPU045) is set by the CPP Control Room Operator, usually 30% speed; over-flocculated slurry traps more moisture in the filter cake leading to elevated product moisture.

## Filter Disc Segments and Cake Formation

As the feed gravitates from the Filter Feed Box (CSB010), it enters a four-way manifold immediately adjacent to the filter bath. The four-way manifold directs slurry to each bath compartment below the liquid surface. The rotation of the discs in the bath agitates the solids preventing any solids settling. As the separate bath compartments are designed with walls terminating below the liquid level, the level in each compartment is equalized; ensuring the even build-up of solids occurs on all segments of all discs.

As each disc segment (30 per disc, 120 in total) enters its bath compartment, the slurry is drawn under vacuum onto the filter cloth covering each of the separate segments. As that segment continues its sweep through the bath, more solids are deposited as liquid is drawn through the filter and deposited inside the Disc Filter Filtrate Receiver (CFR001/CFR002). On leaving the bath, vacuum continues to be applied drawing a portion of the remaining liquids within the cake through. The filtration step attains maximum moisture removal just before the cake discharges as air is drawn through the solids. Cake discharges on the downwards sweep of the segment by a sudden blast of air from the Disc Filter Snap Blow Tank (CFR003/CFR004), released via Disc Filter Snap Blow Feed Valves (CFI001-FSV07/CFI002-FSV07). The blast of air flexes the filter bags and blows the cake off, allowing it to fall into the Disc Filter Product Chute (CFI001-CHT01/CFI002-CHT01) onto the Product Conveyor (PCV401).

## Filtrate Receiver and Seal Sump

Filtrate entering the Disc Filter Filtrate Receiver (CFR001/CFR002) gravitates to a Disc Filter Seal Sump (CSU011) via barometric legs comprising 300NB pipe terminating 250 mm above the seal tank floor.

From the Disc Filter Seal Sump (CSU011), the slurry is pumped to the Coal Thickener Deaeration Tank (CTK002) via one of two Disc Filter Filtrate Pumps (CPU026/CPU027). The Disc Filter Seal Sump (CSU011) is common to both filters with two internal compartments. The barometric legs from each Disc Filter Filtrate Receiver enter a compartment (the seal leg compartment) separated from the discharge (pump side) via a 1 m high internal weir spanning the diameter of the tank.

The seal leg compartment remains full ensuring a seal on the barometric legs. It is sized for the worst case condition of a two Disc Filter simultaneous start, such that as the vacuum applied to the Disc Filter Filtrate Receiver draws liquid from the full compartment, the barometric leg fully forms well before the compartment liquid level falls to the bottom edge of the barometric leg. The level in the Seal Sump, on the pump side of the partition, is measured and alarmed by Disc Filter Seal Sump Level Controller (CSU011-LIC01). The level in Disc Filter Seal Sump (CSU011) must be above 1 m to allow either of the Disc Filters (CFI001/CFI002) to start up.

If the level falls below 1 m, water adds via Disc Filter Seal Sump Feed Valve (CSU011-FSV01). When operating, the Disc Filter Seal Sump (CSU011) level is controlled to an operator adjusted setpoint by speed adjustment of the Disc Filter Filtrate Pumps (CPU026/CPU027). Typically, the setpoint level lies within the range 1 m to 1.5 m (50–75%). It is not recommended the level be set higher than approximately 90% as when the two Disc Filters are shutdown simultaneously, the Disc Filter Seal Sump (CSU011) overflows.

Normally, the Disc Filter Seal Sump Level Controller (CSU011-LIC01) drives Disc Filter Filtrate Pump 1 (CPU026) if Disc Filter 1 (CFI001) is operating and Disc Filter Filtrate Pump 2 (CPU027) if Disc Filter 2 (CFI002) is operating.

If both Disc Filters are operating, the control output of the Disc Filter Seal Sump Level Controller (CSU011-LIC01) directs to both Disc Filter Filtrate Pumps (CPU026/CPU027), such that they both operate at the same speed. The operator can deselect a pump (e.g. for maintenance) and under these circumstances, the selected pump is controlled by the Disc Filter Seal Sump Level Controller (CSU011-LIC01) to maintain level.

If the level drops to a low level (e.g. <30%) with two pumps running, one of the pumps (the pump with the highest run hours) turns off. If the level continues to fall to the low-low level, the remaining pump shuts down. The control system adds clarified water to the Disc Filter Seal Sump (CSU011) via the Disc Filter Feed Valve (CSU011-FSV01) ensuring sufficient water is available (at all times) to provide a barometric leg for both filters (allow 3 m³).

## Vacuum Pump System

The vacuum is generated by the operation of Disc Filter Vacuum Pumps (CVP001 and CVP002). These are liquid ring vacuum pumps pulling a -70 kPa gauge vacuum in the receiver. A pressure gauge displaying local indication only of the vacuum pressure has a digital alarm trip point which is triggered by low vacuum. The low vacuum alarm is masked at startup (for the first one minute of operation) and shutdown of the vacuum pumps. Flow switches monitoring the flow of water to the vacuum pumps are overviewed via Citect and alarms raised and trip the vacuum pump when low/no flow is detected (except at startup and shutdown).

## Cooling Water System for Vacuum Pumps

Water for the liquid ring vacuum pumps is provided by a Cooling Water Head Tank (CTK005). The level is monitored by Cooling Water Head Tank Level Controller (CTK005-LIC01) and water added via the Cooling Water Head Tank Level Control Valve (CTK005-LCV01) as the level falls below 85% until the level is restored to 100%.

When the level has fallen to or below 85% for more than 15 seconds, a signal is sent to the Cooling Water Head Tank Level Control Valve (CTK005-LCV01) to restore level. When the level in the Cooling Water Head Tank (CTK005) reaches 95%, the Cooling Water Head Tank Level Control Valve (CTK005-LCV01) opens to 25%. When the Cooling Water Head Tank (CTK005) level is 100%, the Cooling Water Head Tank Level Control Valve (CTK005-LCV01) closes. The Cooling Water Head Tank (CTK005) normally runs full with a constant recycle provided by the Cooling Water Pump (CPU023) drawing from the Cooling Water Sump (CSU008). As a standard sump pump, it runs on a full-time basis.

A level switch on the Cooling Water Pump Level Sensor (CPU023-LSH01) has two triggers:
- At 95%: a high alarm is triggered and the Cooling Water Head Tank Level Control Valve (CTK005-LCV01) driven closed. When the high alarm is not triggered, the Cooling Water Head Tank Level Control Valve (CTK005-LCV01) releases to normal level control.
- At 50%: a low alarm is triggered and the Cooling Water Head Tank Level Control Valve (CTK005-LCV01) opens until the level in the Cooling Water Sump (CSU008) is restored to its 95% level.

Water is lost from the system as:
- Moisture in the air discharged from the Disc Filter Vacuum Pumps
- Water discharged from the separator on the discharge of each Disc Filter Vacuum Pump (CVP001/CVP002) to the Disc Filter Seal Sump (CSU011)
- Purge or bleed water from the system (designed to ensure that the water temperature remains low enough to allow for the proper operation of the vacuum pump)

## Snap Blow Air System

The snap blow air system is driven by Disc Filter Air Blowers (CFA001/CFA002) delivering air to their respective Disc Filter Snap Blow Tanks (CFR003/CFR004) at 50 kPa. A local pressure gauge displays the pressure and provides a digital signal only at a low pressure condition (i.e. insufficient snap blow air pressure). As with the vacuum system, these alarms are masked during startup and shutdown.

## Filter Bath Dump and Sluice

When shutting down a Disc Filter, the dump valves open; emptying the bath of all slurry. For Disc Filter 1 (CFI001): Disc Filter Dump Valves (CFI001-FCV01/CFI001-FCV02/CFI001-FCV03/CFI001-FCV04). For Disc Filter 2 (CFI002): Disc Filter Dump Valves (CFI002-FCV01/CFI002-FCV02/CFI002-FCV03/CFI002-FCV04). By dumping, potential damage is prevented to the discs by bending if bogged in solids settling to the bottom of the bath. While these valves remain open, water is added via Disc Filter Feed Valve 6 (CFI001-FSV06/CFI002-FSV06) for 60 seconds to sluice solids from the filter bath.
