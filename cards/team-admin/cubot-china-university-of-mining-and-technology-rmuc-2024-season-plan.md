# CUBOT (China University of Mining and Technology) RMUC 2024 Season Plan

<!-- source: https://bbs.robomaster.com/article/9587 -->
<!-- section: team-admin/season-plans -->
<!-- about: CUBOT's RMUC 2024 season plan: lessons from 2023, design plans for every robot, sentry navigation methods, schedules, staffing and lab rules. -->

90-page season plan by team CUBOT, published December 2023 for RMUC 2024. It covers rule analysis, a plan for every robot, staffing, budget rules and lab management. It relies on the 2024 V1.0 rules, which later seasons changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/18/205238qk944x4v8744gfb7.attach/%E4%B8%AD%E5%9B%BD%E7%9F%BF%E4%B8%9A%E5%A4%A7%E5%AD%A6-CUBOT-%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/9587) · 90 pages · CUBOT, China University of Mining and Technology · 2024

## Key points

- Goals after a top-32 finish at the 2023 nationals: win the provincial event, reach the regional top 4 and the national top 8. Priority technologies: a full engineer arm, a pneumatic hero shooter, a fully automatic sentry and a step-climbing chassis.
- Mistakes admitted from 2023: designs reviewed only online failed once built, the engineer CAD was too idealized and hard to debug, and three lab moves cost at least one to two months. Moves were blamed mainly on an untidy lab after late nights.
- Infantry: a small swerve robot meant to fit the new tunnel and climb the 150 mm step, with a welded thin-wall aluminum square tube frame and about 500 preloaded projectiles. The balancing infantry uses five-bar legs, two omni wheels and a central steering unit for sideways motion.
- Two heroes are planned. A compact friction wheel hero should fit the tunnel and lob within 10 m, using two-stage feeding for repeatable muzzle speed. A pneumatic hero targets stable 25 m base lob shots. Pitch moves from a 6020 motor to a lead screw so recoil does not shift the aim.
- Engineer: a separate vacuum-cup lift and extend mechanism takes gold ore (goal: five from one side), while an arm with its heavy motors at the base does the exchange. A stereo camera on joint 2 estimates the exchange station pose, and a scaled-down arm serves as custom controller.
- Sentry: swerve chassis, three yaw axes with two side-by-side shooters, an 800-round magazine and a Mid-360 LiDAR. The design responds to the 2024 cut in chassis power from 150 W to 100 W and the 50-coin charge for each operator command.
- Navigation section: IMU, odometry and ICP fused with an extended Kalman filter, a particle filter for relocalization, A* global and TEB local planning. The team reports error within 10 cm, 2.4 ms average run time and no relocalization trigger in a 10-minute patrol.
- Sentry decisions combine a DQN with a behavior tree: the robot starts with the learned policy and switches to the tree if its side falls 500 HP behind. The armor detector is a pruned YOLOv5 of 1.3 MB with inference within 4 ms.
- Drone: the old M600-based drone was too heavy and limited the gimbal. The new one is a quadcopter with X6 motors, an N3 flight controller, Guidance hover aid, a top magazine of over 1000 rounds and 3508 friction wheels, because the Snail motors lost speed and widened the spread.
- Dart: friction wheels now drive a sliding carriage instead of touching the dart, which reduces dart damage. The carriage brakes early and the dart leaves by inertia. The old launcher was dropped for structural flaws; the milestone target is 2 hits out of 4.
- Staffing: 71 recruits at the start of the season, 27 kept after assessment. The plan lists about 32 full members and 28 reserves, with tiers reviewed about every two weeks and new members paired with experienced ones.
- Spending control: money moves to the lab account in 5,000 yuan batches, with an account check with the advisor every 10,000 yuan. Purchases of 500 yuan or more also need advisor approval. Sponsors are expected to supply 20-30% of funds.

## Where to look

| Pages | Topic |
|---|---|
| 6-8 | Goals and progress tracking |
| 9-11 | Lessons from the 2023 season |
| 11-19 | 2024 rule and field analysis |
| 20-23 | Infantry and balancing infantry |
| 23-28 | Friction wheel and pneumatic heroes |
| 28-31 | Engineer |
| 31-34 | Sentry |
| 34-37 | Drone |
| 37-40 | Dart system |
| 40-44 | Radar station, operator UI, custom controller |
| 45-47 | Gimbal, supercapacitor and swerve control |
| 47-52 | Radar and sentry autonomy algorithms |
| 53-61 | Team structure, recruiting, training |
| 62-73 | Funds, equipment, suppliers, testing, handover |
| 74-78 | Publicity and sponsorship |
| 79-89 | Team rules, finance, safety, document links |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
