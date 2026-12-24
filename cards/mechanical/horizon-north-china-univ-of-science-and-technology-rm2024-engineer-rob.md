# Horizon (North China Univ. of Science and Technology) RM2024 engineer robot technical report

<!-- source: https://bbs.robomaster.com/article/9676 -->
<!-- section: mechanical/engineer -->
<!-- about: Low-cost RMUC 2024 engineer robot with a two-stage lift gantry and 3-axis arm, including test logs, fixes and an honest post-season review. -->

Technical report by the Horizon team of North China University of Science and Technology on its low-cost RMUC 2024 engineer robot: mechanics, electronics, firmware, vision, test log and post-season review. Ore and exchange details follow the 2024 rules, so check them against the current season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202406/30/095052zbyn5ziss3xbn8tx.attach/华北理工大学%2BHorizon战队%2B工程机器人技术报告.pdf) · [Forum post](https://bbs.robomaster.com/article/9676) · 55 pages · Horizon, North China University of Science and Technology · 2024

## Key points

- Layout: gantry with two-stage lift, forward-extension and sideways slides, and a 3-axis arm (roll, pitch, yaw) on a mecanum chassis with independent suspension. About 33.8 kg without the referee system; 594 x 594 x 598 mm folded, 1095 x 970 x 1008 mm extended.
- Cost: budget was about 25,000 yuan, but actual spending stayed under 5,000 yuan thanks to reused motors and vision parts, standard parts, and plates and tubes cut in-house. No outsourced CNC parts were used.
- Two-stage lift: chassis M3508 motors raise a middle frame by chain. A second chain, fixed to the chassis on one side, then lifts the upper structure relative to that frame. The team chose it as cheap, smooth and tolerant of assembly error.
- Arm: two M2006 motors drive a differential bevel gear set for pitch and roll, and a GM6020 drives yaw directly at the end. The hollow GM6020 replaced a motor without a center bore, so wires and air tubes pass through it instead of tangling.
- Arm control: the M2006 encoder is only relative, so an IMU at the end of the arm finds zero at power-up, then motor feedback takes over. Using the IMU all the time failed because roll data broke down near 90 degrees of pitch and damaged tubes and wires.
- Ore storage: two fixed layers of rollers turn and hold two ores, and the arm carries a third. EVA foam on the rollers peeled off over time; one-piece buffer sleeves of the kind used on drone landing gear fixed that.
- Battery, power management module and main controller sit in a rear box with a hinged door. It gives easy access and acts as a counterweight: fully extended with 40 N applied at the arm tip, the robot showed no visible tipping.
- Suction: two small cups on a brushed pump dropped ore, so the team moved to one 80 mm cup and a brushless pump. Sensing pump current (MAX4080) to confirm a grip worked on the bench but was too noisy to use in matches.
- Match results: one-button silver ore pickup took about 10 s. Level 4 exchange took about 20 s in good cases, with 3 to 4 level 4 ores per round. Level 5 was never tried because the arm lacked degrees of freedom and preparation time ran short.
- Admitted failures: poor video link view was the worst problem. Others were play in the printed bevel gears, an off-center mass that made the robot drift, air tubes catching on the pitch joint and stalling one-button sequences, and vision ore turning left unfinished.

## Where to look

| Pages | Topic |
|---|---|
| 5-12 | Comparison of other teams' engineer chassis, upper structures, two-stage lifts and ore storage |
| 12-14 | Function targets, size, weight, motor list and arm ranges |
| 15-17 | Tools, materials, design priorities and cost |
| 17-19 | Chassis, wheel modules and rear power box |
| 19-21 | Ore turning and storage, two-stage lift |
| 21-24 | Extension and sideways slides, 3-axis arm |
| 24-27 | Video link mount, wiring layout and microswitches |
| 27-30 | Pump control board, main controller and IMU board |
| 30-34 | Firmware structure, differential joint control and custom controller |
| 35-38 | Vision for ore orientation (YOLOv5 on Jetson TX2) |
| 38-39 | One-button actions, operator UI and status light bar |
| 40-46 | Test records |
| 46-49 | Version history and problem-solution table |
| 52-54 | Post-season review: goals against results, lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
