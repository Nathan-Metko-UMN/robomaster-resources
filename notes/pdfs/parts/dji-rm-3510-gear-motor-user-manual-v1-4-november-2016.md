# DJI RM 3510 Gear Motor user manual, V1.4 (November 2016)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811040 -->
<!-- section: parts/motors -->
<!-- about: Official DJI manual for the RM 3510 chassis gear motor: gear ratios, Hall pinout, mounting dimensions and 24 V performance data. -->

DJI's short official manual for the RM 3510 three-phase chassis gear motor, version 1.4 from November 2016. It covers wiring, mounting holes and bare-motor performance at 24 V. It is old, so check current season rules before using the motor in competition.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/13736c42f7694902bf6c148dae909ef11760869592202/RoboMaster%203510%E5%87%8F%E9%80%9F%E7%94%B5%E6%9C%BA%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811040) · 6 pages · DJI

## Key points

- Four gearbox versions exist: 3.7:1 and 5.2:1 for robots of 5 to 15 kg, and 19:1 and 27:1 for robots of 15 to 75 kg.
- Bus voltage is 24 V. Seen from below, the three terminals on the left are phases A, B and C.
- The four middle pins are the Hall sensor board. From left to right: 3.3 V supply, HALL1, ground, HALL2. A Hall cable comes in the box.
- The mounting flange has M4 threads only 10 mm deep. A screw that is too long can press on the gearbox gears and damage the motor.
- The drawing gives a length of 56 mm for the 3.7:1 and 5.2:1 versions and 67 mm for the 19:1 and 27:1 versions.
- Motor constants: torque constant 0.0202 N·m/A and speed constant 340 RPM/V.
- Without gearbox: no-load speed is 9600 RPM at 0.50 A. Best efficiency is 88.43% at 0.14 N·m, 8371 RPM, 5.91 A and 125.5 W output.
- Without gearbox: peak output is 404.69 W at 1.06 N·m, 3649 RPM and 35.2 A. Stall is listed as 2.48 N·m at 122.62 A.
- The peak power and stall figures are not usable in practice: the speed controller's power limit holds real current to about 20 A or less. DJI also warns that stalling can burn out the motor.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Safety notes and box contents |
| 3 | Gear ratios, robot weight ranges, phase and Hall pinout |
| 4 | Mounting drawing, screw depth warning, performance curves |
| 5 | Motor constants and operating point table |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
