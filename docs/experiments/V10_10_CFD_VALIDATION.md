# AeroCharge.EV V10.10 — CFD Validation & Experimental Correlation

## Purpose

V10.10 defines the validation layer between the V10.9 CFD case matrix and the V11 physical prototype.

No CFD result is assumed in this specification. Empty result fields must remain empty until simulation or measurement data exists.

## Core acceptance equation

P_net = P_battery - (F_system - F_baseline) v

where P_battery is useful downstream electrical power, F_system is the aerodynamic force for the harvesting configuration, F_baseline is the baseline vehicle force, and v is vehicle/free-stream speed.

## Required CFD outputs

- Vehicle drag force
- Drag coefficient Cd
- Duct inlet static pressure
- Duct outlet static pressure
- Pressure recovery
- Mass flow rate
- Turbine axial force/thrust
- Turbine torque, when a rotor model is used
- Turbine RPM
- Mechanical turbine power
- Electrical power estimate or measured electrical power
- Incremental external force relative to baseline
- Net power

## Required experimental outputs

- Air/vehicle speed
- Turbine RPM
- Generator RPM
- Generator voltage
- Generator current
- Electrical power
- Gearbox ratio
- Converter efficiency
- Temperature
- Measured thrust/drag or calibrated equivalent
- Test configuration

## Correlation metrics

Absolute error:

Error(%) = 100 |X_test - X_CFD| / |X_test|

Signed error:

Error_signed(%) = 100 (X_CFD - X_test) / X_test

Large disagreement must be investigated rather than hidden.

## Validation sequence

1. Validate the baseline vehicle.
2. Validate the empty duct.
3. Validate the duct + actuator disk.
4. Validate the detailed turbine.
5. Compare the bypass/open state.
6. Compare net power.
7. Only then optimize geometry.

## First CFD reference point

- Speed: 50 km/h
- Free-stream velocity: 13.889 m/s
- Air density: 1.225 kg/m^3
- Turbine diameter: 60 mm for later duct/turbine cases
- Vehicle reference: 500 x 220 x 140 mm
- Baseline frontal area target: 0.10 m^2

## Decision gates

### Gate A — baseline
Baseline CFD must be stable and physically plausible.

### Gate B — duct penalty
The duct-only configuration must quantify the aerodynamic penalty independently of turbine extraction.

### Gate C — turbine extraction
The actuator-disk/detailed-rotor model must quantify extraction force and power.

### Gate D — net-energy test
Use the complete force and electrical-power balance.

### Gate E — physical correlation
Do not claim validated performance until CFD and experimental data are compared.

## Scientific boundary

A positive surrogate-model result is not proof of positive vehicle-level energy benefit.

A CFD result is not proof of physical performance.

A laboratory result is not proof of road-vehicle performance.

AeroCharge.EV should only claim positive net benefit after the relevant aerodynamic and electrical measurements support it.
