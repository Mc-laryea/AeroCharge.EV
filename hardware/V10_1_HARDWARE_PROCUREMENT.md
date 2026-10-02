# V10.1 Hardware Procurement Specification

## Core hardware

| Item | Target specification | Qty |
|---|---|---:|
| ESP32 development board | ESP32-WROOM-class, 3.3 V logic | 1 |
| INA226 | I2C current/power monitor | 2 |
| Hall sensors | Digital Hall-effect, 3.3 V compatible | 2 |
| Magnets | Small neodymium magnets, mechanically secured | 2+ |
| Torque measurement | Inline torque sensor OR load cell + torque arm | 1 |
| Load cell amplifier | HX711-class or equivalent if using load cell | 1 |
| 3-phase generator | PM/BLDC, low-voltage, high-RPM, 3-phase | 1 |
| Gearbox | interchangeable 2:1–5:1 ratios | 1 set |
| Turbine | 60 mm class, replaceable rotor | 1+ |
| 3-phase rectifier | low-loss, appropriately rated | 1 |
| DC-link capacitor | 470–1000 uF, >=35 V | 1–2 |
| Buck-boost converter | >=3–24 V input, >=3 A, >=20 W design capability | 1 |
| Electronic load | controllable, >=20 W | 1 |
| Precision shunt | ~0.05 ohm, >=1 W | 2 |
| Temperature sensor | digital, e.g. I2C | 1–2 |
| Fuse | appropriate low-voltage DC fuse | several |
| Emergency switch | DC-rated / converter-enable shutdown | 1 |
| Mechanical guard | transparent/rigid containment | 1 |

## Important

The exact generator, gearbox and converter should be selected together.

The generator's RPM/voltage curve determines the gearbox ratio; the resulting voltage/current range determines the converter requirements.

Do not finalize the mechanical ratio before the generator data sheet is available.
