# TCR Team (Xiamen University Tan Kah Kee College) First Design Report, RoboMaster 2019

<!-- source: https://bbs.robomaster.com/article/5581 -->
<!-- section: team-admin/season-plans -->
<!-- about: TCR team's 2019 design report: infantry electronics, connector standard, engineer gripper, early armor detection and shooter jam tests. -->

A 25-page early-season design report, dated February 2019, by the TCR team for RoboMaster 2019. It touches on every robot, with the most detail on infantry electronics and the engineer's ammo-box gripper. It is old: robot roles, ammo supply and the sentry rail follow 2019 rules that later seasons changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201903/02/235000dxstirtd7oodxtd9.attach/%E5%8E%A6%E9%97%A8%E5%A4%A7%E5%AD%A6%E5%98%89%E5%BA%9A%E5%AD%A6%E9%99%A2TCR%E6%88%98%E9%98%9F%E7%AC%AC1%E6%AC%A1%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A%20.pdf) · [Forum post](https://bbs.robomaster.com/article/5581) · 25 pages · TCR, Xiamen University Tan Kah Kee College · 2019

## Key points

- Infantry hardware: four 3508 motors with C620 ESCs on mecanum wheels, a 6020 for yaw, a 6623 for pitch, an M2006 with C610 for the feeder wheel, and two 2305 motors on 430R ESCs for the friction wheels. A DJI Manifold handles vision and a supercapacitor module stores energy.
- The team standardized on the STM32F405RGT6 (168 MHz) for all robots because it costs less than the F427 and was sufficient. Chassis motors sit on CAN1; gimbal and feeder motors sit on CAN2.
- Gimbal control is cascaded PID with a gyro rate inner loop. The outer loop uses either gyro angle or motor encoder, depending on mode, and a disabled mode sets the output to zero.
- Swapping circuit boards had caused remade connectors, code rewrites, shorts, loose contacts and too few pins. The team blamed the lack of a shared design standard and of reserved spare pins.
- Their fix was one connector standard: XT30 for power, GH1.25-4P for serial, GH1.25-2P for both CAN buses, and fixed UART assignments. Spare PWM and ADC pins are broken out, and pin headers for the remote receiver and PWM were to be replaced by GH1.25.
- Infantry shooter tests: the feeder wheel broke after exit jams at about 50 rounds, then about 100 rounds after the cover was lowered. After lowering it again, it broke at about 2 minutes, so the coupling was changed to aluminum. No later result is given.
- The engineer gripper uses two CXSM20*20 air cylinders to clamp, two MI16*300 cylinders to reach the second row of ammo boxes, and a 3510 motor to flip and unload. It was machined in-house from 600 x 500 x 3 mm 6061 plate costing 130 (currency not stated).
- Armor detection used OpenCV 3.4.1 in C++: HSV color split, light-bar extraction, minimum bounding rectangle, then target center sent over serial. The team put accuracy at only about 40-50% by eye. It also lists a distance accuracy of 2 m without explaining the figure.
- Engineer sensors: limit switches zero the gripper and rescue motors, E18-D80NK photoelectric switches detect wheels on the island, a JY61 gyro keeps it driving straight, and an HC-SR04 ultrasonic sensor holds distance to the wall during pickup.
- To save setup time, the sentry mounts on its rail with quick-release hinges and latches, an idea that came from watching how a door opens and closes. The team claims mounting takes no more than 10 s.

## Where to look

| Pages | Topic |
|---|---|
| 5-7 | Goals and key requirements for each robot |
| 8-9 | Infantry system diagram, parts list and MCU peripheral assignments |
| 10-12 | Infantry firmware, gimbal and chassis control flowcharts |
| 13-15 | Engineer gripper: requirements, drawings, material and FEA |
| 17-18 | Armor detection method and early accuracy |
| 19-20 | Circuit board swap problems and connector standard |
| 21 | Linkage motion simulation |
| 22 | Infantry shooter jam tests |
| 23 | Engineer sensor choices |
| 24 | Sentry quick-mount idea |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
