# Xidian University IRobot: RoboMaster 2022 full technical report (all robots)

<!-- source: https://bbs.robomaster.com/article/9137 -->
<!-- section: teams/china-west -->
<!-- about: Xidian IRobot's 198-page 2022 report on all its robots, strongest on two hero designs, a supercapacitor controller, chassis power control and auto-aim. -->

Xidian University team IRobot's 2022 season technical report, covering infantry, sentry, hero, engineer, drone, dart and radar station. The hero section is the longest, and the infantry section repeats much of its electronics and firmware text. Written for 2022 rules, so check limits against the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202210/08/114004ojqaoi1faiy12z1g.attach/西安电子科技大学%2BIRobot%2B2022赛季技术报告开源.pdf) · [Forum post](https://bbs.robomaster.com/article/9137) · 198 pages · IRobot, Xidian University · 2022

## Key points

- Two heroes were built. General has swerve drive, a 42 mm barrel and a detachable 17 mm barrel: 650 x 621 x 605 mm, 27.5 kg, bare frame 1.45 kg. Achilles is a compact mecanum hero: 620 x 450 x 580 mm, 22 kg, with motors sunk into modified official wheels to save space and stop wheel splay.
- General's first gimbal put two GM6020 pitch motors on the pitch axis, which ruined the balance and let the gimbal slam backward at power-off. Version 2 moved them to the yaw stage with a linkage offset 15 degrees, freeing room for a 250-round 17 mm magazine.
- Infantry: 19 kg, 580 x 520 mm, four M3508 wheel motors, GM6020 yaw and pitch. Friction wheels are 60 mm at 73 mm spacing (13 mm gap). Hardness 50 wheels became pitted and muzzle speed drifted; hardness 60 held variation to about 0.2 at the 15 and 18 m/s limits.
- Feeder jams mostly happen where projectiles meet the layer divider. Adding bearings there reduced jams but did not end them. A D-shaped motor bore removed side play but let the wheel creep up; once the gap to the floor passed 8 mm it jammed again.
- The custom supercapacitor controller uses an STM32F334, UCC27211 half-bridge drivers, CSD18535 and CSD18540 MOSFETs, a synchronous buck to charge and a boost to 24 V. Admitted flaws: redundant boost stage, LDO used as ADC reference, resistor-divider sensing. An LTC3871 redesign was under way.
- Chassis power control predicts motor power, fuses it with measurements in a Kalman filter, then scales torque down. Prediction fails with unloaded or slipping wheels and hard braking, and the team had no fix. Scaling torque also distorts motion, so they planned to scale the motion command instead.
- All modules talk over CAN. A home-made USB-to-CAN adapter (STM32F072, MAX3051, candleLight firmware) measures 19 x 10 mm in its mini version and replaced USB serial for vision. A separate STM32F103 board broadcasts referee data on the bus and draws the operator UI.
- To correct drift while spinning, the gimbal-to-chassis angle gets an added term: yaw motor speed times a delay of about 1 to 10 ms. Tune the delay until the robot moves straight in the commanded direction at high spin speed.
- Hero vision combines classic light-bar detection, a small CNN, PnP and a 12-state constant-acceleration Kalman filter. The CNN has 11 classes, a target under 1 ms per image and 147,708 images. Outpost shots are timed from armor plates passing center every 0.833 s; single-camera range error is the weak point.
- Sentry: one M3508 drives an 80 mm polyurethane wheel. Four small idlers on an uneven rail lifted the drive wheel and made it slip, so they went to two wider ones. A friction brake based on Shanghai Jiao Tong's design and spring bumpers recover energy. The upper gimbal magazine holds 500 rounds.
- The engineer changed from a gripper (June 2022) to a suction-cup design (August 2022). An M2006 rack and an open timing belt drive a two-stage extension, and the cup rotates through air and electric slip rings. Suction force is sized for a 0.7 kg ore dropped 0.23 m.
- Dart launcher pitch uses an M3508, rigid coupling, 8 mm per turn lead screw, linear rails and an angle encoder. The screw holds angle with power off; the geared GM6020 yaw does not. The radar station uses YOLOv5 with no LiDAR, and maps six hand-marked regions, so on-site calibration is slow.

## Where to look

| Pages | Topic |
|---|---|
| 5-12 | Infantry: gimbal, feeder, shooter, chassis, quick-release |
| 13-24 | USB-to-CAN, referee data and chassis control boards |
| 25-32 | Supercapacitor controller hardware and planned redesign |
| 33-44 | Chassis motion, swerve and mecanum math, power control |
| 44-51 | Gimbal, shooter and referee UI firmware |
| 52-55 | Power rune detection and speed fitting |
| 57-72 | Sentry: drive wheels, brake, gimbals, vision |
| 74-87 | Hero General: swerve, suspension, dual barrel |
| 88-98 | Hero Achilles: feed path, shooter, in-wheel motors, double-fire fix |
| 137-151 | Hero auto-aim: detection, trajectory, Kalman filter, digit CNN |
| 151-157 | IMU attitude estimation (Mahony) and alternatives |
| 157-160 | Camera exposure tuning and outpost shooting logic |
| 162-173 | Engineer: extension, suction cup sizing, controls |
| 175-184 | Drone: frame, net, gimbal, shooter |
| 185-194 | Dart launcher: yaw, pitch, friction wheels, loading |
| 196-198 | Radar station: YOLOv5 method and fast setup tips |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
