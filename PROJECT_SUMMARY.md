# AeroCharge.EV — Project Summary

## Purpose

AeroCharge.EV investigates aerodynamic energy recovery for electric vehicles using controlled airflow, a turbine, mechanical gearing, an electrical generator, rectification, MPPT power electronics and vehicle-level energy management.

The system is intended to recover useful electrical energy only where the recovered energy can justify the aerodynamic/mechanical penalty.

## Reference architecture

Airflow → controlled duct/bypass → turbine → gearbox → generator → rectifier → DC link → INA226 → buck-boost MPPT → charger/BMS → battery.

ESP32 supervises measurement, MPPT, protection and logging.

## Reference parameters

- Air density: 1.225 kg/m^3
- Prototype mass: 12 kg
- Frontal area: 0.10 m^2
- Baseline Cd: 0.30
- Rolling resistance coefficient: 0.015
- Drivetrain efficiency: 0.85
- Auxiliary power: 5 W
- Turbine diameter: 0.060 m
- Turbine area: 0.002827 m^2
- Cp: 0.30 screening value
- Ct: 0.30 screening value
- Gearbox efficiency: 0.90
- Generator efficiency: 0.70
- Rectifier efficiency: 0.95
- Converter efficiency: 0.90
- Battery charging efficiency: 0.95
- V9 duct-loss factor: 0.10
- V9 velocity ratio: 1.0

## Gearbox

G = RPM_g / RPM_t

RPM_g = G RPM_t

T_g = eta_gb T_t / G

The gearbox trades turbine torque for generator speed and introduces losses; it does not create energy.

## MPPT

Initial method: Perturb and Observe.

P_k = V_k I_k

The controller perturbs converter operating point, observes the power response and reverses perturbation when power decreases.

Future method: tip-speed-ratio control:

lambda = omega_t R / v

using an experimentally or CFD-derived optimum lambda.

## Instrumentation

Measure turbine RPM, generator RPM, wheel RPM/vehicle speed, generator voltage/current/power, battery voltage/current/power, converter efficiency, temperature, time and test configuration.

INA226 devices are used for voltage/current/power measurement.

## Validation philosophy

Three configurations are essential: baseline vehicle; vehicle + empty duct; vehicle + duct + loaded turbine.

## V9 result

At 50 km/h: harvested battery power about 0.641 W; additional battery penalty about 1.801 W; net battery benefit about -1.160 W; harvest/penalty about 35.6%.

At 415 km/h: harvested battery power about 366.6 W; additional battery penalty about 1.03 kW; net about -663.4 W.

## Current direction

The project should move from arbitrary parameter tuning toward physical airflow architecture: adaptive bypass, cooling/ventilation airflow recovery, pressure-recovery/wake concepts, measured turbine/generator maps and CFD-derived incremental drag.