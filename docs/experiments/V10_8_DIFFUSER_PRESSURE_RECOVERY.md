# AeroCharge.EV V10.8 — Diffuser/Pressure-Recovery Feasibility Map

## Purpose
V10.8 converts the V10.7 system-level thrust-relief target into a transparent one-dimensional diffuser screening model.

It does **not** claim that a real vehicle duct achieves the predicted recovery. CFD or physical testing is still required.

## Reference point
60 mm turbine, 50 km/h, induction factor a = 0.02, lambda = 1.0, generator matched to 11,000 rpm.

- Cp = 0.076832
- Ct = 0.078400
- Turbine RPM = 3183.1
- Gear ratio G = 3.4550
- Turbine mechanical power = 0.3040 W
- Battery-side power after assumed conversion chain = 0.2130 W
- Turbine thrust = 0.3645 N

V10.7 requires an effective system-level thrust relief of **41.25%** for break-even at this reference point.

## 1-D diffuser model
For outlet/turbine area ratio AR = A_out / A_t:

Cpr_ideal = 1 - 1/AR^2

and an assumed diffuser effectiveness eta_diff gives:

Cpr = eta_diff * Cpr_ideal

The corresponding pressure-recovery force is only treated as an **upper-bound screening quantity**.

The implied force-relief fraction is:

R_upper = eta_diff * (AR - 1/AR) / Ct

capped at 100%.

## Critical result
The required diffuser efficiency is approximately:

eta_diff_required = R_required * Ct / (AR - 1/AR)

At AR = 1.50, the simplified screening target is about 0.0388 diffuser efficiency. At AR = 2.00 it is about 0.0216.

These are **screening thresholds**, not measured efficiencies.

## Engineering interpretation
A positive result in the upper-bound screen is **not** a positive vehicle-energy result.

The real acceptance test remains:

P_battery > F_external_incremental * v

where F_external_incremental is measured or obtained from CFD with the complete vehicle/duct/turbine geometry.

## Next step
V10.9 should build the CFD-ready duct matrix around the promising area-ratio region, including baseline body, duct-only, actuator-disk, detailed-rotor, diffuser-angle, area-ratio, external-drag, pressure-recovery, mass-flow, turbine RPM/torque and electrical-power cases.

No V10.8 result should be presented as experimentally validated.