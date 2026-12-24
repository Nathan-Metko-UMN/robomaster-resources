# Shanghai University SRM: 2023 RMUC season plan

<!-- source: https://bbs.robomaster.com/article/9220 -->
<!-- section: team-admin/season-plans -->
<!-- about: Full 2023 RMUC season plan from Shanghai University's SRM team, with robot targets, budgets, schedules, roles and team rules. -->

An 88-page season plan by Shanghai University's SRM team for RMUC 2023, dated December 2022. It covers goals, rule reading, every robot, staffing, budget and team rules. It is a plan, not a results report, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/18/114637zwwhvzu0iinieu0w.attach/%E4%B8%8A%E6%B5%B7%E5%A4%A7%E5%AD%A6SRM%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9220) · 88 pages · SRM, Shanghai University · 2023

## Key points

- Priorities: engineer and balancing infantry come first, because ore income now buys more and the balancing infantry was not weakened. Hero, mecanum infantry, drone, dart and sentry are second; radar station is last.
- Goals: at least top 4 at a University League stop and top 8 at the RMUC regional; ideally a League stop win and top 16 at national finals.
- Infantry targets: 25 Hz fire rate, projectile contact on the friction wheels within 0.2 mm, 98% hits on a small armor plate within 5 m, and power rune activation in 6 (small) or 7 (large) shots. Hero target at 3 to 5 m: 80% hits on a spinning outpost and 95% on a still one.
- The 2023 sentry is a full redesign: one gimbal instead of two, magazine moved low, slip ring for 360 degree yaw, and LiDAR SLAM with ROS. The team only expected basic patrol-zone defense in 2023 and a mature robot in 2024.
- Engineer plan: suction cups replace the claw, with a two-stage lift (200 to 1000 mm), a two-stage forward extension and a multi-motor head for pitch and roll. The team credits other schools for the suction cup and lift ideas.
- The old dart launcher was unstable, and its yaw, driven directly by a GM6020, was not precise enough. The new one uses an M3508 turning a lead screw for about 8 degrees each way, plus suction cups on the base.
- Dart targets: two darts within 15 s, at least 18 m range to reach the outpost, then 26 m to reach the base.
- Supercapacitor history: version 1 (buck-boost) had unstable output voltage. Version 2 matched output to input voltage and used higher-power MOSFETs. Version 3 is a new in-house board aiming for 300 W peak discharge.
- Robot budgets in yuan: infantry 23,800 (including a 10,000 NVIDIA AGX), sentry 20,500, hero 19,000, engineer 25,000, radar station 11,000, dart 6,000, drone 5,500 with many parts reused. The season total is about 120,000.
- Cost control: prototypes use laser-cut sheet and 3D-printed parts before carbon fiber and machined parts. Each purchase passes three checks (project lead, group lead, finance), and leftover parts are logged in a database.
- Tracking progress only online in Feishu failed: updates came late and members resented it. The team simplified the form and added a To-Do/Done sticky-note board in the lab, which also replaced paper sign-in sheets.
- Meetings used to run three hours with nothing remembered, so each one now has an agenda and notes. Technical and robot groups each meet at least once a week.
- Recruiting moved from a written test plus interview to an interview plus a group project. New members start as reserves, can move up to a middle tier after winter camp, and must be able to debug one technical area of a robot alone to become full members.
- Damage rule: members pay 50% of the price for lab items worth 30 yuan or more broken through misuse, and 100% for lost items. Charging batteries and hot soldering irons may never be left unattended.

## Where to look

| Pages | Topic |
|---|---|
| 6-7 | Season goals and how they are tracked |
| 14-16 | 2023 rule changes and robot priority table |
| 16-20 | Mecanum and balancing infantry: targets, budget, schedule |
| 21-25 | Sentry redesign, budget and schedule |
| 25-29 | Hero requirements, budget and schedule |
| 29-31 | Engineer mechanisms, budget and schedule |
| 32-35 | Dart and dart launcher |
| 35-39 | Radar station and drone |
| 39-41 | Custom operator UI plan |
| 41-44 | Shared technology (shooter, power, gimbal, supercapacitor, auto-aim) and main tasks by group |
| 45-53 | Team structure, role descriptions and staffing |
| 54-57 | Recruiting timeline and training plans by group |
| 58-68 | Equipment lists, workspace, software and progress tracking |
| 68-73 | Open-source reference list, budget, purchasing and cost control |
| 74-78 | Publicity plan and sponsor benefits |
| 79-87 | Team rules: reviews, meetings, promotion, purchasing, safety |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
