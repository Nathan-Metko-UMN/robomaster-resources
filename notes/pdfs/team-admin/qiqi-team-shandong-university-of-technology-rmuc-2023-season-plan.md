# Qiqi team (Shandong University of Technology) RMUC 2023 season plan

<!-- source: https://bbs.robomaster.com/article/9206 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2023 season plan from a small-budget team, with robot design goals, hero and engineer budgets, schedules, a recruiting funnel and team rules. -->

Full 110-page season plan for RMUC 2023 by the Qiqi team of Shandong University of Technology, a small-budget team founded in October 2019. It covers robot plans, schedules, budgets, recruiting and team rules. It dates from December 2022, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/15/001831ouu44uleu3uuu48l.attach/%E5%B1%B1%E4%B8%9C%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%E9%BD%90%E5%A5%87%E6%88%98%E9%98%9F%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9206) · 110 pages · Qiqi, Shandong University of Technology · 2023

## Key points

- Scale: 24 full members (10 mechanical, 4 embedded, 6 vision, 4 operations) plus 90 trainees. Recruiting drew 363 applications; 231 took the first test and 146 passed.
- Money is tight: about 50,000 yuan from the school, 10,000 yuan carried over and 8,000 yuan of sponsor credit from JLC (6,000 for PCB and assembly, 2,000 for 3D printing and CNC). The plan expects to raise 60,000-70,000 yuan.
- Infantry faults admitted from last season: little attention to the power rune, redundant firing logic, pull-spring trailing-arm suspension that was very hard to assemble, and only one new infantry robot built.
- Infantry plan: mecanum, swerve and balancing versions. Targets are accurate armor hits at 8 m, over 25 Hz fire rate and rune activation within seven shots. The pitch axis drops its linkage for a direct-drive GM6020 with gravity compensation.
- Hero budget is 20,500 yuan: gimbal 4,000, chassis 4,000, shooter 3,500, supercapacitor 1,000, and 8,000 for a Jetson Xavier NX and industrial camera. Adaptive suspension is meant to stop wheels losing even ground contact on slopes.
- Engineer: last season's all-pneumatic design was fast, but its stroke could not be controlled. The new one uses electric lift and extension, a ROS-based multi-axis arm with suction cups and vision alignment for ore exchange. Listed parts total about 7,800 yuan.
- Sentry concept: mecanum chassis with independent suspension, two shooters, 750 projectiles and two 3508 motors driving pitch. Navigation is only outlined (ROS, SLAM, Matlab simulation), with no results shown.
- Radar station: YOLOv5 runs in two stages to find robots and their type, then Livox LiDAR points inside each box give distance. Camera calibration on the field turns this into world coordinates for the minimap.
- Dart launcher: four separate launch units, preloaded and charged together for fast fire. A force sensor on the elastic bands closes the loop on launch energy; steppers drive yaw and pitch. Laser guidance is planned for the dart.
- Recruiting funnel: a simulator tournament in autumn cost almost nothing and drew nearly 300 students in teams of five. A small-robot contest with a written report and oral defense follows in December, then a harder one in March.

## Where to look

| Pages | Topic |
|---|---|
| 23-30 | Infantry: rule reading, past faults, design targets, schedule |
| 30-35 | Sentry: needs, design and schedule |
| 35-40 | Hero: budget, technical points, schedule |
| 40-45 | Engineer: rule changes, design, parts budget |
| 45-49 | Dart system: design and schedule |
| 49-52 | Radar station: localization and sentry support |
| 52-54 | Drone: requirements and design |
| 54-59 | Operator UI, custom controller, control methods, circuit designs |
| 59-61 | Wheel modules, suspension, shared shooter |
| 61-65 | Vision: armor plates, spinning targets, power rune |
| 66-75 | Team roles, recruiting and weekly training plan |
| 76-82 | Funds, inventory, tools and collaboration software |
| 83-85 | Links to open-source references |
| 85-91 | Budget, purchasing, reimbursement and sponsorship |
| 91-102 | Publicity, campus contests and yearly calendar |
| 103-109 | Team charter, attendance, reviews, lab safety |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
