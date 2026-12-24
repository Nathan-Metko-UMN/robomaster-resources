# Beiji (North Pole) Team 2024 RMUC Season Plan, SMBU and CUHK-Shenzhen

<!-- source: https://bbs.robomaster.com/article/9569 -->
<!-- section: team-admin/season-plans -->
<!-- about: First-time RMUC team's 2024 season plan with design choices for every robot, recruit training, tool inventory, budget lessons and sponsorship offers. -->

Season plan published in December 2023 by a young two-school team entering RMUC for the first time. It covers every robot, team structure, training, tools, budget and sponsorship. These are plans, not test results. Rules are from 2024; pages 14-15 also keep outdated 2023 engineer text.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/09/170916pffyqfwtw6s68s6d.attach/%E6%B7%B1%E5%9C%B3%E5%8C%97%E7%90%86%E8%8E%AB%E6%96%AF%E7%A7%91%E5%A4%A7%E5%AD%A6%20%E9%A6%99%E6%B8%AF%E4%B8%AD%E6%96%87%E5%A4%A7%E5%AD%A6%EF%BC%88%E6%B7%B1%E5%9C%B3%EF%BC%89%20%E5%8C%97%E6%9E%81%20%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9569) · 96 pages · Beiji (North Pole) team, Shenzhen MSU-BIT University and CUHK-Shenzhen · 2024

## Key points

- Starting position: 40+ members (16 core), joint funding of 400,000 yuan from two schools, and over 300 square meters of space. Strengths are vision and algorithms; the admitted weaknesses are no knowledge handover from earlier members and little accumulated technology.
- Hero: built around accurate lob shots plus ramp jumps. Targets are muzzle speed variation of about 0.2 m/s either way, a base hit within 5 rounds on average and 15 rounds of continuous fire. Pitch moves to a lead screw to avoid motor overload; ammo feed becomes center feed.
- Engineer: a small 4-axis y-r-p-r arm with suction cup, a chain-driven double-lift and a two-stage linked lateral slide with 910 mm or more of travel. The slide is sized that way because the chassis loses power during ore exchange.
- Infantry: a smaller mecanum chassis meant to fit the new tunnel. Targets are 20 Hz fire with spread inside one small armor plate at 5 m. Friction wheel speed is corrected using a fitted motor temperature curve.
- Balancing infantry: compares five layouts and picks wheel-legged for active suspension and jumping, despite costly joint motors and complex control. Plan uses LQR and VMC, four A1 joint motors, two 9025 wheel motors and a chassis under 20 kg.
- Sentry hardware: omni wheels replace mecanum because the power limit fell from 150 W to 100 W and swerve was judged immature. Two barrels fire together from one gimbal, fed by two center-feed paths sharing one feeder wheel, with the magazine in the chassis.
- Sentry navigation: MID360 LiDAR, FAST_LIO, ground segmentation, pointcloud_to_laserscan and Nav2 on ROS2. DWB was chosen over TEB because it suits omnidirectional motion. A state machine is the stable decision option, with reinforcement learning tried in parallel.
- Drone: four-axis frame with Hobbywing X6P drives, 24-inch propellers, A3 flight controller and TB48 batteries at 48 V. Motors are mounted inverted to bring the propeller plane nearer the center of mass. The magazine moves into the center plate to save space.
- Dart: friction wheel launcher, plus a guided dart steered by servo-driven fins using a gyro and camera. Radar station: Livox AVIA LiDAR and a Hikvision camera, calibrated together, with two-stage neural network detection to place robots on the minimap.
- 2023 problems: poor time estimates, members lost to exchange programs, weak communication, lost fasteners and drawing errors. Fixes: 3D-printed checks before machining, peer drawing review and leader approval for purchases. One project manager now covers sponsorship, finance and school liaison.
- Recruit training is concrete: mechanical recruits get SolidWorks and common parts, then a 2.5-hour exam in week 3. Embedded recruits take a C test, then three weeks of 8051 or STM32 plus PCB design, ending in a test of about 2 hours and an interview.

## Where to look

| Pages | Topic |
|---|---|
| 4-7 | Team status, goals and 2023 lessons |
| 8-13 | Hero robot plan |
| 13-26 | Engineer: mechanism comparison, arm, vision |
| 26-31 | Infantry plan |
| 31-37 | Balancing infantry: layout comparison and plan |
| 38-46 | Sentry: chassis, gimbal, navigation, decisions |
| 46-52 | Drone plan |
| 52-57 | Dart and dart launcher plan |
| 57-60 | Radar station plan |
| 60-61 | Operator UI and robot-to-robot messages |
| 62-68 | Technology readiness by group |
| 69-74 | Team structure and role descriptions |
| 75-81 | Recruiting, training and operator selection |
| 82-84 | 2023 spending, waste and risk table |
| 85-89 | Funding, tool inventory and suppliers |
| 90-95 | Publicity and sponsorship plan |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
