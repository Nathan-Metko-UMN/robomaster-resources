# Horizon team (North China University of Science and Technology) RMUC 2022 season plan

<!-- source: https://bbs.robomaster.com/article/8722 -->
<!-- section: team-admin/season-plans -->
<!-- about: Horizon's RMUC 2022 season plan with design choices for each robot, training schedules, review stages, funding and team rules. -->

A 124-page season plan from December 2021 by the Horizon team for RMUC 2022. It covers rule reading, plans for each robot, team structure, training, tools, money and internal rules. It describes plans, not test results, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/08/131042gb28bkn3e35vvt35.attach/%E5%8D%8E%E5%8C%97%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6-Horizon%E6%88%98%E9%98%9F-2022%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/8722) · 124 pages · Horizon, North China University of Science and Technology · 2022

## Key points

- The team set a target of top 8 in China and a floor of top 32. It lists 20 team members, 3 teachers and 3 advisors, and wants about 30 core members plus a reserve of 10 per group.
- Larger bumpy-road areas drive most 2022 choices: better chassis damping, lower and balanced gimbals, gyro-based gimbal stabilization and cascaded PID loops.
- Infantry: the mini PC moves onto the gimbal because slip ring wear made the camera link unreliable. Ammo feed parts become interlocking fiberglass plate, which the team finds more precise than 3D prints.
- Swerve infantry was still unsolved: steering was too slow for the operator, and giving steering more power made driving too slow. The plan states that no fix had been found yet.
- Hero: motors embedded in the wheel modules save chassis space, and mecanum wheels are fixed axially at both ends to stop them splaying outward. An M2006 motor holds the projectile before the friction wheels to prevent accidental shots on bumps.
- Sentry: two gimbals stacked vertically on the rail, timing belt drive, 45A polyurethane drive wheels and gas springs to recover energy at the rail ends. When one gimbal sees a target it alerts the other.
- Engineer: two M3508 motors drive a chain lift. It rises 100 mm for ore exchange and 200 mm for the small resource island, and is meant to reach a height of 1000 mm to catch ore in the air. Hero ammo resupply was dropped because it worked poorly in 2021.
- Dart: launcher angle set by GM6020 motors, gravity loading, and a magnetic base to hold the launcher still. Guidance is planned on a Raspberry Pi Zero, with OpenMV also on the parts list.
- Radar: classic vision first with a neural network as support, because lighting and robot looks change. It pairs a short and a long lens to cover near and far targets.
- Training runs from October by group. Embedded recruits go from C and the 51 microcontroller to STM32, then CAN and motor control by February, and read a full robot's code in March.
- Attendance is strict: 50 hours a week by fingerprint clock, and two short weeks in a row mean removal. Late weekly reports bring a warning first, then chores and a written self-review, and finally removal.
- Funding listed: about 20,000 yuan from past prizes, 20,000 to 30,000 from the college and 10,000 to 50,000 in sponsor support, mainly purchase discounts. Leftover motors, ESCs and similar stock are valued at 180,000 yuan.

## Where to look

| Pages | Topic |
|---|---|
| 5-9 | Team culture, season goals and technical targets |
| 10-11 | Reading of the 2022 rule changes |
| 12-19 | Infantry plan |
| 19-26 | Hero plan |
| 26-32 | Sentry plan |
| 32-38 | Engineer plan |
| 38-44 | Dart system plan |
| 44-47 | Radar station plan |
| 47-49 | Current skills and gaps by technical group |
| 50-60 | Team structure and role descriptions |
| 60-69 | Recruiting and training schedule by group |
| 69-73 | Team culture and knowledge handover |
| 74-78 | Funds, leftover parts and workshop tools |
| 78-88 | File, code and project management tools |
| 88-97 | Budget process, publicity and sponsorship |
| 98-101 | Team charter: goals, member duties and rights |
| 101-110 | Design review stages and progress tracking |
| 110-123 | Safety, meeting, attendance, spending and lending rules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
