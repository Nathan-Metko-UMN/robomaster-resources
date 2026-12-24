# Shanghai University SRM: RMUC 2024 Season Plan

<!-- source: https://bbs.robomaster.com/article/9579 -->
<!-- section: team-admin/season-plans -->
<!-- about: Shanghai University SRM's RMUC 2024 season plan, with acceptance tests, schedules and costs per robot, plus budget and lessons from 2023. -->

Season plan by the SRM team of Shanghai University for RMUC 2024, dated November 2023. It covers goals, rule analysis, per-robot requirements and schedules, staffing, budget and publicity. These are plans, not results, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/12/215919zys8e406elkjer6j.attach/%E4%B8%8A%E6%B5%B7%E5%A4%A7%E5%AD%A6-SRM-%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9579) · 74 pages · SRM, Shanghai University · 2024

## Key points

- Work is split into modules (mecanum chassis, omni chassis, 17 mm gimbal and so on) instead of whole robots, moving to robot-based groups mid-season. Last year's robot-based groups overloaded leaders and left members unwilling to help other groups.
- The 2023 balancing infantry took about 17,000 of the 47,000 RMB spent on infantry and never played. The team blames poor mechanical-control communication and 3508 gearbox backlash, and says MF9025 motors should have been used.
- For 2024 they do not rely on balancing infantry. They plan a mecanum infantry for ramp jumps and an omni-wheel one small enough to spin inside the tunnel; the omni chassis and 17 mm gimbal are shared with the sentry.
- Mecanum infantry acceptance tests: 50 step descents, 50 ramp jumps and 50 climbs of a 20 degree slope in a row, plus surviving a wall impact after a 3 m run-up within the power limit. The 17 mm gimbal must fire 500 rounds at 8 per second without a jam.
- They hand-counted lob shots at the base in 2023 national finals matches played under pressure. Dalian Jiaotong averaged about 16%, SUSTech about 17%, and Shanghai Jiao Tong hit 7 of 10, so SRM chose a mobile ground-fighting hero instead.
- Hero gimbal targets, over 10 groups of 5 shots: at least 80% overall on the outpost from the sniping point, and at least 90% on spinning armor from the ring highland buff point.
- The engineer pairs a gantry with a robot arm and suction cups, because the 2024 resource island has a narrow, semi-enclosed opening. Targets: a level 4 ore exchange within 30 s and three silver ores within 15 s. A custom controller is also planned.
- The drone parts list totals about 17,200 RMB: four 7210 motors, ESCs, folding propellers, a DJI A3 flight controller, Guidance, carbon parts and CNC work. If firmware blocks Guidance, they fall back to attitude mode.
- Dart plan: fire one dart 50 times at fixed settings to measure spread and speed variance, then reach at least 90% hits on the outpost over 20 groups of 4. Tail fins attach by dovetail so broken ones swap quickly. Guided darts are postponed.
- The 2024 budget is 136,000 RMB, including 60,000 for travel, 20,000 for infantry and 17,000 for the drone. In 2023 the drone cost 18,799 RMB against a 5,000 budget. Cost controls include stricter drawing review before machining.
- Control code had lived only on the DJI C board in Keil, versioned as dated zip files and different on every robot. The plan moves high-level code to a Mac mini onboard computer with Git and one shared architecture, keeping the DJI board for low-level control.

## Where to look

| Pages | Topic |
|---|---|
| 5-11 | Team resources, 2023 results, technical goals, open-source references from other teams |
| 12-14 | How projects are chosen, planned and tracked |
| 15-18 | Lessons from 2023, 2024 rule analysis, module split |
| 18-30 | Infantry: mecanum chassis, omni chassis, 17 mm gimbal |
| 30-38 | Hero: lob shot hit-rate analysis, chassis, gimbal |
| 38-45 | Engineer: requirements, schedule, motor costs |
| 45-50 | Drone: requirements, schedule, parts list and prices |
| 51-56 | Dart and dart launcher: test criteria, schedule, costs |
| 56-57 | Operator UI and control software architecture |
| 58-64 | Team structure: roles, duties, headcount |
| 65-67 | 2023 spending against budget, 2024 budget |
| 68-73 | Publicity targets, recruiting timeline, sponsorship |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
