# AeroCharge.EV

AeroCharge.EV is an experimental engineering project investigating whether controlled aerodynamic airflow can be harvested by micro-turbines and converted into useful electrical energy for an electric-vehicle energy system.

## Core Question

Can the electrical energy recovered from strategically managed airflow justify the additional aerodynamic losses introduced by the harvesting system?

The project will measure the **net energy balance** rather than assuming that aerodynamic harvesting provides free energy:

**Net Energy Balance = Harvested Electrical Energy − Additional Propulsion Energy Caused by Added Drag**

## Initial Prototype

The first experimental platform is a small-scale RC vehicle or aerodynamic test rig.

```text
Vehicle airflow
      ↓
Controlled aerodynamic duct
      ↓
Micro turbine
      ↓
Generator
      ↓
Rectifier / power conditioning
      ↓
Load or energy storage
      ↓
ESP32 monitoring
```

## Planned Measurements

- Vehicle/test-platform speed
- Turbine voltage
- Turbine current
- Electrical power
- Accumulated harvested energy
- Battery voltage and current
- Propulsion energy consumption
- Airflow/pressure where practical
- Aerodynamic configuration and test conditions

## Project Areas

- `docs/concept/` — concept development and system architecture
- `docs/research/` — research notes and literature review
- `docs/calculations/` — equations, assumptions and engineering calculations
- `firmware/` — ESP32 monitoring/control firmware
- `hardware/` — circuits, wiring and component documentation
- `simulations/` — aerodynamic and electrical simulations
- `cad/` — vehicle ducts, turbine mounts and mechanical concepts
- `experiments/` — test plans and experimental procedures
- `data/` — measured results and processed datasets
- `presentations/` — project presentation material

## Engineering Principle

A turbine placed in a moving vehicle's airflow extracts energy by interacting with the airflow and therefore can increase drag. AeroCharge.EV treats this trade-off as the primary engineering problem. A configuration is useful only if experimental measurements demonstrate an acceptable net energy relationship under defined operating conditions.

## Status

**Stage:** Concept development and small-scale experimental planning.

The project is intentionally structured so that claims about performance are supported by measurements, calculations and repeatable experiments.
