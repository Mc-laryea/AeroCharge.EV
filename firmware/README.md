# ESP32 Firmware

This directory is reserved for the AeroCharge.EV ESP32 monitoring and energy-management firmware.

## Planned Functions

- Read voltage and current sensors
- Calculate instantaneous electrical power
- Accumulate harvested energy
- Read vehicle-speed information
- Monitor battery voltage/current where applicable
- Log timestamped measurements
- Provide serial telemetry
- Optionally transmit measurements to a dashboard

Firmware should remain modular so sensors and measurement methods can be changed as the prototype evolves.
