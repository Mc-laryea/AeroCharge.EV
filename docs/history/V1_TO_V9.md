# AeroCharge.EV — Development History V1 to V10

## V1 — Concept and research question

AeroCharge.EV began as an EV aerodynamic energy-harvesting concept using airflow channels integrated into vehicle bodywork, a micro turbine/generator, power electronics and ESP32 monitoring.

The central question was defined as net energy balance rather than free energy:

P_net = P_electrical - P_additional_drag

The first practical platform was a small RC vehicle because full EV hardware was not available.

## V2 — Prototype architecture

The project separated the mechanical, electrical and measurement systems. Initial architecture: airflow → turbine → generator → rectifier → converter → load/battery.

## V3 — Measurement and fair comparison

The project established that generator output alone is insufficient. Tests must compare baseline, duct-only and duct-plus-turbine configurations using the same vehicle and operating conditions.

## V4/V4.1 — Drive-cycle model

Reference drive cycle: 0→50 km/h over 20 s; 50 km/h cruise to 50 s; 50→20 km/h to 80 s; 20→0 km/h to 100 s; stop to 121 s.

Reference parameters included rho 1.225 kg/m^3, mass 12 kg, Af 0.10 m^2, Cd 0.30, Crr 0.015, drivetrain efficiency 0.85, auxiliary power 5 W, regen efficiency 0.65, turbine diameter 60 mm, Cp 0.30, Ct 0.30, generator efficiency 0.70 and electronics efficiency 0.90.

V4.1: baseline battery energy 1.498 Wh; AeroCharge 1.514 Wh; harvested 0.0116 Wh; baseline regen 0.0217 Wh; AeroCharge regen 0.0209 Wh; difference +0.0166 Wh.

## V5 — Design-space optimization

Sweeps covered turbine diameter 20–120 mm, induction factor 0.05–0.45, velocity ratio 0.80–1.40, duct loss 0–0.30 and conversion assumptions.

Actuator-disk screening used Ct = 4a(1-a) and Cp = 4a(1-a)^2.

No positive battery-energy benefit was found. The closest candidate was about a 20 mm turbine with very low extraction and zero modeled duct loss, still slightly worse than baseline.

Conclusion: arbitrary Cp/Ct tuning was no longer enough; real airflow physics was required.

## V6 — CFD specification

Reference vehicle: 500 × 220 × 140 mm; target frontal area about 0.10 m^2. Duct: 80 mm inlet, 60 mm turbine, 90 mm outlet, straight section about 160 mm, diffuser about 70 mm at about 7 degrees.

Cases: A baseline; B empty duct; C actuator disk; D detailed turbine; E bypass/control.

Target speeds: 10, 20, 30, 40, 50, 70 and 100 km/h.

## V7 — Surrogate model

V7 was explicitly a mathematical surrogate, not CFD.

Baseline energy: 1.452095 Wh. Best AeroCharge energy: 1.453473 Wh. Difference: +0.001378 Wh.

Best candidate: D 20 mm, a 0.05, kv 0.80, duct loss 0. Instantaneous net remained negative at every tested speed.

## V8/V8.1 — CFD preparation

Reference areas: 60 mm turbine 0.002827 m^2; 80 mm inlet 0.005027 m^2; 90 mm outlet 0.006362 m^2.

First detailed CFD target: baseline at 50 km/h = 13.889 m/s.

Mesh refinement should focus on leading edges, wheels, duct lip, contraction, turbine plane, diffuser, outlet and wake.

No CFD result is claimed from V8/V8.1.

SimScale was explored with incompressible k-omega SST, steady SIMPLE, velocity inlet, pressure outlet, no-slip vehicle, moving ground and slip top/sides. Material/flow-region/result-control issues made the setup cumbersome, so the work is paused.

## V9 — EV speed regimes, gearbox and power electronics

V9 added the gearbox explicitly:

G = RPM_g / RPM_t

RPM_g = G RPM_t

T_g = eta_gb T_t / G

Power chain: turbine → gearbox → generator → 3-phase rectifier → DC link → INA226 → buck-boost MPPT → charger/BMS → battery.

The first electrical validation uses an electronic load rather than direct battery charging.

### V9 speed study

Speed regimes from the supplied reference were treated as operating ranges while keeping the current 12 kg prototype parameters fixed.

Neighborhood: 40–56 km/h. Affordable/Commuter: 130–150 km/h. Standard Consumer: 145–200 km/h. Premium/Performance: 210–260 km/h. Hypercar/Supercar: 322–415 km/h.

At 50 km/h: harvested 0.641 W; penalty 1.801 W; net -1.160 W; harvest/penalty 35.6%.

At category high speeds, normalized 100-km results were: Neighborhood 56 km/h: 1.6 Wh harvested, 4.5 Wh penalty, -2.9 Wh net. Affordable 150 km/h: 11.5 Wh, 32.4 Wh, -20.9 Wh. Standard 200 km/h: 20.5 Wh, 57.6 Wh, -37.1 Wh. Premium 260 km/h: 34.7 Wh, 97.4 Wh, -62.7 Wh. Hypercar 415 km/h: 88.3 Wh, 248.2 Wh, -159.9 Wh.

These are normalized model results, not actual energy consumption figures for the named EV examples.

### Current interpretation

The present frontal-extraction model is penalty-dominated. The next research step is not simply increasing turbine size or speed. It is redesigning the airflow architecture using controlled bypass, already-required EV airflow, pressure recovery/wake concepts and CFD/physical measurements.

## V10 — Coupled aero-mechanical-electrical screening

V10 couples local airflow, turbine tip-speed ratio, gearbox ratio, generator RPM/efficiency, electrical conversion and incremental aerodynamic penalty.

Four architectures were screened: frontal harvesting, adaptive bypass, existing cooling/ventilation airflow, and a simplified wake-associated concept.

The model optimized gear ratio from 1:1 to 6:1 and turbine tip-speed ratio from 1 to 8; bypass fraction was optimized from 0% to 90% for the bypass architecture.

No positive-net configuration was produced under the current assumptions.

The frontal architecture remained strongly penalty-dominated. Adaptive bypass approached zero net impact by reducing harvesting, demonstrating why an EV implementation needs a control strategy that can disengage harvesting when its aerodynamic cost is not justified.

Cooling and wake architectures reduced the penalty compared with frontal harvesting but remained negative under the current simplified coupling assumptions.

V10 therefore changes the research direction from simply maximizing turbine power to minimizing incremental vehicle energy cost while recovering energy from low-penalty or already-required airflow.

The cooling and wake coupling factors, Cp(lambda), Ct(lambda), and generator efficiency map are screening assumptions and must be replaced by CFD, manufacturer data or measurements before any physical conclusion is made.
