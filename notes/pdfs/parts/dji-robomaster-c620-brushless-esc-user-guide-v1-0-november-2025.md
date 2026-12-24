# DJI RoboMaster C620 Brushless ESC User Guide, v1.0 (November 2025)

<!-- source: https://bbs.robomaster.com/wiki/20204847/817324 -->
<!-- section: parts/escs-boards -->
<!-- about: Official DJI manual for the C620 ESC used with the M3508 motor: CAN frames, ID setup, calibration, LED and error codes, PWM control and ratings. -->

DJI's official manual for the C620, the FOC speed controller (ESC) sold to drive the M3508 gearmotor. It covers wiring, ID setup, motor calibration, LED codes, the CAN and PWM interfaces, and ratings. It is v1.0, dated 2025.11, and not tied to one season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/70fff7e9fcfd4100a769339e81a18bd41764301527404/RoboMaster%20%20C620%20%E6%97%A0%E5%88%B7%E7%94%B5%E6%9C%BA%E8%B0%83%E9%80%9F%E5%99%A8%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/817324) · 13 pages · DJI RoboMaster (manufacturer)

## Key points

- CAN commands: 1 Mbps, standard frames, 8 data bytes. ID 0x200 drives ESCs 1-4 and 0x1FF drives ESCs 5-8. Each ESC takes two bytes, high byte first; -16384 to 16384 maps to -20 to 20 A of torque current.
- CAN feedback: each ESC sends on 0x200 + its ID at 1 kHz by default, adjustable in RoboMaster Assistant. Bytes 0-1 are rotor angle (0-8191 per turn), 2-3 rotor rpm, 4-5 actual torque current, 6 motor temperature in C, 7 error code.
- Error byte: 0 fine, 1 motor memory chip unreadable, 2 supply voltage too high, 3 phase wires not connected, 4 position sensor data lost, 5 motor at 180 C or more or abnormal reading, 7 calibration failed, 8 motor at 125 C or more. Codes 1 and 2 are only checked at power-on.
- The ESC cannot absorb back-EMF, so braking raises the supply voltage and can damage it. DJI advises an absorption module at the ESC input that clamps the bus to 35 V or less.
- Set one ID: tap SET once (LED goes off), tap it 1-8 times for the ID, wait 3 s for it to save, then power-cycle. Two ESCs with the same ID on one bus show a warning and shut off output.
- Number a whole bus: tap SET on any ESC, then hold it until every LED is solid orange. Turn each motor's rotor by hand at least half a turn in the order wanted, then power-cycle. Motors not turned keep their old ID.
- Recalibrate after swapping a motor or ESC: hold SET until the LED blinks green fast, then release. The motor spins by itself, so run it unloaded and keep hands clear. Replace the motor if calibration fails repeatedly.
- LED blinks per cycle: N green = healthy, ID N. Orange is a warning: 1 motor hot, 2 duplicate ID, 3 PWM input not at minimum. Red is a fault, output off: solid motor chip unreadable, 1 overvoltage, 2 phase wires, 3 sensor data lost, 4 motor overheated, fast calibration failed. Lowest count shows first.
- Never connect the CAN and PWM ports together, and change control mode only with power off. Do not power the ESC through a signal port before the 24 V supply is on. A switch on the ESC connects or disconnects a 120 ohm CAN termination resistor.
- PWM control accepts 50-500 Hz with 1000-2000 us pulses, one-way or two-way. In two-way mode, zero speed sits around 1500 us (1480-1520 us). To calibrate travel, power on at maximum pulse, then drop to minimum within 3 s.
- Ratings: 24 V nominal, 20 A continuous (measured at 25 C with good ventilation), 0-50 C ambient, 35 g, 49.4 x 25.8 x 11.5 mm. The power plug fits XT30 and the four mounting holes are 2.0 mm in diameter.
- Over-temperature protection can be switched off in RoboMaster Assistant. With it on, output stops above 125 C; with it off, there is no warning or cutoff between 125 and 180 C.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Parts, ports, termination switch, cable pinouts |
| 5-6 | Safety notes, CAN and PWM wiring, mounting holes |
| 7 | RoboMaster Assistant setup and firmware updates |
| 7-8 | LED status, warning and fault codes |
| 8-9 | SET button: IDs and motor calibration |
| 9-10 | CAN command and feedback frames, error codes |
| 11 | PWM speed mapping and travel calibration |
| 12 | M3508 performance curves and ESC ratings |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
