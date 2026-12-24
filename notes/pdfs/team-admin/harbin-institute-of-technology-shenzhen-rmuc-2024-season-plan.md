# Harbin Institute of Technology (Shenzhen) RMUC 2024 season plan

<!-- source: https://bbs.robomaster.com/article/9578 -->
<!-- section: team-admin/season-plans -->
<!-- about: HIT Shenzhen's RMUC 2024 season plan, with measurable targets for each robot, frank lessons from failed 2023 projects, and a budget. -->

55-page season plan by the Nangong Xiaoying team of HIT Shenzhen, published December 2023 for RMUC 2024. It covers goals (at least a national top 8 finish), lessons from 2023, robot targets, team structure, budget and publicity. It relies on 2024 rules, which later seasons changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/11/203602rpha52dl3pgxdwd2.attach/%E5%93%88%E5%B0%94%E6%BB%A8%E5%B7%A5%E4%B8%9A%E5%A4%A7%E5%AD%A6%EF%BC%88%E6%B7%B1%E5%9C%B3%EF%BC%89%E5%8D%97%E5%B7%A5%E9%AA%81%E9%B9%B0%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9578) · 55 pages · Nangong Xiaoying, Harbin Institute of Technology (Shenzhen) · 2024

## Key points

- Failed project: a pneumatic 17 mm shooter for infantry. It reached only about 10 Hz, needed very precise assembly and air sealing, and was a poor fit for a robot that gets bumped and jumps ramps. The team says it chased theoretical accuracy, overlooked mobility and reliability, and planned time and people badly.
- 2023 infantry shooter results fell short: 85-90% hits on a small armor plate at 10-12 m against a 95% goal, and 16 Hz steady fire against a 25 Hz goal. They blame loose test plans, assembly precision, empty feeder wheel slots and jams from the feeder and magazine design.
- 2024 17 mm shooter targets: 25 Hz without jams, 30 m/s within 0.3 m/s, 100% hits on a still small plate at 8 m and 95% at 10 m, with little spread change over 3,000 rounds. Printed nylon-fiber short barrels wore out, so they planned longer machined barrels.
- Infantry targets: cut the chassis from 22 kg to 18-21 kg, fit it in about 550 x 450 mm to pass the tunnel, pitch from -25 to 40 degrees, and carry at least 500 projectiles. The plan covers both a new swerve chassis and an improved omni wheel chassis.
- Auto-aim target: over 50% hits within 4 m against moving and spinning robots, while firing above 8 Hz at balancing infantry, 10 Hz at other robots and 12 Hz at heroes. The code builds on the previous season's ROS2 framework.
- Hero plan: drop from 26 kg to 20 kg, shrink to fit the tunnel, and jump ramps with 100% success in tests. Single-stage friction wheels stay the main design for low weight and known tuning, aiming for 100% hits on the outpost at 8 m and 80% on the base at 12 m. Pneumatic and bow-like launchers are side research.
- Engineer plan: a separate precise mechanism for gold ore, an arm able to do level 5 ore exchange, and a custom controller as backup when vision fails. They estimate semi-automatic control needs at least four cameras, two lidars, a network switch and two small computers.
- Sentry plan: swerve chassis, bottom ammo feed, about 1,000 preloaded projectiles, and Ethernet between computers after repeated communication faults in 2023. Work is ranked from a simple patrol fallback up to a full decision tree with safe defaults.
- Dart plan: extension-spring launcher with an open launch well, lidar-based self-aiming within 5 s, speed error under 0.25 m/s and spread under 240 mm. Goal is 2 of 4 hits on the fixed target in over 80% of rounds.
- Money: 2023 materials and tools cost about 420,000 yuan, over 30,000 above budget, plus 70,000 for travel. Causes were rushed first designs, repeat machining orders and lost tools. Fixes include extra drawing reviews, a shared inventory and one toolbox per project lead. The 2024 budget is 230,000 yuan.
- Management lessons: the 2023 season lacked a clear goal, and some new members left after getting little attention. For 2024, newcomers start on small projects the team really needs before joining a robot group, and each project lead writes a plan with deadlines so someone else can take over.

## Where to look

| Pages | Topic |
|---|---|
| 6-8 | Team size, goals and how progress is tracked |
| 9-12 | Lessons from 2023, including failed shooter projects |
| 12-16 | 2024 rule analysis by robot |
| 16-20 | Infantry requirements, hardware diagram, schedule |
| 21-22 | Hero requirements and schedule |
| 23-26 | Engineer rule table, requirements, schedule |
| 27-29 | Sentry priorities, design choices, schedule |
| 29-30 | Drone plan |
| 30-32 | Dart system targets and design |
| 32-33 | Radar station and custom controller |
| 33-34 | Shooter tests and longer-term research |
| 35-39 | Team structure and role descriptions |
| 40-42 | Spending review, resources, 2024 budget |
| 43-50 | Publicity targets, recruiting events, merchandise |
| 51-53 | Sponsorship plan |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
