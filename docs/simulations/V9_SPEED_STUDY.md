# V9 EV Speed-Regime Simulation

## Purpose

Evaluate the current AeroCharge.EV model over the EV speed regimes supplied by the project team.

This is a normalized study: the current 12 kg prototype vehicle parameters are held fixed while speed varies. It is not a simulation of the actual mass, Cd or battery consumption of each named production EV.

## Speed regimes

| Category | Range |
|---|---|
| Hypercars/Supercars | 322–415 km/h |
| Premium/Performance | 210–260 km/h |
| Standard Consumer | 145–200 km/h |
| Affordable/Commuter | 130–150 km/h |
| Neighborhood EVs | 40–56 km/h |

## Model

F_drag = 1/2 rho Cd Af v^2

P_base = [(F_drag + Crr m g)v + P_aux] / eta_drive

F_add = 1/2 rho Ct At v^2 (1 + L_d)

P_penalty = F_add v / eta_drive

P_air = 1/2 rho At (kv v)^3

P_harvest = P_air Cp eta_gb eta_g eta_rect eta_conv eta_charge (1-L_d)

P_net = P_harvest - P_penalty

## Current parameters

rho 1.225 kg/m^3; mass 12 kg; Af 0.10 m^2; Cd 0.30; Crr 0.015; eta_drive 0.85; Paux 5 W; D 0.060 m; Cp 0.30; Ct 0.30; eta_gb 0.90; eta_gen 0.70; eta_rect 0.95; eta_elec 0.90; eta_charge 0.95; duct loss 0.10; kv 1.0.

## Key results

50 km/h: baseline battery power about 92.65 W; AeroCharge penalty about 1.80 W; harvested battery power about 0.64 W; net about -1.16 W.

415 km/h: baseline battery power about 33.36 kW; AeroCharge penalty about 1.03 kW; harvested battery power about 0.37 kW; net about -0.66 kW.

## High-speed category comparison

| Category | Speed | Harvested Wh/100 km | Penalty Wh/100 km | Net Wh/100 km |
|---|---:|---:|---:|---:|
| Neighborhood | 56 | 1.6 | 4.5 | -2.9 |
| Affordable | 150 | 11.5 | 32.4 | -20.9 |
| Standard | 200 | 20.5 | 57.6 | -37.1 |
| Premium | 260 | 34.7 | 97.4 | -62.7 |
| Hypercar | 415 | 88.3 | 248.2 | -159.9 |

## Break-even sensitivity

With the current efficiency chain, even with zero duct-loss factor, the simple model requires approximately Cp/Ct >= 2.30 for battery-level break-even.

With Ct = 0.30 and a 10% duct-loss factor, the corresponding required Cp is approximately 0.843.

These values are model-specific and indicate that the current simplified frontal-extraction architecture is penalty-dominated.

## Required next validation

Use baseline CFD, empty-duct CFD, turbine/actuator-disk CFD, measured turbine RPM, measured generator RPM-voltage-power curves, measured converter efficiency and vehicle energy measurements.
## Figures

### Power versus vehicle speed

![V9 power versus speed](../../results/figures/AeroChargeEV_V9_power_vs_speed.svg)

### Energy impact per 100 km

![V9 energy impact](../../results/figures/AeroChargeEV_V9_energy_100km.svg)

### Cp/Ct break-even sensitivity

![V9 Cp/Ct sensitivity](../../results/figures/AeroChargeEV_V9_Cp_Ct_sensitivity.svg)

## Earlier model figure

![V7 best instantaneous net power](../../results/figures/AeroChargeEV_V7_best_net_by_speed.svg)
