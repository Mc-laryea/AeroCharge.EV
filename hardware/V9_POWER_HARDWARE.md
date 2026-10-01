# V9 Prototype Power Hardware

## Mechanical

- 60 mm turbine reference
- interchangeable-ratio gearbox
- 3-phase micro-generator
- turbine RPM sensor
- generator RPM sensor

## Electrical

- low-loss 3-phase rectifier
- 470–1000 uF, at least 35 V DC-link capacitor
- INA226 generator-side monitor
- INA226 battery/converter-side monitor
- buck-boost converter
- electronic load for first validation
- regulated controller rail
- appropriate fuses, switchgear, wiring and connectors

## Measurement

P_g = V_g I_g

P_b = V_b I_b

eta = P_b / P_g

## Shunt example

For R_shunt = 0.05 ohm: V_shunt = I R. At 2 A, V_shunt = 0.10 V and P_shunt = 0.20 W.

Use a precision shunt with suitable engineering margin; 1 W is a reasonable starting target.

## Protection

Detect generator overvoltage, overcurrent, excessive RPM, converter overtemperature, unsafe battery condition and sensor failure.

Battery charging requires an appropriate charger/BMS. The ESP32 is supervisory and should not be the sole safety mechanism.

## EV-scale warning

A future EV implementation may use hundreds of volts and requires automotive-grade isolation, contactors, fusing, HV interlock and safety-rated power electronics. The current RC prototype is not a high-voltage EV charger.