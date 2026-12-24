# DJI RoboMaster GM3510 Brushless DC Motor User Manual, V1.0 (Feb 2018)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811033 -->
<!-- section: parts/motors -->
<!-- about: Official DJI manual for the GM3510 brushless motor: wiring, ID switches, CAN frames, torque and speed ratings, and motor constants. -->

DJI's official 10-page manual for the GM3510, a small 24 V brushless servo motor with built-in FOC drive, absolute encoder and CAN control. It dates from February 2018, so check that the motor is still sold and allowed before designing around it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5eecd9be2f574308b26ee1a8f2f2ea091760867585881/GM3510%20%E7%9B%B4%E6%B5%81%E6%97%A0%E5%88%B7%E7%94%B5%E6%9C%BA%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811033) · 10 pages · DJI RoboMaster (manufacturer) · 2018

## Key points

- Rated point at 24 V: 0.14 N·m continuous at 800 rpm and 1.3 A. No-load speed is 1200 rpm at 0.5 A, and peak efficiency is 70.5%.
- Continuous stall is listed as 0.2 N·m at 0.6 A. A separate chart on page 8 shows how long higher stall torques, up to about 0.38 N·m, can be held.
- The motor cuts its output above 100 °C and resumes below 90 °C. Data was measured at 25 °C room temperature with normal cooling, so a motor in a closed gimbal may do worse. Ambient range is 0 to 55 °C.
- CAN runs at 1 Mbps; the red signal wire is CAN_H and black is CAN_L. On the power cable, red is positive and black is negative.
- Command frame: standard ID 0x1FF, 8 bytes. Motors 1, 2 and 3 use bytes 0-1, 2-3 and 4-5, high byte first. The value is a voltage command from -29000 to 29000, not a current command.
- Feedback frame: ID 0x204 plus motor ID, so 0x205 to 0x207. Bytes 0-1 are rotor angle and 2-3 are actual torque, high byte first. The other bytes are empty, so speed must be derived from angle.
- DIP switches 1 and 2 set the ID in binary (switch 1 is the low bit), giving IDs 1 to 3 only. Switch 3 connects the CAN termination resistor.
- Setting both ID switches to 0 is not a valid address; it triggers calibration. The green light blinks fast while calibrating and stays on when done. In normal use it blinks N times for ID N.
- Values for modeling: 0.16 N·m/A torque constant, 50 rpm/V, 1.1 ohm phase resistance, 1.4 mH phase inductance, 200 g·cm² rotor inertia, 5 ms mechanical time constant, 7 pole pairs.
- Load limits are 60 N radial and 210 N axial. Mounting holes are M3; check the hole depth in the drawings before choosing screw length.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Safety notes, introduction and features |
| 4-5 | Wiring, dimension drawings and mounting holes |
| 5 | Indicator light meanings |
| 6 | DIP switches, motor ID and CAN command frame |
| 6-7 | CAN feedback frame |
| 7 | Load curves, open and closed speed loop |
| 8 | Operating range, stall time chart and thermal protection |
| 9 | Motor constants, load limits and rated values |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
