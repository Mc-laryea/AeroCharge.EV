# V9 Powertrain, Gearbox and MPPT Specification

## Electrical architecture

Generator → 3-phase rectifier → DC-link capacitor → INA226 → buck-boost MPPT → charger/BMS → battery.

First prototype: generator → rectifier → INA226 → DC/DC → known electronic load.

Battery charging is introduced only after generator and converter behavior is characterized.

## Gearbox

G = N_g / N_t = RPM_g / RPM_t

RPM_g = G RPM_t

T_g = eta_gb T_t / G

P_g ≈ eta_gb P_t

The gearbox trades torque for speed and introduces losses.

## Prototype power envelope

- generator-side voltage monitoring up to 24 V
- expected generator current up to 2 A
- converter design capability at least 20–25 W
- current monitoring at least 3 A
- DC-link capacitor 470–1000 uF, at least 35 V
- example 0.05 ohm, at least 1 W precision shunt
- converter target efficiency at least 85%

These are design margins, not predicted harvested power.

## Rectifier

For a diode bridge:

P_rect ≈ 2 V_f I

Low-power diode losses can be significant; synchronous rectification is a later option.

## INA226

INA226 #1 measures generator-side voltage/current/power. INA226 #2 measures battery/converter-side voltage/current/power.

P_g = V_g I_g

P_b = V_b I_b

eta_conv = P_b / P_g

## MPPT

Initial method: Perturb and Observe.

P_k = V_k I_k

The controller perturbs converter operating point, observes the power response and reverses perturbation when power decreases.

Future TSR control:

lambda = omega_t R / v

using an experimentally or CFD-derived optimum lambda.

## ESP32 supervision

Fast protection: overvoltage, overcurrent, overtemperature, excessive RPM, unsafe battery condition and generator disconnect.

Normal measurement every 50–100 ms: Vg, Ig, Pg, Vb, Ib, Pb, turbine RPM, generator RPM and wheel RPM.

MPPT update initially every 100–300 ms. Logging initially about once per second.

## EV-scale architecture

For a production EV, the AeroCharge subsystem should feed an appropriately rated vehicle DC link through automotive-grade power electronics rather than directly connecting the prototype generator to a high-voltage traction battery.

The ESP32 is a prototype controller, not the final automotive safety controller.