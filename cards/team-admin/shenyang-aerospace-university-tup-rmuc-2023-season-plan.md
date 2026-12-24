# Shenyang Aerospace University TUP: RMUC 2023 season plan

<!-- source: https://bbs.robomaster.com/article/9205 -->
<!-- section: team-admin/season-plans -->
<!-- about: TUP's RMUC 2023 season plan with robot targets and schedules, month-by-month training calendars, sponsor tiers and lab rules. -->

91-page season plan by team TUP of Shenyang Aerospace University, December 2022, for RMUC 2023. It covers rule analysis, plans for every robot, training calendars, funding and cost control, and lab rules. It is a plan, not test results, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/14/212853c9wghq2xhg5g59gf.attach/%E6%B2%88%E9%98%B3%E8%88%AA%E7%A9%BA%E8%88%AA%E5%A4%A9%E5%A4%A7%E5%AD%A6RoboMaster%202023%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E8%B6%85%E7%BA%A7%E5%AF%B9%E6%8A%97%E8%B5%9B%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/9205) · 91 pages · TUP, Shenyang Aerospace University · 2023

## Key points

- Goals and context: in six seasons the team's best result was the top 16 of a regional. The 2023 floor target was the national top 32, with the top 8 as the stretch goal. Each project must have at least one named owner.
- Rule reading: the team sees ore exchange as the key to the 2023 economy. Level 4 pays 300 coins more than level 0, and the first ore exchanged in a match adds 250. It argues that exchange level now matters more than winning the race for ore.
- Engineer: priorities are hard ore exchange, ore pickup, rescue, obstacle blocks, then 42 mm resupply. The concept is a suction cup on a 3-axis arm, two-stage lateral travel, forward reach within 500 mm and a two-stage chain lift. The team admits it had no suction cup or arm experience.
- Hero targets: pitch from -20 to +35 degrees, a 50-60 round magazine, a 1:2 timing belt on yaw, climbing a 17 degree slope, and five drops off a ledge in a row with no loose parts. Listed worries are projectiles off center in the friction wheels and the shape of the projectile stop.
- Sentry: localization uses a stereo camera (OAK-D-PRO-W) instead of LiDAR to save money, on a map built in advance from the field model. Planning runs on a 2D cost map and behavior on a decision tree. Known risks are map mismatch with the real field and slopes the 2D planner ignores.
- Dart: fix the hit rate of unguided darts first, then study guided ones. Limits are a dart under 220 g, a launcher base under 25 kg and launcher shake within 0.2 degrees. Darts wear or break after three or four launches.
- Embedded control: the gimbal uses LADRC (a disturbance-rejection controller) with feedforward, and Kalman-predicted vision data goes through the same loop. Chassis power is measured with an INA226 sensor and held at the power limit.
- Training is the most reusable part: dated lesson lists from September to March for mechanical, embedded software, circuit design and vision. New mechanical members draw 60 parts in SolidWorks. Mechanical and embedded recruits defend a winter project on March 1.
- Cost control: first versions use cheap epoxy board cut in-house, and 3D-printed PLA parts check a design before metal is ordered. Stacked plates replace machined parts where possible. Unitree agreed to donate goods, which cuts the cost of the balancing infantry.
- Sponsorship: tiers start at 80,000 yuan (naming rights), 40,000 and 10,000, each with listed benefits. A deal of about 20,000 yuan stalled because the school had no route for accepting sponsor money.
- Lab rules: test videos are named date-robot-test-problem, and each technical change needs a written record. A borrower pays 20% of damage if all rules were followed, 60% if usage rules were broken and 100% if the item was not signed out.

## Where to look

| Pages | Topic |
|---|---|
| 5 | Season goals |
| 12-14 | 2023 rule analysis |
| 14-18 | Infantry plan and schedule |
| 18-21 | Sentry plan |
| 21-25 | Hero plan |
| 25-30 | Engineer plan |
| 30-34 | Dart plan |
| 34-36 | Radar station plan |
| 36-39 | Drone plan |
| 39-42 | Operator key bindings and UI |
| 42-43 | Technology reserve list |
| 43-47 | Team roles and headcount |
| 48-57 | Training calendars by group |
| 58-65 | Equipment inventory and software tools |
| 65-71 | Reference links, funding and cost control |
| 74-90 | Sponsor tiers and team rules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
