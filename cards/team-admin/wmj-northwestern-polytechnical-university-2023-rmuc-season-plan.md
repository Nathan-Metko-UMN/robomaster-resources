# WMJ (Northwestern Polytechnical University) 2023 RMUC season plan

<!-- source: https://bbs.robomaster.com/article/9213 -->
<!-- section: team-admin/season-plans -->
<!-- about: Full 2023 season plan from team WMJ with design trade-offs for every robot, training schedules, team rules and tool use. -->

A 126-page season plan by team WMJ for RMUC 2023, dated December 2022. It covers every robot, tech readiness, team structure, training, budget, publicity and team rules. It rests on the 2023 rules, which later seasons changed, and most budget amounts are blanked out.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202301/16/210648k515z5grcannc5a1.attach/西北工业大学%2BWMJ战队%2B规划文档.pdf) · [Forum post](https://bbs.robomaster.com/article/9213) · 126 pages · WMJ, Northwestern Polytechnical University (Xi'an) · 2023

## Key points

- After losing schedule control in 2022, the team added an internal review before winter break. A robot group that fails it loses half of its official member slots and must rework its design and schedule.
- Hero: they chose ground attack over lob shots as the main role. Targets are about 20 kg, at least 45 degrees of pitch and 10 m spread within a small armor plate, using a cable-linked adaptive suspension.
- Engineer: a small yaw-yaw-roll-pitch arm (y-y-p-r in the comparison table) with a suction cup was picked because it keeps the full 1000 mm height for catching falling ore. A two-stage lateral slide of 910 mm or more covers ore exchange poses while the chassis is unpowered.
- Infantry targets: chassis under 14 kg, 7 m spread within one small armor plate, and at least 22 Hz fire rate. Muzzle speed is held by fitting friction wheel speed against motor temperature.
- Balancing infantry: after comparing plain two-wheel, moving-mass, coaxial mecanum and wheel-legged designs, they chose a wheel-legged robot with serial legs instead of parallel legs. The parts list has 4 MG8016 and 2 MS9025 motors, and control uses LQR and VMC.
- Sentry: omni wheels were chosen for fast spinning at a given power, on a round chassis with bottom ammo feed for about 750 projectiles. A simpler upper and lower twin-gimbal layout is tested before a riskier shared-yaw layout.
- Sentry navigation: 2D Cartographer with a single-line LiDAR and ROS 2 Navigation2 is the baseline. RGB-D visual SLAM is developed in parallel, since the 3D methods they tested were not yet fit for matches.
- Drone and dart: the drone swaps 3508 friction motors for T-Motor F80 Pro to save gimbal weight. The guided dart uses a momentum wheel, a gyro and a camera tracking the green guide light.
- Tech readiness tables rate each skill. The 3508-in-hub mecanum wheel and in-house infantry main controller are rated mature, while swerve chassis and hitting rotating targets are rated immature.
- Recruit training is laid out by week. Mechanical has 4 weeks plus a 3-week design task, embedded control ends with a test of about 8 hours, and vision covers C++, Linux, OpenCV, control and ROS 2.
- The team is moving from QQ chat to Feishu for goals, tasks, calendar and attendance. Technical members owe at least 12 hours a week in term time and 10 hours a day in holiday training.
- Funding is over 400,000 RMB a year with no steady sponsor. The budget review found too much spent on custom machining compared with standard parts, and too much on bought modules compared with in-house ones.

## Where to look

| Pages | Topic |
|---|---|
| 5-7 | Team situation, season goals and internal mid-term review |
| 15-21 | 2023 rule reading and hero robot plan |
| 21-33 | Engineer: mechanism comparison tables, arm choice, schedule |
| 33-37 | Infantry targets, improvements and resources |
| 38-44 | Balancing infantry: comparison of four technical directions |
| 44-52 | Sentry: chassis, gimbal, mapping and navigation choices |
| 52-60 | Drone and dart system plans |
| 60-65 | Radar station, operator UI, robot-to-robot communication |
| 65-71 | Technology readiness tables by group |
| 71-77 | Team structure, roles and headcount |
| 77-87 | Recruiting, weekly training plans and operator training |
| 88-93 | Tool and equipment inventory, machining suppliers |
| 93-100 | Collaboration tools: Gitee, Nutstore, Feishu |
| 100-105 | Reference links by robot, then budget analysis |
| 106-113 | Publicity calendar and sponsorship packages |
| 114-126 | Team rules: attendance, meetings, penalties, project groups, purchasing |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
