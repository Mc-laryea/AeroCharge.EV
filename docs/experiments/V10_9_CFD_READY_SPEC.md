# AeroCharge.EV V10.9 — CFD-Ready Duct Matrix

## Objective
V10.9 converts the V10.8 analytical threshold into a geometry matrix that can be tested with CFD or a controlled physical wind-tunnel/drag rig.

This stage is **CFD-ready**, not a CFD result.

## Fixed reference vehicle
- 500 mm long
- 220 mm wide
- 140 mm high
- frontal area target: 0.10 m²
- air density: 1.225 kg/m³

## Turbine
- diameter: 60 mm
- actuator-disk representation for the first CFD pass
- detailed rotor should only be introduced after the baseline/actuator-disk solution is converged

## Existing reference geometry
The matrix retains the project's established 80 mm inlet / 60 mm turbine / 90 mm outlet concept, while expanding it around nearby dimensions to identify sensitivity.

## Required CFD cases
1. Baseline vehicle — no duct
2. Duct only — no turbine
3. Duct + actuator disk
4. Duct + detailed rotor
5. Bypass/open state if an adaptive architecture is tested

## Required outputs
For every converged case record:
- vehicle drag force
- drag coefficient
- inlet static pressure
- outlet static pressure
- pressure recovery coefficient
- mass flow rate
- turbine pressure drop
- turbine thrust/axial force
- turbine torque
- turbine RPM
- extracted mechanical power
- electrical power estimate
- incremental external drag versus baseline
- net power

## Acceptance equation
P_net = P_battery - F_external_incremental * v

Positive P_net is only accepted when the complete vehicle/duct system produces an incremental external force small enough to satisfy:

P_battery > F_external_incremental * v

## Mesh/convergence rule
Do not compare final architectures using a single unconverged mesh. Use at least three mesh levels and demonstrate that drag force and pressure recovery are sufficiently mesh-independent.

## Important warning
The V10.8 diffuser model is an analytical screening model. It does not establish real pressure recovery, separation behavior, external drag, or wake interaction.

## Recommended first six cases
- 80 → 90 mm, 5°
- 80 → 90 mm, 7°
- 80 → 100 mm, 5°
- 80 → 100 mm, 7°
- 90 → 100 mm, 5°
- 90 → 100 mm, 7°

These cases are intended to expose the trade-off between recovery, duct size, and aerodynamic penalty before expanding the matrix.
