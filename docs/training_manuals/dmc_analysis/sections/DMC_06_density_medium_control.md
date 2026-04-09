# DMC Circuit — Section 6: Correct Medium and Density Control

## Correct Medium Circulation

Correct medium is circulated via the Correct Medium Pump (CPU102 / CPU202) to the Correct Medium Distributor (CSB101 / CSB201). The Distributor has three (3) outlets:

1. One outlet directs medium for direct mixing with oversize from the Desliming Screen into the Dense Medium Cyclone Sump Feed Box (CBX103 / CBX203).
2. Another directs medium to the wing tank orifice compartment to maintain constant level and an overflow back to the Correct Medium Sump (CSU102 / CSU202).
3. The third outlet acts as an overflow, directing any flow not required by the wing tank or the oversize launder of the Deslime Screen back to the Correct Medium Sump (CSU102 / CSU202).

The overflow provides an indication of Correct Medium Pump (CPU102 / CPU202) wear. Levels are set by a weir gate system using slide gates within the Correct Medium Distributor (CSB101 / CSB201). Correct Medium Distributor Level Transmitter (CSB101-LT01 / CSB201-LT01) indicates correct medium is at the overflow level within the Distributor — this is recommended as a guide for pump wear.

## Operation of CM Distributor Weir Bars

| Problem | Solution |
|---------|---------|
| The DMC feed pump is cavitating (air is getting in so requires more medium) | Lift the weir going to the correct medium sump and drop the weir going to the deslime screen; this will increase flow to the wing tank via the sluice at the end of the deslime screen. |
| Too much correct medium flow going to the wing tank (coal will report to the tell-tale screen on the wing tank overflow on top of the correct medium sump) | Lift the weir going to the deslime screen and drop the weir going to the correct medium sump. |

The correct operation of the weir bars ensures the raw feed discharging from the end of the desliming screen doesn't find its way back through the 350mm orifice plate to the clean side of the wing tank and then onto the oversize protection on top of the correct medium sump. Ideally correct medium must flow from the clean side to the coal side of the wing tank under all operating scenarios.

### Wing Tank at High Feed Rate (900 tph per module)

At 900 tph feed rate per module, more medium flows to the clean side, pushing coal and rocks to the bottom of the wing tank. Wing tank level is adequate, DMC pressure stable at 9.5D and wing tank overflows smoothly to CM sump (with clean block chute).

### Wing Tank at Reduced Feed Rate (700 tph per module)

Due to wet feed or feed types containing high levels of clay, the raw coal reclaimer cannot achieve full reclaim rate so the rate is reduced to 700 tph. At 700 tph, less coal and rocks report to the coal side of the wing tank. This reduces the wing tank level — the DMC pump speed goes to 100% and the DMC pressure becomes erratic as the pump sucks in air (cavitating). The wing tank no longer overflows to the correct medium sump. DMC performance is impaired.

**Corrective actions:**
1. Lower clean side gate to increase level on wing tank.
2. If still insufficient level, lower deslime screen chute gate to increase level on wing tank by adding more medium to the coal side (caution: this could cause regurgitation problems).
3. If still insufficient, raise correct medium gate.

### Regurgitation in the Wing Tank

Pressure is stable at 9.5D but more medium reports to the clean side pushing coal up and through the orifice plate to the clean side. Evident by erratic overflow back to the CM sump ultimately triggering the CM block chute alarm.

**Corrective actions:**
1. Lower clean side gate to force more medium into the clean side to push the coal and rocks down to the coal side.
2. Raise coal side gate to reduce amount of medium going into the coal side.

## Density Measurement and Control

The density of the correct medium is monitored at the discharge of the pump with the Correct Medium Sump Density Transmitter (CPU102-DIT01 / CPU202-DIT01). If the density is too great, the Correct Medium Density Controller (CPU102-DIC01 / CPU202-DIC01) opens the Correct Medium Pump Flow Control Valve 1 (CPU102-FCV01 / CPU202-FCV01) to lower the density to set point via an injection of Clarified Water.

**Density control problems:** Due to operability issues associated with the automatic water addition valve for the Correct Medium Sumps, manual butterfly valves are used to assist with density control. If these manual valves are not set in the correct position, water addition will fluctuate causing the density to also fluctuate. Make small adjustments to the manual valve while monitoring the automatic valve operation and density to determine if it stabilises. Only adjust the outer manual valve.

## Correct Medium Splitter Box

Product coal and medium feeds to the Product Screen Feed Box (CBX105 / CBX205) where it is pre-drained over a 15°, 1.2mm aperture static sieve. The underflow from the sieve is collected and fed to the Correct Medium Splitter Box (CSB110 / CSB210).

The Correct Medium Splitter Box Limit Switches (CSB110-ZSC01 / CSB210-ZSC01) may be controlled automatically or manually.

- **Automatic:** the bleed splitter is controlled to maintain Correct Medium Pump Flow Control Valve 1 (CPU102-FCV01 / CPU202-FCV01) within its operating band (nominally 15% to 30% open).
- **Manual:** the operator selects the position of the splitter.

The splitter bleeds medium to either the correct medium or dilute medium sump and is critical in controlling and stabilising density:
- To **increase** medium density: direct splitter valve to bleed more to the Dilute Medium Sump (CSU103 / CSU203).
- To **decrease** medium density: direct splitter valve to return more medium back to the Correct Medium Sump (CSU102 / CSU202).

## Magnetite Addition

Magnetite is delivered in approximately 60 tonne lots to the Magnetite Addition Sump (CSU007). Magnetite is mixed with a water cannon and pumped using the Magnetite Addition Pump (CPU039) to the Magnetite Addition Distribution Box (CSB002), then to the Magnetite Addition Distribution Box Splitter (CSB002-ZIC01) where flow is diverted to one of three destinations:

- Back to Magnetite Addition Sump (CSU007) while density is being built up.
- To Module 1 Correct Medium Sump (CSU102) — screened for oversize via Correct Medium Sump Protection Screen (CSV105).
- To Module 2 Correct Medium Sump (CSU202) — screened for oversize via Correct Medium Sump Protection Screen (CSV205).

When density achieves set point (gauged locally by the operator), the flow is directed by operator selection of the Magnetite Addition Distribution Box Splitter (CSB002-ZIC01) via Citect to either module's Correct Medium Sump.

## Density Gauge

A density gauge is used to measure the density of the feed medium to the dense medium cyclone and is located on the correct medium pump discharge line.

**Measuring Principle:** The radiation emitted by a gamma source is attenuated as it passes through matter. This absorption is an exponential function of measuring distance and density. With the measuring path constant, the attenuation of radiation is an indication of the medium density. A sensitive detector (scintillation counter) measures the residual radiation and supplies a digital signal dependent on radiation intensity. Drift compensation incorporated in the scintillation counter compensates for the effects of temperature variation and component aging, resulting in high long-term stability of +0.1% relative to the gamma radiation intensity.
