# AeroCharge.EV

A research and development project investigating controlled aerodynamic energy recovery for electric vehicles (EVs).

AeroCharge.EV uses an airflow duct, turbine, gearbox and generator with power electronics/MPPT to investigate whether useful electrical energy can be recovered without consuming more propulsion energy through added aerodynamic drag than the system recovers.

> AeroCharge.EV is not treated as a perpetual-motion or free-energy system. The central engineering metric is net vehicle energy balance.

## Current system

AIRFLOW → CONTROLLED DUCT/BYPASS → TURBINE → GEARBOX → 3-PHASE GENERATOR → RECTIFIER → DC LINK → INA226 → BUCK-BOOST MPPT → CHARGER/BMS → BATTERY

ESP32 supervises RPM, voltage, current, power, temperature, MPPT and safety.

## Core equations

P_air = 1/2 rho A v^3

P_t = 1/2 rho A v^3 Cp

RPM_g = G RPM_t

P_battery = P_t eta_gb eta_g eta_rect eta_conv eta_charge

F_drag = 1/2 rho Cd Af v^2

Delta F_drag = F_AeroCharge - F_baseline

P_net = P_battery - Delta F_drag v

For turbine characterization, keep the coefficients distinct:

Cp = lambda Cq

Cq = Cp / lambda

Ct = T / (0.5 rho A R v^2)

**Ct is not Cp/lambda.** Ct is the axial/thrust coefficient; Cq is the torque coefficient.

## Version history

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
| V10.1 | Experimental parameter-identification and physical test rig |
| V10.3/V10.3B | Coupled turbine/gearbox/generator operating envelope with RPM constraints |
| V10.4 | Adaptive-bypass controller and harvest-window simulation |
| V10.5 | Controller comparison, energy-per-km and hysteresis screening |

See docs/history/V1_TO_V9.md for the consolidated V1–V9 research record.

## V10.3B current finding

The original 60 mm turbine is promising only in a limited low-to-medium-speed region under the present screening assumptions.

At 50 km/h, the constrained 60 mm case gives approximately:

- lambda ≈ 5.38
- turbine RPM ≈ 23,763 rpm
- gearbox ratio G ≈ 0.45
- generator RPM ≈ 10,693 rpm
- battery-side power ≈ 0.758 W
- break-even aerodynamic coupling k ≈ 0.570
- net power at k=0.5 ≈ +0.093 W

At higher speeds the 60 mm rotor must leave its efficient lambda region to respect the 30,000 RPM turbine limit, and net performance becomes strongly negative.

The V10.3B model therefore supports adaptive bypass rather than forcing continuous turbine operation.

## V10.4 adaptive-bypass finding

The controller harvests only when the predicted net power is positive and bypasses the turbine otherwise.

For the 60 mm turbine:

| Assumed aerodynamic coupling k | Harvest window |
|---:|---:|
| 0.30 | 20–100 km/h |
| 0.40 | 20–85 km/h |
| 0.50 | 20–75 km/h |
| 0.55 | 20–65 km/h |
| 0.57 | 20–60 km/h |
| ≥0.60 | no positive harvesting region |

On the existing 121 s drive cycle, the k=0.50 controller produces approximately 0.00999 Wh harvested, 0.00875 Wh aerodynamic penalty and +0.00123 Wh net under the surrogate model.

These values are **screening results, not experimental claims**. The assumed coupling k must eventually be replaced by measured incremental vehicle drag:

Delta F_drag = F_AeroCharge - F_baseline.

## V10.5 controller result

The established 121 s drive cycle covers approximately 0.9028 km.

At k = 0.50, the V10.5 comparison gives approximately:

- always harvest when feasible: +0.001233 Wh net, +0.001366 Wh/km
- ideal net-positive bypass: +0.001233 Wh net, +0.001366 Wh/km
- simple 10 mW / 2 s hysteresis: +0.001227 Wh net, +0.001359 Wh/km

The difference is small because the current cycle crosses the positive-net boundary smoothly. Real controller thresholds should therefore be based on measured incremental drag and include only enough margin to avoid measurement noise and rapid switching.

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
- gearbox efficiency = 0.90
- generator efficiency is modeled as RPM/load dependent in V10
- rectifier efficiency = 0.95
- converter efficiency = 0.90
- battery charging efficiency = 0.95

## Current research direction

The immediate objective is not maximum generator wattage. It is to determine whether an airflow architecture can produce useful energy with sufficiently low incremental vehicle drag.

The next validation priorities are:

1. measured Cp(lambda) and Ct(lambda)
2. measured gearbox efficiency
3. measured generator efficiency map
4. measured duct/turbine incremental drag
5. adaptive-bypass thresholds based on measured data
6. complete RC-vehicle energy-per-distance comparison

SimScale was explored during CFD preparation but is currently paused.

## Engineering principle

AeroCharge.EV should be judged by net vehicle energy, not generator wattage alone.


## V10.3B–V10.5 figures and data

Graph sources are stored as lightweight SVG figures under `docs/figures/`. The corresponding CSV results are stored under `experiments/data_templates/`.

### Figures

- `docs/figures/V10_3B_60mm_net_power.svg`
- `docs/figures/V10_3B_60mm_rpm.svg`
- `docs/figures/V10_3B_best_net_power.svg`
- `docs/figures/V10_3B_selected_diameter.svg`
- `docs/figures/V10_3B_size_frontier_50kmh.svg`
- `docs/figures/V10_4_adaptive_bypass.svg`
- `docs/figures/V10_4_harvest_window.svg`
- `docs/figures/V10_5_controller_comparison.svg`

### Data

V10.3B–V10.5 CSV outputs include the 60 mm speed envelope, constrained operating-point summaries, break-even-k screening, the 50 km/h turbine-size frontier, adaptive-bypass windows, the V10.4 controller trace, drive-cycle totals, controller comparison, and hysteresis screening.

The very large intermediate V10.3B constrained grid (~193 MB) is intentionally not committed as a monolithic CSV. The selected operating-point and frontier CSVs preserve the engineering results needed for review while keeping the repository practical.

All V10.3B–V10.5 figures and CSVs remain **screening outputs, not experimental measurements**. The final model must replace assumed aerodynamic coupling with measured incremental drag and measured turbine/generator maps.
