# V10 — Coupled Aero-Mechanical-Electrical Screening Model

## Purpose

V10 couples the major subsystems that V9 treated more independently:

**vehicle speed → duct/local flow → turbine operating point → gearbox → generator RPM/efficiency → rectifier/DC-DC/battery → net vehicle energy.**

It also introduces four airflow architectures:

1. **Frontal** — turbine intercepts the reference clean airflow.
2. **Adaptive bypass** — only a controllable fraction of the flow is harvested.
3. **Cooling/ventilation** — turbine is placed in an airflow path assumed to already serve vehicle thermal/ventilation needs.
4. **Wake** — turbine interacts with a simplified wake-associated flow region.

> **Important:** V10 is a screening model, not CFD and not experimental validation. The cooling and wake coupling factors are explicit assumptions that must later be replaced by CFD or measurements.

## Reference parameters

- rho = 1.225 kg/m^3
- prototype mass = 12 kg
- frontal area = 0.10 m^2
- baseline Cd = 0.30
- rolling resistance coefficient = 0.015
- drivetrain efficiency = 0.85
- auxiliary power = 5 W
- turbine diameter = 60 mm
- turbine area = 0.002827 m^2
- gearbox efficiency = 0.90
- rectifier efficiency = 0.95
- converter efficiency = 0.90
- battery charging efficiency = 0.95

### Screening turbine model

Cp is represented as a smooth function of tip-speed ratio:

lambda = omega_t R / v_local

The screening curve peaks near lambda = 4 with Cp around 0.38.

Ct is also represented as a lambda-dependent screening curve.

### Generator model

Generator efficiency is represented by an assumed RPM-dependent curve peaking near 12,000 RPM.

This is **not a measured generator map**.

## Gearbox

G = RPM_g / RPM_t

RPM_g = G RPM_t

T_g = eta_gb T_t / G

The gearbox changes generator operating speed and reflected torque but cannot create energy.

## Electrical chain

Turbine → gearbox → generator → rectifier → DC link → buck-boost MPPT → battery.

The modeled battery-side power is:

P_battery = P_turbine eta_gb eta_generator eta_rect eta_converter eta_charge

## Net metric

The primary V10 metric is:

P_net = P_battery - P_additional_drag

The desired long-term experimental metric remains:

E_net/km

## V10 screening result

The optimization searched:

- speed: 40–415 km/h
- gear ratio: 1:1–6:1
- lambda: 1–8
- bypass fraction: 0–90% for the adaptive-bypass architecture.

### Result

The present assumptions do **not** produce a positive-net configuration.

The frontal architecture remains strongly penalty-dominated.

The adaptive-bypass architecture approaches zero net impact by reducing the harvested fraction toward zero. That is useful because it demonstrates the value of a controller that can disengage harvesting when aerodynamic cost exceeds electrical benefit, but it is not itself a positive-energy result.

The simplified cooling and wake architectures reduce the penalty relative to frontal harvesting, but remain negative under the current assumptions.

## What V10 changes conceptually

V9 asked:

> How much electrical energy can the turbine generate at different EV speeds?

V10 asks:

> At what turbine operating point, gearbox ratio and airflow architecture can the recovered electrical energy justify the incremental vehicle energy cost?

That is a more appropriate research question.

## Critical next step

The assumed architecture coupling must now be replaced with physical data.

### Required CFD/experimental quantities

**Frontal:**
- actual duct drag
- turbine reaction force
- pressure recovery
- local velocity
- mass flow

**Cooling:**
- actual cooling-air mass flow
- baseline thermal airflow requirement
- pressure drop without turbine
- pressure drop with turbine
- incremental vehicle drag

**Wake:**
- wake velocity field
- turbulence
- pressure deficit
- turbine reaction force
- change in vehicle drag

**Generator:**
- measured RPM-voltage-current-power map
- measured efficiency map
- maximum safe RPM

**Gearbox:**
- actual ratio
- mechanical efficiency
- backlash/friction
- maximum RPM

## V10 decision gates

1. Replace assumed Cp(lambda) with measured or manufacturer turbine data.
2. Replace assumed generator efficiency with measured RPM/load data.
3. Replace cooling/wake coupling factors with CFD.
4. Introduce adaptive bypass control.
5. Recalculate E_net/km.
6. Only then select a physical prototype architecture.

## Interpretation

V10 should **not** be interpreted as proof that AeroCharge.EV cannot work.

It establishes a stronger engineering constraint:

**AeroCharge.EV must minimize incremental aerodynamic energy cost while harvesting energy from a flow path whose energy penalty is already low or otherwise unavoidable.**

This makes adaptive bypass, existing thermal/ventilation airflow and pressure-recovery/wake concepts the most important V10 research directions.
