# V10.5 — Energy-per-km and Controller Screening

## Objective

V10.5 evaluates the adaptive-bypass concept as a control system rather than an ideal mathematical switch.

The existing 121 s drive cycle covers approximately 0.9028 km.

The comparison includes:

- always harvest whenever a feasible operating point exists
- ideal bypass: harvest only when predicted net power is positive
- hysteresis controller with a small net-power margin and dwell time

## k = 0.50 results

| Controller | Harvested Wh | Penalty Wh | Net Wh | Net Wh/km |
|---|---:|---:|---:|---:|
| Always | 0.009985 | 0.008752 | 0.001233 | 0.001366 |
| Ideal bypass | 0.009985 | 0.008752 | 0.001233 | 0.001366 |
| Hysteresis | 0.009932 | 0.008705 | 0.001227 | 0.001359 |

The hysteresis test used a 10 mW net-power margin and 2 s dwell. It loses a very small amount of modeled net energy because it deliberately avoids operation near the switching boundary.

## Sensitivity

| k | Always net Wh/km | Ideal net Wh/km | Hysteresis net Wh/km |
|---:|---:|---:|---:|
| 0.30 | 0.005302 | 0.005302 | 0.005296 |
| 0.40 | 0.003321 | 0.003321 | 0.003314 |
| 0.50 | 0.001366 | 0.001366 | 0.001359 |
| 0.55 | 0.000398 | 0.000398 | 0.000386 |
| 0.57 | 0.000013 | 0.000013 | 0.000000 |

At k = 0.57 the 10 mW hysteresis margin is too conservative for this small net-energy margin and disables harvesting. This is a control-design result, not a failure of the turbine model.

## Engineering interpretation

The most important controller input should eventually be measured incremental aerodynamic drag:

Delta F_drag = F_AeroCharge - F_baseline

Then:

P_penalty = Delta F_drag v

The controller can compare this against measured/estimated battery-side recovery:

P_net = P_battery - P_penalty

A practical controller should add:

- measurement filtering
- a small positive net-power margin
- minimum ON/OFF dwell time
- turbine RPM protection
- generator voltage/current protection
- bypass actuator fault handling

The margin should be selected from measurement uncertainty, not arbitrarily.

## Next stage

V10.6 should replace the k sensitivity model with a parameterized measured-drag interface and evaluate:

1. net Wh/km
2. battery energy saved per route
3. turbine operating time
4. bypass time
5. peak turbine RPM
6. peak generator RPM
7. recovered electrical energy
8. incremental propulsion energy
9. uncertainty bounds

The objective remains minimum battery energy per distance, not maximum turbine wattage.
