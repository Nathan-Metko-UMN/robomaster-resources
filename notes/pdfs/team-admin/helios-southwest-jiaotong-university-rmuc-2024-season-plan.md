# Helios (Southwest Jiaotong University) RMUC 2024 Season Plan

<!-- source: https://bbs.robomaster.com/article/9565 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2024 season plan from Southwest Jiaotong University's Helios team, covering all robots, ROS2 migration, sentry navigation, budget and team management. -->

77-page RMUC 2024 season plan by the Helios team of Southwest Jiaotong University, dated December 2023. It covers every robot, technical groundwork, team structure, budget and publicity. It relies on 2024 rules, which later seasons changed. The operator interface section (page 44) is still template text.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/07/233214ijzz8cgbtbb2t5pu.attach/西南交通大学%2BHelios%2B赛季规划文档.pdf) · [Forum post](https://bbs.robomaster.com/article/9565) · 77 pages · Helios, Southwest Jiaotong University · 2024

## Key points

- Main technical bet: move robot logic from the microcontroller to ROS2 on the onboard computer. The STM32 keeps motor PID and safety handling, because the team had no real-time fix for Linux. The link is serial, using ROS2 Control, and the sentry goes first.
- Infantry: the balancing robot must fit the tunnel and jump a 150 mm step, with LQR control first checked in a Simulink and Webots simulation. Swerve is new for the team this season and is planned with ADRC gimbal control. All types need larger magazines because the 2024 rules cap resupply at 400 rounds.
- Sentry navigation: wheel odometry is dropped because omni wheels slip on slopes. The plan is fast_lio2 with a Livox Mid360, DLL relocalization instead of AMCL (ICP worked but used too much compute), and a lighter TEB-based controller.
- Sentry path planning swung between two routes because moving obstacles stayed in the global costmap after the robot left. The planned fix is to take the dynamic obstacle layer out of the global costmap. Decisions move from if-else code to a behavior tree.
- Sentry faults admitted from last season: referee module going offline, muzzle speed over the limit, a CAN wire torn out in a match, and yaw bearing play. Fixes include a crossed roller bearing and an LK 9025 motor in place of the GM6020. Auto-aim hit rate target is 50-60%.
- Auto-aim: classic vision found armor plates out to 7-8 m but often lost them near that limit. The team fixes plate pitch and roll, then searches for yaw by reprojection error, an idea credited to Shanghai Jiao Tong University. Neural networks are planned for long range.
- Hero targets: hit one armor plate at 12 m, 90% trajectory repeatability, and 10 m lob shot spread under 70 x 80 mm. The gimbal aims for 50 degrees up and 40 degrees down.
- Engineer: a gantry plus medium arm was chosen over one large arm, since linear axes ease ore pickup, exchange and control. It uses suction cups, stores two ores, and pairs vision alignment (PnP, moveit2) with a custom controller for final adjustment.
- Dart and radar station: the dart launcher uses two-stage friction wheels, stepper motors and a 41-45 degree pitch range. The radar station keeps one camera, finds robots first and then their armor plates, runs on TensorRT, and adds SORT-type tracking with an extended Kalman filter.
- Supercapacitor design: four-switch Buck-Boost power limiter at 125 kHz, synchronous Boost stage at 250 kHz, STM32F334 controller, and passive plus flying-capacitor balancing. Power is limited in both the main controller and the capacitor board.
- Budget is about 200,000 RMB: 50,000 owned or sponsored, 60,000 new development, and 80,000-90,000 travel and activities. New spending per ground robot is 6,000-8,500 RMB. Recruiting goal: about 24 new members, 60% retention, ten weeks of training, then a test project.
- Management lessons: progress relied on self-motivation, handover documents were thin, equipment went missing (theft suspected), some machining drawings had errors, and late invoices tied up cash. Responses include purchase approvals, monthly cost reviews and a Feishu knowledge base.

## Where to look

| Pages | Topic |
|---|---|
| 8-9 | Last season's lessons and 2024 rule analysis |
| 10-14 | Balancing infantry |
| 14-17 | Mecanum infantry |
| 18-22 | Swerve infantry |
| 22-24 | Hero |
| 24-29 | Engineer |
| 29-35 | Sentry |
| 36-39 | Drone |
| 39-42 | Dart system |
| 42-44 | Radar station |
| 45-48 | Mechanical and embedded groundwork, supercapacitor, practice power rune |
| 48-52 | Vision groundwork, simulator, auto-aim |
| 52-56 | Sentry navigation, hero and engineer vision |
| 57-64 | Team structure, recruiting, culture |
| 65-70 | Equipment list, budget, cost control |
| 71-76 | Publicity and sponsorship |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
