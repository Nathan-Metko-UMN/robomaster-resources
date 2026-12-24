# South China Normal University PIONEER: RMUC 2023 season plan

<!-- source: https://bbs.robomaster.com/article/9232 -->
<!-- section: team-admin/season-plans -->
<!-- about: A 97-page 2023 season plan with 2022 robot failure lists, design targets, training plans, funding figures and team management rules. -->

Full 2023 season plan by team PIONEER of South China Normal University, dated December 2022: robot plans, training, money and team rules. It relies on the first 2023 rule draft; later seasons changed the rules, so its failure lists and management systems have aged best.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/21/214232sai89m9nerzsrrgb.attach/华南师范大学%2BPIONEER%2B规划文档.pdf) · [Forum post](https://bbs.robomaster.com/article/9232) · 97 pages · PIONEER, South China Normal University · 2023

## Key points

- Infantry faults from 2022: short suspension travel, tangled wiring and unstable muzzle speed that widened spread at 7 m. Fixes: 20 mm of vertical wheel travel, gimbal pitch of +40/-27 degrees, and friction wheel gap and hardness tests to hold 17.5 ± 0.3 m/s.
- Hero: spring gravity compensation on pitch added friction and nonlinear torque, so the GM6020 shook and overheated in lob shots. The team planned a timing belt pitch drive instead, with 45 degrees up and 20 down.
- Hero shooter targets: speed error within 0.2 m/s at 9.5 m/s and within 0.5 m/s at 13 m/s, and every shot on a small armor plate at 8 m. These are goals; the plan gives no test results for them.
- Hero supercapacitor: the old step-down board left about half the stored energy unused. The planned buck-boost board should hold 24 V output while the capacitor sits anywhere from 4 V to 27 V.
- The 2022 engineer could not pick up or exchange ore. The team blames M3508 arm joints without angle control, poor path planning for half-hidden ore, part interference and too little time. Four arm concepts are compared, including servo and cable-driven designs.
- Auto-aim always chose the armor plate nearest the image center, which was poor for finishing weak robots. The plan adds health and robot type from the referee system, and a four-plate motion model for fast or moving spinning targets.
- The sentry and the engineer arm move to ROS 2 on the onboard computer. A 2022 try at dropping the embedded controller failed because ROS was hard for members who knew only C, and the USB-to-CAN board was immature.
- Recruiting: over 90% of recruits have no background. A three-week autumn camp let them sample all groups, but most chose one group at the start. The vision group lost the most people, so its large tasks were split into small ones.
- Listed funds include 40k RMB from an advisor's research grant, 35k in 2022 prizes before tax and 9k from outside design work. The sponsorship goal is 200k RMB, but no sponsor contract was signed yet.
- Members must log 20 hours a week. The first performance scoring system lasted only three weeks: leaders did not know members' work well, criteria were vague and one week was too short. The new one uses two-week periods, self-review and an attendance factor.

## Where to look

| Pages | Topic |
|---|---|
| 6-7 | Season goals and reasons |
| 13-14 | Reading of the 2023 rule changes |
| 14-19 | Infantry: 2022 faults, needs and plans |
| 19-22 | Sentry: faults and ground sentry needs |
| 22-25 | Hero: faults, shooter and supercapacitor targets |
| 25-29 | Engineer: arm, lift, chassis and rescue plans |
| 29-31 | Dart launcher and dart plans |
| 32-40 | Technology reserve: ROS 2, balancing infantry, arms, FreeRTOS |
| 40-47 | Team structure, roles and headcount |
| 47-58 | Recruiting camp and training by group |
| 59-68 | Inventory, machining, software tools and progress tracking |
| 69-72 | Funds, purchasing and invoices |
| 73-78 | Publicity plan |
| 79-82 | Sponsorship plan and sponsor benefits |
| 85-87 | Referee system borrowing, care and return |
| 88-96 | Meetings, attendance, reviews and inventory rules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
