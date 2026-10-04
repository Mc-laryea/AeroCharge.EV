# V10.4 — Adaptive-Bypass Controller Simulation

## Objective

V10.4 introduces an operating-point manager that does not force AeroCharge to harvest continuously.

At each speed:

1. calculate the feasible turbine/gearbox/generator operating points
2. calculate battery-side recovered power
3. calculate the modeled aerodynamic penalty
4. calculate net power
5. harvest only if net power is positive
6. otherwise bypass the turbine

## Control law

For screening:

P_net = P_battery - k * (1/2 rho A v^3 Ct)

If:

P_net > 0

then:

HARVEST

otherwise:

BYPASS

The coefficient k is a sensitivity variable only. It must eventually be replaced with measured incremental vehicle drag.

## 60 mm turbine results

| k | Harvest window |
|---:|---:|
| 0.30 | 20–100 km/h |
| 0.40 | 20–85 km/h |
| 0.50 | 20–75 km/h |
| 0.55 | 20–65 km/h |
| 0.57 | 20–60 km/h |
| 0.60 | none |
| 0.70 | none |
| 1.00 | none |

At k = 0.50, representative operating points are:

| Speed | lambda | G | Turbine RPM | Generator RPM | Battery W | Net W |
|---:|---:|---:|---:|---:|---:|---:|
| 20 | 5.35 | 1.15 | 9,461 | 10,880 | 0.049 | +0.006 |
| 40 | 5.35 | 0.60 | 18,922 | 11,353 | 0.389 | +0.048 |
| 50 | 5.40 | 0.45 | 23,873 | 10,743 | 0.755 | +0.093 |
| 60 | 5.35 | 0.40 | 28,383 | 11,353 | 1.313 | +0.161 |
| 65 | 5.20 | 0.35 | 29,886 | 10,460 | 1.694 | +0.197 |
| 70 | 4.80 | 0.35 | 29,709 | 10,398 | 2.113 | +0.154 |
| 75 | 4.50 | 0.35 | 29,842 | 10,445 | 2.498 | +0.031 |
| 80+ | — | — | — | — | 0 | 0 |

## Drive-cycle result

Using the established 121-second drive cycle:

| k | Harvested Wh | Penalty Wh | Net Wh |
|---:|---:|---:|---:|
| 0.30 | 0.01018 | 0.00540 | +0.00479 |
| 0.40 | 0.01010 | 0.00710 | +0.00300 |
| 0.50 | 0.00999 | 0.00875 | +0.00123 |
| 0.55 | 0.00996 | 0.00960 | +0.00036 |
| 0.57 | 0.00990 | 0.00989 | +0.00001 |
| 0.60 | 0 | 0 | 0 |

## Engineering interpretation

The adaptive bypass is important because it prevents the system from harvesting when the modeled aerodynamic cost is greater than the electrical return.

The model therefore supports a control architecture where the turbine is not permanently engaged.

However, this is not evidence that a real vehicle will achieve positive net energy. The next decisive experiment is:

Delta F_drag = F_AeroCharge - F_baseline

Then:

P_penalty = Delta F_drag * v

Once measured drag is available, the k-based screening model can be replaced by direct experimental data.

## Next stage

V10.5 should connect the adaptive-bypass controller to:

- measured/selected turbine Cp(lambda)
- measured Ct(lambda)
- measured gearbox efficiency
- actual generator efficiency map
- duct pressure loss
- measured incremental vehicle drag
- battery energy-per-km

That will become the first experimentally anchored digital twin.
