# Yunnan University Future: RMUC 2024 season plan

<!-- source: https://bbs.robomaster.com/article/9547 -->
<!-- section: team-admin/season-plans -->
<!-- about: Yunnan University's 2024 season plan, with frank 2023 lessons, plans for every robot, an equipment inventory, a budget and sponsor tiers. -->

A 91-page season plan by the Future team of Yunnan University, dated December 2023, for the RMUC 2024 season. It covers last season's failures, plans for every robot, staffing, budget and sponsorship. It describes plans, not test results, and its rule analysis applies to 2024 only.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/06/182550vaem9k9gh2iajaas.attach/%E4%BA%91%E5%8D%97%E5%A4%A7%E5%AD%A6-Future-%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9547) · 91 pages · Future, Yunnan University · 2024

## Key points

- The team admits it failed the 2023 complete-form review. It blames school-only funding that arrived too late, no purchasing process, and parts lost or broken before use. For 2024 it set purchasing rules and counts and stores all parts on arrival.
- 2023 supercapacitor board: a commercial bidirectional DC-DC module (27.5 A max) under an STM32F4 control board. The CAN chip was powered from the chassis supply, so when the chassis locked, the capacitors could no longer be controlled. The CAN supply was changed.
- In the same design, capacitor discharge suppressed battery output. The fix was a second DC-DC module, with battery and capacitors both raised to 26 V and sharing load 1:1. For 2024 they plan to fix uncontrolled discharge, try a 1:x ratio, and replicate Shenzhen University's open-source board.
- Omni wheel infantry plan: about 500 projectiles, ammo feed separated from the pitch axis, a cross-shaped frame instead of the old # layout, and a lowered pitch motor to fit the new tunnel. 3508 motors drive the friction wheels. It is the team's first omni wheel infantry.
- Balancing infantry plan: direct drive instead of wheel-legged to save money, with a 450 x 450 mm chassis (units assumed) and 430 height limit so it uses the tunnel instead of jumping steps. Control is LQR, which the team says it had never used.
- Hero plan: center ammo feed driven through an outer ring gear, bearings at likely jam points, independent suspension, a step-climbing mechanism, heavier friction wheels, and a servo-tilted video link with a scope for lob shots. The 2023 hero was too heavy and slow under its power limit.
- Engineer plan: separate mechanisms for taking ore (rear) and exchanging it (front), with timing belt storage between them. Parts budget is 17,600 (RMB implied), led by arm rotation at 4,500. The 2023 robot did level 3 exchange fairly reliably and could reach level 4.
- Sentry plan: omni wheels replace a heavy swerve chassis, and two independent gimbals replace parallel twin barrels that hit poorly and had one target. Multi-line LiDAR fused with inertial and visual odometry is meant to fix 2023 position errors on slopes (single-line LiDAR) and in fast spinning (odometry and IMU).
- Drone lessons from 2023: six batteries hurt weight and layout, PLA joints on the safety rod broke repeatedly, and propeller guards bent and were too low. The 2024 plan uses four batteries, a feeder wheel on the gimbal, a 500-round magazine under the body and quick-release arms.
- Budget: about 205,000 RMB, with 65,000 from the provincial science museum and 140,000 from the university. About 60,000 was already spent on parts and materials, 20,000 is planned for robot work in early 2024, and about 80,000 for travel.

## Where to look

| Pages | Topic |
|---|---|
| 5-9 | Season goals, team building, sentry and supercapacitor targets |
| 10-13 | Lessons from the 2023 robots |
| 14-17 | 2024 rule analysis by robot |
| 18-23 | Mecanum and omni wheel infantry plan |
| 24-32 | Balancing infantry and supercapacitor options |
| 33-36 | Hero plan and schedule |
| 37-40 | Engineer plan, schedule and parts budget |
| 41-48 | Sentry plan, schedule and skills needed |
| 49-53 | Drone plan and schedule |
| 54-55 | Dart and dart launcher plan |
| 56-58 | Radar station plan |
| 59-61 | Operator interface and technical reserves |
| 62-76 | Team structure, duties and recruiting numbers |
| 77-80 | Equipment inventory and budget |
| 81-85 | Publicity plan and media numbers |
| 86-90 | Sponsorship plan and sponsor tiers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
