# Beijing University of Technology PIP Team: RMUC 2024 Season Plan

<!-- source: https://bbs.robomaster.com/article/9556 -->
<!-- section: team-admin/season-plans -->
<!-- about: PIP team's RMUC 2024 season plan: designs for every robot type, a custom controller comparison, supercapacitor plans, team roles and a 110,000 yuan budget. -->

105-page season plan by the PIP team for RMUC 2024, dated December 2023. It covers rule analysis, designs for every robot type, staffing, budget and publicity. These are plans, not match-proven results, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/07/000018bssbz9909leble5e.attach/%E5%8C%97%E4%BA%AC%E5%B7%A5%E4%B8%9A%E5%A4%A7%E5%AD%A6%20PIP%E6%88%98%E9%98%9F%20%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/9556) · 105 pages · PIP, Beijing University of Technology · 2024

## Key points

- Team context: 2023 was its first in-person RMUC and it stopped at the top 32 of the northern regional. The 2024 minimum goal was one full match win; the top goal was the national top 32. It had an 11-person core committee, 10 other full members and an 80 m2 lab.
- Admitted mistakes: weak recruiting and training left one member responsible for a whole robot, early planning was unrealistic, and exams overlapped the regional. Few people and missing supplies hurt inspection and the first match.
- Balancing infantry: the magazine target is 450 projectiles (about 400 used in a good match plus 50 spare), mounted low on the yaw axis to cut inertia. Tests include 50 straight jumps onto a 150 mm step and spread under one small armor plate at 7 m.
- Balancing infantry reliability: replace UART with CAN plus RS485, separate power from signal wires, shield signal wires and add an independent watchdog. LQR replaces the 2023 PD control, with anti-slip control because the robot tripped on projectiles in 2023.
- Engineer: grippers are dropped because they cannot reach gold ore in the narrow 2024 channels. The new design is a 5-axis SCARA-like arm with a suction cup on a two-stage belt lift. Lift, forward extension and chassis motion bring it to 8 degrees of freedom, aimed at level 5 ore exchange.
- Custom controller: a table compares five concepts by pros, cons and cost, from under 1,000 to about 3,000 yuan. The team chose a DELTA parallel arm with a 3-axis gimbal: encoders do not drift, and motors can re-center it and may later give force feedback.
- Sentry: the 2023 robot had no usable autonomous navigation. The 2024 plan uses a MID360 LiDAR, FAST-LIO2 and ROS2 NAV2 on an x86 computer, with PID path tracking and a motor-current power model for the 100 W chassis limit.
- Drone: a full redesign with inverted propellers, a one-piece carbon fiber guard and a central 500-projectile magazine that keeps the center of mass steady. Four TB48S batteries give 48 V, stepped down to 24 V for the gimbal.
- Supercapacitor: with the old board, the capacitor sat in parallel with the chassis, so ESCs could not start at low charge. The new plan uses one bidirectional buck-boost converter between the capacitor and the power bus, with an STM32G474 and UCC27211 drivers.
- Coupling lesson: flange couplings held by one M3x30 grade 12.9 screw needed frequent replacement; a broken screw could get stuck and ruin the motor. The new clamping coupling needs periodic tightening but is narrower and less likely to fail.
- Budget: the stated total is over 110,000 yuan, but the listed items add up to 94,360. Robot costs exclude parts in stock. Travel takes 40,000, engineer 13,000, infantry 9,300 (both types), drone 7,100, sentry 5,000, dart 4,860, radar station 4,000 and hero 2,600.

## Where to look

| Pages | Topic |
|---|---|
| 6-13 | Team status, goals and 2023 review |
| 14-24 | 2024 rule changes and infantry plan |
| 24-31 | Balancing infantry: targets, design, parts |
| 32-36 | Hero: lob shot gimbal and ammo feed |
| 36-45 | Engineer: arm, lift, chassis, parts list |
| 45-51 | Sentry: navigation, decision, power control |
| 51-59 | Drone: frame, gimbal, power supply |
| 59-66 | Dart and dart launcher, schedule |
| 66-70 | Radar station: detection and positioning |
| 70-71 | Robot status light module |
| 71-76 | Custom controller comparison and choice |
| 76-79 | Auto-aim and vision plans |
| 79-85 | Supercapacitor, boards, couplings, ADRC |
| 86-94 | Team roles and member requirements |
| 95-100 | Resources, tools, cost control, budget |
| 101-104 | Publicity and sponsorship |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
