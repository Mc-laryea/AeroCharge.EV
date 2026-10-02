# V10.1 — Physical Test Rig Specification

## 1. Purpose

The V10.1 rig is the first physical measurement platform for AeroCharge.EV.

It is designed to characterize:

- turbine RPM, torque and power
- turbine Cp(lambda) and Ct(lambda)
- gearbox ratio and efficiency
- generator RPM, voltage, current and efficiency
- rectifier and DC/DC losses
- MPPT behavior
- complete electrical-path efficiency

The first rig is a laboratory/bench system. It is not yet the complete RC vehicle.

## 2. Recommended architecture

```
Controlled airflow
      |
      v
  60 mm turbine
      |
      | RPM_t / torque_t
      v
   Gearbox
      |
      | RPM_g
      v
  Generator
      |
      v
3-phase rectifier
      |
      +---- INA226 #1
      |
      v
   DC link
      |
      v
 Buck-boost / MPPT
      |
      +---- INA226 #2
      |
      v
 Electronic load
      |
      v
      ESP32
```

The battery is deliberately excluded from the first characterization tests.

## 3. Mechanical components

### Turbine

Target:
- diameter: 60 mm
- swept area: 0.002827 m²
- suitable for controlled airflow testing
- replaceable rotor/blade assembly

The turbine should have a hub/shaft interface that can be mechanically coupled to the gearbox.

### Gearbox

Start with interchangeable ratios:

- 2:1
- 3:1
- 4:1
- 5:1

A 1:1 coupling can be retained as a reference.

The design target is not simply maximum RPM. The ratio must keep the generator inside its efficient and safe operating region.

[
RPM_g=G RPM_t
]

### Generator

Preferred first-generator characteristics:

- 3-phase brushless permanent-magnet generator
- rated voltage: approximately 6–12 V class
- continuous operating region: approximately 3–15 W for the prototype test bench
- maximum RPM comfortably above the highest expected generator RPM
- accessible shaft for torque measurement

The exact generator should be selected from its actual voltage/RPM and power curves rather than from nominal voltage alone.

## 4. Torque measurement

### Preferred

Inline rotary torque sensor between turbine and gearbox.

### Prototype alternative

Use a calibrated torque arm and load cell.

For a tangential force F at radius r:

[
T=Fr
]

The torque arm must be rigid and mechanically isolated from the rotating shaft.

Do not place a conventional load cell directly in the rotating shaft path.

## 5. RPM measurement

Use two independent Hall-effect sensors:

### Sensor T

Measures turbine RPM.

### Sensor G

Measures generator RPM.

Use one small permanent magnet per rotating shaft initially.

For one pulse per revolution:

[
RPM=rac{60}{Delta t}
]

for a single measured pulse interval.

For N pulses:

[
RPM=rac{60N}{Delta t}
]

The ESP32 should timestamp pulses using hardware-capable GPIO interrupt/input-capture logic.

## 6. Electrical measurement

### INA226 #1 — generator side

Measure:

- rectifier/DC-link input voltage
- generator-side current
- calculated generator electrical power

Target electrical measurement envelope:

- voltage: 0–24 V
- current: 0–3 A initial design range

### INA226 #2 — load/converter side

Measure:

- converter output voltage
- converter output current
- output power

The INA226 bus voltage capability provides sufficient margin for this low-voltage prototype envelope.

## 7. Initial shunt

Start with:

[
R_{shunt}=0.05Omega
]

At 2 A:

[
V_{shunt}=IR=0.10V
]

and:

[
P_{shunt}=I^2R=0.20W
]

Use a precision shunt rated at least 1 W for the prototype.

The final value must be selected after the actual current range is known.

## 8. Rectifier

Use a 3-phase bridge rectifier.

For early experiments, a low-loss Schottky/appropriate low-forward-voltage rectifier is acceptable if its voltage and current ratings are adequate.

Expected loss:

[
P_{rect}approx2V_fI
]

At low generated power, rectifier loss is significant, so the rectifier efficiency must be measured rather than assumed.

A synchronous rectifier can be investigated later.

## 9. DC link

Initial target:

- 470–1000 uF
- at least 35 V
- suitable ripple-current rating

Add a small film/ceramic high-frequency bypass capacitor close to the converter input.

Do not oversize the DC-link capacitor initially; excessive capacitance can hide turbine/generator dynamics.

## 10. DC/DC and MPPT

Use a buck-boost-capable converter so the generator can operate across a changing voltage range.

Initial design target:

- input: approximately 3–24 V
- output: suitable for a controlled load
- design capability: at least 20 W
- target efficiency: >=85%
- current capability: >=3 A

MPPT V1:

Perturb and Observe.

[
P_k=V_kI_k
]

[
Delta P=P_k-P_{k-1}
]

The controller should perturb a generator-voltage target rather than blindly changing PWM duty whenever possible.

