# DJI RoboMaster 6623 Brushless Gimbal Motor: User Manual V1.4 (September 2017)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811043 -->
<!-- section: parts/motors -->
<!-- about: DJI's 2017 manual for the 6623 gimbal motor, with CAN cable pinout, mounting dimensions, screw depth limit and electrical ratings. -->

DJI's short manual for the RoboMaster 6623, a brushless motor built for the yaw and pitch axes of robot gimbals. It covers wiring, mounting and basic ratings. The manual dates from 2017, so check that the motor is still allowed and available before designing around it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/f8a393a763304ab48ad92e02cc001a101760882113524/RoboMaster%206623%E7%9B%B4%E6%B5%81%E6%97%A0%E5%88%B7%E7%94%B5%E6%9C%BA%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811043) · 6 pages · DJI RoboMaster (manufacturer)

## Key points

- Ratings: 24 V bus, 600 RPM with no load, 2 N·m stall torque at 5.3 A stall current. The motor weighs 605 g.
- Control constants: 0.38 N·m/A torque constant and 25 RPM/V speed constant. DJI lists angle control accuracy as ±0.05°.
- The CAN cable also carries power. Black is ground, red is 24 V, yellow is CANH and gray is CANL, so check the wiring before switching on.
- Wiring is a daisy chain: one cable links the yaw and pitch motors, and a second runs from either motor to the gimbal main controller. The box holds one motor and two cables.
- Mounting holes are M4 with only 4 mm of thread. A longer screw can press on the rotor inside and damage the motor.
- The manual has no CAN IDs, message format, torque-speed curve or tuning advice, so firmware work needs another source.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Safety notes and intended use |
| 3 | Box contents and CAN connection between motors and controller |
| 4 | Cable pin colors, mounting dimensions in mm, screw depth warning |
| 5 | Specification table |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
