# V10.3B — RPM-Constrained Operating Envelope

## Purpose

V10.3B converts the V10.3 coupled screening model into a more practical operating-envelope study.

### Constraints

- Turbine diameter sweep: 40–200 mm
- Vehicle speeds: 40–415 km/h
- Tip-speed ratio: 0.75–7.0
- Turbine maximum speed: 30,000 RPM
- Generator operating range: 3,000–15,000 RPM
- Gear ratio: G = RPM_generator / RPM_turbine
- Gear ratio search: 0.25–4.0
- Generator efficiency peak: approximately 82% near 11,000 RPM
- Gearbox efficiency: 90%
- Rectifier efficiency: 95%
- Converter efficiency: 90%
- Charging-path efficiency: 95%

## Correct coefficient definitions

The model uses separate surrogate curves:

Cp(lambda)

Ct(lambda)

and does not identify Ct with Cp/lambda.

The torque coefficient is:

Cq = Cp/lambda

while Ct is the axial/thrust coefficient.

This distinction is mandatory for future versions.

## Original 60 mm turbine

At k = 0.5:

| Speed | Turbine RPM | G | Generator RPM | Battery W | Net W |
|---:|---:|---:|---:|---:|---:|
| 40 | 18,922 | 0.60 | 11,353 | 0.389 | +0.048 |
| 50 | 23,763 | 0.45 | 10,693 | 0.758 | +0.093 |
| 56 | 26,614 | 0.40 | 10,646 | 1.064 | +0.131 |
| 70 | 29,864 | 0.35 | 10,452 | 2.117 | +0.163 |
| 100 | 29,842 | 0.35 | 10,445 | 3.775 | -2.064 |
| 130 | 29,886 | 0.35 | 10,460 | 4.563 | -7.622 |
| 150 | 29,842 | 0.35 | 10,445 | 4.922 | -13.347 |

The rotor reaches the 30,000 RPM limit around 63 km/h when operating near lambda 5.4.

## Interpretation

The 60 mm rotor has a plausible low/medium-speed operating window in this model. At higher vehicle speeds, the rotor must operate at lower lambda to remain within the RPM limit, reducing Cp while aerodynamic penalty continues to grow.

A larger turbine can produce more modeled power, but packaging, blockage, structural loading and incremental drag must be validated before selecting a larger diameter.

The practical architecture emerging from V10.3B is therefore:

VEHICLE SPEED → OPERATING-POINT MANAGER → HARVEST or BYPASS → MPPT

The decisive unknown remains measured incremental vehicle drag.
