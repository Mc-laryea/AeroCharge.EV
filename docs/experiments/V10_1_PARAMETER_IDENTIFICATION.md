# V10.1 — Experimental Parameter Identification

## Objective
V10.1 replaces the most important V10 screening assumptions with measured data.

Parameters to identify:
1. Turbine Cp(lambda) and Ct(lambda)
2. Gearbox mechanical efficiency
3. Generator efficiency versus RPM and load
4. Incremental aerodynamic drag caused by AeroCharge

## Test philosophy
Do not begin by charging the vehicle battery. Use a controlled electrical load first.

Primary chain:
Turbine -> gearbox -> generator -> rectifier -> monitored DC link -> controlled load

## Bench A — turbine, gearbox and generator
Record air speed, turbine RPM, generator RPM, shaft torque, generator voltage/current, temperature and gear ratio.

Air power: P_air = 0.5 rho A V^3
Angular speed: omega_t = 2 pi RPM_t / 60
Turbine power: P_t = T_t omega_t
Tip-speed ratio: lambda = omega_t R / V
Cp = P_t / P_air
Ct = T_t / (0.5 rho A R V^2)
Cp = lambda Ct
Gear ratio: G = RPM_g / RPM_t
Gearbox efficiency: eta_gb = P_g,mechanical / P_t
Generator electrical power: P_e = V_g I_g
Generator efficiency: eta_g = P_e / P_g,mechanical

### Torque measurement
Preferred: inline torque transducer.
Low-cost prototype alternative: calibrated torque arm plus load cell.
If tangential force F acts at radius r: T = F r.
Do not infer turbine torque from electrical output unless generator and gearbox losses have already been independently characterized.

## Bench A screening matrix
- Air speed: 5, 10, 15, 20 m/s where the facility permits
- Gear ratio: 1:1 through 6:1
- Target lambda: 2, 3, 4, 5, 6
- At least 3 repeated samples per stable point

First establish the operating envelope, then concentrate measurements around the peak-Cp region.

## Bench B — generator map
Drive the generator mechanically at controlled RPM.
For each RPM, record no-load and loaded points with shaft torque, voltage and current.
Build eta_g = f(RPM, load), V_g = f(RPM, load), I_g = f(RPM, load), and P_g = f(RPM, load).

## Bench C — gearbox map
Measure turbine-side RPM/torque and generator-side RPM/torque.
Calculate eta_gb = (T_g omega_g) / (T_t omega_t).

## Vehicle aerodynamic test
Three configurations are mandatory:
- BASELINE: vehicle without AeroCharge
- DUCT: vehicle with duct but turbine removed or unloaded
- HARVEST: complete duct + turbine + generator

Calculate:
DeltaF_duct = F_duct - F_base
DeltaF_harvest = F_harvest - F_base

Compare battery-side recovered power against DeltaF_harvest, not total vehicle drag.

### Preferred drag measurement
Calibrated load cell in controlled tow or wind tunnel.

### RC prototype alternative
Repeatable coast-down tests with the same mass, tire pressure, battery state, surface and environmental conditions.

Coast-down equation:
m dv/dt = -(F_drag + F_roll)
F_drag = 0.5 rho Cd A v^2
F_roll approximately Crr m g

## Bench D — complete power path
Turbine -> gearbox -> generator -> rectifier -> DC/DC MPPT -> controlled load.
Measure turbine RPM, generator RPM, generator V/I, DC-link V/I, load V/I and temperature.
Calculate generator, DC-link, rectifier, converter and total efficiencies.

## Battery test
Only after the open-loop chain is validated should the battery be introduced.
Use the correct charger/BMS for the battery chemistry.
Never connect raw generator output directly to a lithium battery.

## Acceptance criteria
- Stable airflow
- Stable RPM
- Stable voltage/current
- Temperature within limits
- Sensor calibration recorded
- No mechanical slip
- Initial screening repeatability target: ±5%

## Required V10.1 outputs
1. Cp versus lambda
2. Ct versus lambda
3. Generator efficiency map
4. Gearbox efficiency map
5. Generator voltage/RPM map
6. Generator power/RPM/load map
7. Baseline drag curve
8. Duct drag curve
9. Complete-system drag curve
10. Net power curve
11. Net energy per km
12. Uncertainty budget

## Decision gate
Update V10 with measured maps.
If P_battery > DeltaP_vehicle in a useful operating region, investigate that region.
If not, change the airflow architecture instead of simply increasing turbine size.

## Data quality rule
Always retain raw measurements. Do not store only calculated Cp, Ct or efficiency.
Raw data should include timestamp, configuration, speed, RPM, torque, voltage, current and temperature.