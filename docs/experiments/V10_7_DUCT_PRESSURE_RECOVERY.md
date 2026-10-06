# AeroCharge.EV V10.7 — Duct/Pressure-Recovery Design Map

## Purpose
V10.7 extends V10.6 by treating duct/body aerodynamic recovery as the variable that can reduce the turbine-induced vehicle penalty. It does **not** assume that recovery exists; it defines how much effective thrust relief must be demonstrated experimentally or by CFD.

## Model
V10.6 gives turbine battery-side power `P_battery` and full thrust penalty `P_penalty`. V10.7 introduces an effective thrust-relief fraction `R`:

`P_net = P_battery - (1-R) P_penalty`

Break-even occurs at:

`R_break_even = 1 - P_battery/P_penalty`

This `R` is a system-level design variable. It is **not** itself a CFD pressure-recovery coefficient.

## Main result
For the best V10.6 operating point at 50 km/h:

- D = 40 mm
- a = 0.02
- lambda = 1.0
- G = 1.659
- turbine RPM = 6,631 rpm
- generator RPM = 11,000 rpm
- battery-side harvested power = 0.09497 W
- full thrust penalty = 0.16167 W
- V10.6 net power = -0.06670 W
- required effective thrust relief = **41.25%**

Therefore, if a future duct/body design can demonstrate at least about 41.3% effective relief of the turbine-induced aerodynamic penalty at this operating point, the simplified model crosses break-even.

## Important interpretation
This does **not** mean that a 41.3% pressure-recovery coefficient has already been achieved. CFD or physical testing must determine the actual relationship between duct pressure recovery, external drag, turbine thrust, and system-level vehicle force.

## V10.7 engineering objective
The next experiment/CFD should measure:

1. baseline vehicle drag force,
2. duct-only drag force,
3. turbine-in-duct drag/thrust force,
4. inlet and outlet static pressure,
5. mass flow rate,
6. turbine torque/RPM,
7. electrical output, and
8. resulting net vehicle force.

The acceptance criterion is direct:

`F_external_incremental * v < P_battery`

for the operating region where harvesting is enabled.

## Conclusion
V10.7 does not claim net-positive performance. It converts the V10.6 negative result into a measurable aerodynamic target. The project should now move toward duct geometry and controlled aerodynamic testing rather than further electrical optimisation in isolation.
