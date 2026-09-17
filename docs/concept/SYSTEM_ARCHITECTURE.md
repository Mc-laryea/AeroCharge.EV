# System Architecture

## Functional Blocks

1. **Airflow capture** — aerodynamic channels guide a controlled portion of vehicle airflow.
2. **Energy conversion** — micro-turbine blades convert airflow energy into shaft rotation.
3. **Generation** — a compact generator converts shaft power to electrical power.
4. **Power conditioning** — rectification, voltage regulation and current limiting make the generator output usable.
5. **Energy destination** — conditioned energy may feed a defined electrical load or storage element during testing.
6. **Monitoring** — an ESP32 records electrical and operating measurements.
7. **Vehicle-energy accounting** — propulsion energy consumption is measured separately so the system can calculate net energy balance.

## Measurement Boundary

The experiment should define the measurement boundary before testing. At minimum, electrical energy harvested at the generator output and additional propulsion energy associated with the aerodynamic device should be measured independently.

## Design Principle

The airflow path should be designed so the turbine can be bypassed or removed. This allows baseline and harvesting configurations to be tested under comparable conditions.