## 11. ESP32

The ESP32 is the supervisor, logger and MPPT controller.

### Suggested signal allocation

| Function | ESP32 interface |
|---|---|
| Turbine Hall sensor | interrupt-capable GPIO |
| Generator Hall sensor | interrupt-capable GPIO |
| INA226 generator | I2C |
| INA226 output | same I2C bus, different address |
| Converter control | PWM/DAC/control GPIO depending on converter |
| Temperature | I2C/ADC |
| Emergency disable | digital output |
| Status | serial/OLED optional |
| Data logging | microSD/SPI optional |

The exact GPIO numbers should be assigned only after the selected ESP32 board is fixed.

## 12. Control loop

### Fast protection

Every few milliseconds:

- generator overvoltage
- converter overcurrent
- overtemperature
- excessive generator RPM
- sensor failure
- emergency-stop state

If a limit is exceeded:

1. disable converter
2. remove electrical load if safe
3. record fault
4. wait for controlled recovery

### Measurement loop

Approximately every 50–100 ms:

- turbine RPM
- generator RPM
- Vgen
- Igen
- Pgen
- Vload
- Iload
- Pload
- temperature

### MPPT loop

Approximately every 100–300 ms during initial testing.

### Logging

Approximately every 1 second:

- timestamp
- test ID
- airflow speed
- turbine RPM
- generator RPM
- torque
- Vgen
- Igen
- Pgen
- Vload
- Iload
- Pload
- MPPT target
- gear ratio
- temperature
- fault state

## 13. Safety

The mechanical system is the primary hazard.

The turbine and gearbox must be enclosed during high-speed operation.

Required:

- mechanical guard
- secure shaft coupling
- rated bearings
- rated gearbox
- rated generator maximum RPM
- emergency electrical shutdown
- current limiting
- overvoltage protection
- temperature monitoring
- fuse on the electrical output
- no loose clothing/hands near rotating parts

Never test an uncontained high-speed rotor.

## 14. Test sequence

### Phase 1 — sensor validation

No airflow.

Verify:

- Hall RPM sensors
- INA226 readings
- temperature
- ESP32 logging
- emergency shutdown

### Phase 2 — generator characterization

Drive generator externally.

Create:

[
eta_g=f(RPM,load)
]

### Phase 3 — gearbox characterization

Measure:

[
eta_{gb}=f(RPM,T,G)
]

### Phase 4 — turbine characterization

For each airflow speed:

- vary electrical load
- measure turbine RPM
- measure torque
- calculate Cp and Ct

### Phase 5 — complete electrical chain

Connect:

Turbine -> gearbox -> generator -> rectifier -> DC/DC -> electronic load.

Measure total efficiency.

### Phase 6 — MPPT

Enable P&O.

Compare:

- fixed operating point
- MPPT operating point

### Phase 7 — RC vehicle

Only after the bench system is understood.

## 15. Initial test matrix

| Test | Air speed | Gear | Objective |
|---|---:|---:|---|
| G-01 | — | 1:1 | generator baseline |
| G-02 | — | — | generator efficiency map |
| GB-01 | — | 2:1 | gearbox efficiency |
| GB-02 | — | 3:1 | gearbox efficiency |
| GB-03 | — | 4:1 | gearbox efficiency |
| GB-04 | — | 5:1 | gearbox efficiency |
| T-01 | 5 m/s | 2:1 | low-speed turbine |
| T-02 | 10 m/s | 2:1 | turbine map |
| T-03 | 15 m/s | 3:1 | turbine map |
| T-04 | 20 m/s | 4:1 | turbine map |
| T-05 | 20 m/s | 5:1 | high-ratio comparison |
| MP-01 | 10 m/s | best ratio | fixed load vs MPPT |
| MP-02 | 15 m/s | best ratio | fixed load vs MPPT |
| MP-03 | 20 m/s | best ratio | fixed load vs MPPT |

These are starting points. The actual safe maximum speed is determined by the selected turbine, gearbox and generator ratings.

## 16. Component selection rule

Do not buy the generator solely because it says "12 V".

The selection must satisfy:

[
RPM_{g,max,expected}<RPM_{g,max,rated}
]

and the expected operating point should lie inside the useful generator efficiency region.

Similarly:

[
V_{converter,max}>V_{generator,max}
]

and:

[
I_{converter,max}>I_{generator,max}
]

with engineering margin.

## 17. V10.1 success criteria

The physical rig is considered ready for V10.2 when we have:

- calibrated RPM measurement
- calibrated voltage/current measurement
- validated torque measurement
- measured generator efficiency map
- measured gearbox efficiency
- measured Cp(lambda)
- measured Ct(lambda)
- repeatability within approximately ±5% for screening
- complete raw-data files
- documented safety limits

V10.2 should then replace the V10 assumed curves with these measured maps.
