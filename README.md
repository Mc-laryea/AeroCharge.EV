# AeroCharge.EV

A research and development project investigating controlled aerodynamic energy recovery for electric vehicles (EVs).

AeroCharge.EV uses an airflow duct, turbine, gearbox, generator and power electronics/MPPT system to investigate whether useful electrical energy can be recovered without consuming more propulsion energy through added aerodynamic drag than the system recovers.

> AeroCharge.EV is not treated as a perpetual-motion or free-energy system. The central engineering metric is net vehicle energy balance.

## Current system

AIRFLOW → CONTROLLED DUCT/BYPASS → TURBINE → GEARBOX → 3-PHASE GENERATOR → RECTIFIER → DC LINK → INA226 → BUCK-BOOST MPPT → CHARGER/BMS → BATTERY

ESP32 supervises RPM, voltage, current, power, temperature, MPPT and safety.

## Core equations

P_air = 1/2 rho A v^3

P_t = 1/2 rho A v^3 Cp

P_battery = P_t eta_gb eta_g eta_rect eta_conv eta_charge

F_drag = 1/2 rho Cd Af v^2

Delta F_drag = F_AeroCharge - F_baseline

E_net = E_harvested - (E_AeroCharge - E_baseline)

## V1–V9

| Version | Milestone |
|---|---|
| V1 | Concept, energy-balance question and RC platform |
| V2 | Turbine/duct architecture and measurement strategy |
| V3 | Prototype instrumentation and fair energy accounting |
| V4/V4.1 | Fair drive-cycle mathematical model |
| V5 | Large design-space optimization |
| V6 | CFD-ready geometry and case methodology |
| V7 | Virtual wind-tunnel/surrogate speed screening |
| V8/V8.1 | CFD preparation and reference geometry |
| V9 | Gearbox + power electronics + EV speed-regime study |
| V10 | Coupled aero-mechanical-electrical architecture screening |

See docs/history/V1_TO_V9.md for the consolidated research record.

## Reference parameters

- rho = 1.225 kg/m^3
- prototype mass = 12 kg
- frontal area = 0.10 m^2
- baseline Cd = 0.30
- rolling resistance coefficient = 0.015
- drivetrain efficiency = 0.85
- auxiliary power = 5 W
- turbine diameter = 60 mm
- turbine swept area = 0.002827 m^2
- Cp screening value = 0.30
- Ct screening value = 0.30
- gearbox efficiency = 0.90
- generator efficiency = 0.70
- rectifier efficiency = 0.95
- converter efficiency = 0.90
- battery charging efficiency = 0.95

## Current conclusion

V9 shows that, under the present simplified assumptions, a frontal 60 mm turbine does not recover enough battery energy to compensate for its modeled added aerodynamic penalty.

This is a baseline, not a final rejection of the project. The next research direction is controlled/bypass airflow, airflow already required by the EV, pressure-recovery/wake harvesting, measured turbine/generator maps, CFD-derived drag and adaptive energy management.

## Simulation stack

- Python: vehicle/aerodynamic/energy models
- FreeCAD/OpenSCAD: geometry
- OpenFOAM or cloud CFD: airflow/drag/duct investigation
- Wokwi/PlatformIO: ESP32 control and instrumentation
- LTspice/MATLAB/Simulink: power-electronics and battery modeling
- physical RC platform: validation

SimScale was explored during CFD preparation but is currently paused.

## Engineering principle

AeroCharge.EV should be judged by net vehicle energy, not generator wattage alone.