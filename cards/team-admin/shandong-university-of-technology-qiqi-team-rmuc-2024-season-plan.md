# Shandong University of Technology Qiqi Team: RMUC 2024 Season Plan

<!-- source: https://bbs.robomaster.com/article/9548 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2024 season plan from Shandong University of Technology, with robot plans, a spring dart launcher design, 2023 mistakes, team roles and budget. -->

100-page season plan by the Qiqi team of Shandong University of Technology for RMUC 2024, dated December 2023. It covers goals, plans for every robot, staffing, budget and sponsorship. It describes plans more than results, and relies on 2024 rules that later seasons changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/06/184117vz1zu7lu5a07gu0n.attach/山东理工大学%2B齐奇战队%2B规划文档.pdf) · [Forum post](https://bbs.robomaster.com/article/9548) · 100 pages · Qiqi Team, Shandong University of Technology · 2024

## Key points

- Dart launcher: friction wheels gave unstable launch energy and damaged the darts, so the team chose springs. A 3508 motor and timing belt pull the slide to a latch, a servo releases it, six parallel springs drive a 4x pulley system, and a ball screw sets preload. A force sensor on the cable measures tension.
- Dart guidance: three laser seeker types are compared. A four-quadrant detector on the focal plane is first choice, separate photodiodes are a cheap on/off test version, and a position-sensitive detector gives direct offset but suffers from edge noise and high capacitance. Guided dart work was only scheduled from April 2024.
- Feeder wheel: in 2023, packed projectiles formed a self-supporting arch in the magazine and starved the feeder. The stirrer added to fix it threw projectiles out. The 2024 design uses bolt stirrers, a deeper feeder and a ramp on the wheel, with reference to a Shanghai Jiao Tong University design.
- Auto-aim worked on still and low-angle targets but hit rate fell sharply on moving and high-angle ones. Planned fixes: Runge-Kutta trajectory solving instead of an iterative method, Bayesian fire decisions instead of counting aim errors, and a particle filter instead of the EKF.
- Hero: side feed is replaced by a shorter center feed to cut firing delay. Other changes are independent suspension instead of an adaptive one that cost time and space, custom friction wheels for less spread, a crossed roller gimbal bearing, and a chassis based on the team's best infantry so more members can repair it.
- Engineer: the all-electric 2023 robot had lift motor stalls, lost ESC signals and an overheating pitch motor. The 2024 plan is a seven-axis arm with a differential, driven by a custom controller with matching joints, plus three suction cups that take all three silver ores at once.
- Swerve infantry: the first version performed poorly and some plate parts broke in testing. The new one moves the damping above the steering unit for a simpler, stronger wheel module. It also changes from top feed to a half-lower feed with a larger magazine, because physical resupply fell from 1500 to 400 projectiles.
- Modular design: one standard yaw interface lets different gimbals and chassis be swapped. A circuit board at the slip ring gives fixed power and communication connectors, and one shared program handles board-to-board messages.
- Sentry: omni wheel chassis and a magazine for at least 400 projectiles. The text mentions both a single and a dual shooter, so the final layout is unclear. Navigation combines a Livox LiDAR, DLO odometry, AMCL localization, global A* with move_base, and a behavior tree for decisions.
- Budget: 59,000 yuan planned against 55,000 yuan available without sponsors. Engineer gets 8,000, hero and sentry 7,000 each, infantry 6,000, dart 4,000, drone and radar station 3,000 each, and travel 15,000. The separate sponsor pitch lists needs of 97,000 to 168,500 yuan.
- 2023 problems: only four embedded control members, unclear duties, loose schedules, data lost from local storage, and duplicate part purchases. Fixes include Feishu for attendance, purchasing and progress, cloud storage, purchase approval by project manager and finance, and contest results instead of exams to judge trainees.

## Where to look

| Pages | Topic |
|---|---|
| 6-10 | Team status, season goals, management changes |
| 11-13 | 2023 lessons and 2024 rule analysis |
| 14-20 | Infantry: schedule, problems, parts cost |
| 21-29 | Hero: design changes, schedule, problem table |
| 30-36 | Engineer: arm, ore pickup, parts cost |
| 37-44 | Sentry: design, schedule, navigation |
| 45-46 | Drone plan |
| 47-51 | Dart: 2023 review and 2024 schedule |
| 52-55 | Radar station, operator UI, custom controller |
| 57-59 | Modular gimbal and chassis interface |
| 60-65 | Simulation, auto-aim, power rune, navigation, feeder wheel |
| 66-68 | Engineer arm, hero center feed, swerve damping |
| 69-76 | Spring dart launcher and laser guidance |
| 77-82 | Team structure, roles and headcount |
| 83-89 | Inventory, budget, risks, cost control |
| 90-99 | Publicity, sponsor deals and sponsor benefits |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
