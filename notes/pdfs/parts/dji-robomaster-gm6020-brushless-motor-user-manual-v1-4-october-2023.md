# DJI RoboMaster GM6020 Brushless Motor User Manual, v1.4 (October 2023)

<!-- source: https://bbs.robomaster.com/wiki/20204847/809953 -->
<!-- section: parts/motors -->
<!-- about: Official DJI manual for the GM6020 direct-drive brushless motor: CAN and PWM control, wiring, light codes, mounting dimensions and performance data. -->

DJI's official manual for the GM6020, a direct-drive brushless motor with a built-in FOC driver and a hollow shaft. Version 1.4 (October 2023) covers wiring, mounting, status lights, CAN and PWM control, and performance data.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/4eb9a4d2d1cc4ce682c9f2d7005e6c291760802858143/RoboMaster%20GM6020%E7%9B%B4%E6%B5%81%E6%97%A0%E5%88%B7%E7%94%B5%E6%9C%BA%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E20231013.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/809953) · 13 pages · DJI RoboMaster (manufacturer)

## Key points

- Ratings at 24 V: 1.2 N·m maximum continuous torque at 1.62 A, 320 rpm no-load, 0-132 rpm usable at rated torque. Continuous stall is lower: 0.86 N·m at 0.90 A. Peak efficiency is 67.85%.
- Motor constants for modeling: 741 mN·m/A torque constant, 13.33 rpm/V speed constant, 156 rpm/(N·m) speed-torque gradient, 1.8 ohm phase resistance, 5.78 mH phase inductance, 10 pole pairs, 3 ms mechanical time constant.
- CAN runs at 1 Mbps with standard 8-byte frames. Voltage commands use 0x1FF for IDs 1-4 and 0x2FF for IDs 5-7, two bytes per motor, high byte first, range -25000 to 25000.
- Current commands use 0x1FE for IDs 1-4 and 0x2FE for IDs 5-7. The range -16384 to 16384 maps to -3 A to 3 A of torque current.
- Current control needs motor firmware 1.0.11.2 or later, with the current loop switched on in RoboMaster Assistant 2.7 or later. The PC connects to the PWM port through a USB-to-serial adapter. A steady orange light means the motor is in current mode but is receiving voltage commands.
- Feedback arrives at 1 kHz on 0x204 + ID: rotor angle (0-8191), speed in rpm, actual torque current and temperature. Over CAN the driver closes only the voltage or current loop, so your controller must run the speed and position loops.
- DIP switches 1-3 set the ID in binary, with switch 1 as the lowest bit; ID 0 is invalid. Switch 4 connects the CAN termination resistor. Positive rotation is counterclockwise, seen from the output shaft end.
- Light codes: green blinks give the motor ID. Orange 1 blink is above 100 °C, 2 is a duplicate ID, 3 is an unreadable PWM signal, 4 is a temperature sensor fault. Red 1 blink is overvoltage, 4 is above 125 °C. Red faults shut off the output.
- PWM input is 50 Hz with 1000-2000 μs pulses. Position mode (servo-like) is the default; speed mode is selected in RoboMaster Assistant. To calibrate travel, power on at maximum pulse width, then drop to minimum within 3 s.
- Mounting: the rotor side takes M3 screws in 4 mm deep threads, the stator side M4 in 6 mm deep threads. Both sides have a 22 mm locating boss, 1.5 mm high. Extra pin features (4 mm holes, 8 mm bosses) take shear load off the screws.
- Size and wiring: about 468 g, 66.7 mm outer diameter, 45 mm tall, 18 mm bore that can hold a slip ring. CAN cable: red is CAN_H, black is CAN_L. PWM/serial cable: white is PWM/RX, gray is TX, black is GND.
- Keep the motor away from strong magnets and iron parts, which can make it shake. The performance curves were measured at 25 °C with normal cooling, so DJI says to adjust run time to your real conditions.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Safety notes and feature list |
| 3-4 | Ports, cable pinouts and mounting dimensions |
| 5 | Thread depths, locating features, rotation direction |
| 6 | Status light codes, ID and termination switches |
| 7-8 | CAN command and feedback frames |
| 9 | PWM speed and position modes, travel calibration |
| 10 | RoboMaster Assistant setup, open-loop load curve |
| 11 | Closed-loop load curve and continuous working range |
| 12 | Motor constants, ratings, weight and size |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
