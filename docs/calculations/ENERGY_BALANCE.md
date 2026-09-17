# Energy Balance Framework

## Key Relationship

Net electrical benefit should be evaluated from measured energy quantities:

**E_net = E_harvested − E_extra_propulsion**

where:

- `E_harvested` = electrical energy delivered by the harvesting system over the defined test interval.
- `E_extra_propulsion` = additional propulsion-system energy required because of the aerodynamic harvesting configuration.

## Power Measurements

Electrical output power:

**P_e = V × I**

Energy over a test interval can be calculated by integrating power:

**E = ∫ P(t) dt**

For sampled measurements, numerical integration such as the trapezoidal rule can be used.

## Baseline Comparison

Run at least two comparable configurations:

- **Baseline:** vehicle/test rig without the harvesting device.
- **Harvesting:** vehicle/test rig with the airflow duct and turbine installed.

Keep test conditions as consistent as possible. Compare propulsion energy required to achieve the same target speed or travel condition.

## Important Variables

- Vehicle mass
- Vehicle speed
- Test duration or distance
- Battery voltage
- Battery current
- Turbine voltage
- Turbine current
- Duct geometry
- Turbine position
- Air density
- Ambient conditions

## Interpretation

A measured generator output should not be reported as a net vehicle-energy gain unless the associated propulsion-energy penalty has also been accounted for.
