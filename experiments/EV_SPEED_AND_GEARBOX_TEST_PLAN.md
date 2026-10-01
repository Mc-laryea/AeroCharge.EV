# AeroCharge.EV — EV Speed and Gearbox Test Plan

## Objective

Measure the real relationship between vehicle speed, turbine RPM, gearbox ratio, generator RPM and electrical power.

## Stage 1 — Mechanical drivetrain

Test 1:1, 2:1, 3:1, 4:1, 5:1 and 6:1 ratios.

Measure turbine RPM, generator RPM, vibration, temperature and ratio.

G_measured = RPM_g / RPM_t

## Stage 2 — Generator characterization

At each generator RPM/load point measure rectified voltage, current, electrical power and temperature.

P_g = V_g I_g

Generate RPM-voltage, RPM-current, RPM-power and efficiency maps.

## Stage 3 — Electrical conversion

Generator → rectifier → INA226 → buck-boost → electronic load.

eta_conv = P_out / P_in

Do not connect the raw generator directly to the battery.

## Stage 4 — Vehicle tests

A baseline vehicle; B empty duct; C duct + turbine free-running; D duct + turbine loaded.

Keep mass, battery state, tires, surface and protocol controlled.

## Stage 5 — Energy accounting

E_net = E_harvested - (E_AeroCharge - E_baseline)

The key result is energy per unit distance, not peak generator power.

## Stage 6 — Adaptive bypass

If developed, test fully open bypass, partial bypass and harvesting modes at different electrical loads.

## Logging

Log timestamp, vehicle speed, wheel RPM, turbine RPM, generator RPM, Vg, Ig, Pg, Vb, Ib, Pb, temperature, gear ratio, bypass position and MPPT operating point.

## Acceptance criteria

No net-positive claim should be made until baseline and AeroCharge tests are repeatable; RPM is independently measured; generator output and converter efficiency are measured; aerodynamic penalty is independently quantified; and energy is integrated over the same distance/time window.