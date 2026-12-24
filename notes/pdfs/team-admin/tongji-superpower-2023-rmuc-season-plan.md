# Tongji SuperPower 2023 RMUC season plan

<!-- source: https://bbs.robomaster.com/article/9222 -->
<!-- section: team-admin/season-plans -->
<!-- about: Tongji SuperPower's full 2023 season plan: robot designs with reasons, a PID identification walkthrough, budget lessons and team rules. -->

123-page season plan published in December 2022 by Tongji University's SuperPower team for RMUC 2023. It covers goals, rule analysis, a plan for every robot, technical reserves, training, budget and team rules. Its rule analysis is for 2023; later seasons changed the rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/18/160046zoamr227obz624vc.attach/%E5%90%8C%E6%B5%8E%E5%A4%A7%E5%AD%A6SuperPower%E6%88%98%E9%98%9F%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9222) · 123 pages · SuperPower, Tongji University · 2023

## Key points

- Goal is to reach the national finals. The team rates itself strong in money and mechanical work, weak in vision, navigation and hardware, and slowed by three separate small work sites.
- Permanent robot groups replaced last season's failed project groups. They own each robot's design; technical groups handle training, shared low-level work and documents. Lab duty shifts also follow robot groups.
- Infantry moves to a mid-feed layout with the magazine on the yaw axis and projectiles passing through a 25x37x7 mm flanged pitch bearing. Targets: under 20 kg, jams under 5% in 50+ round bursts, spread within 125x135 mm at 5 m.
- Resin-printed barrel connectors hurt infantry accuracy through loose tolerances and rough surfaces, so they become turned and milled parts. An arc-shaped bearing hard stop replaces micro switches, which held projectiles poorly.
- Wheel-legged balancing infantry: five-bar legs, four joint motors above 17 N.m, 18 kg target. After tests, geared 3508 wheel motors that developed play gave way to MF9025 direct drive, 12 mm fiberglass legs to 10 mm carbon, and rubber tires to polyurethane.
- Sentry: swerve chassis with Watt-linkage suspension, LiDAR, and two shooters firing together from two mid-feed magazines (750 rounds). Burst fire was put first; one feeder with a splitter was judged too slow. The suspension was still untested.
- Hero: a second, coaxial pitch axis carries the video link and depth camera so the target stays in view on lob shots beyond 10 m. Flywheel mass on the friction wheels held 18 m/s in early tests; a two-stage shooter aiming for 0.1 m/s error is only an idea.
- Engineer: a six-axis arm with a suction cup, because a gripper holding ore barely fits the 240 mm exchange slot. Arm mass target is 6 kg. A mini PC running ros_control replaces the microcontroller, following Guangdong University of Technology.
- The PID tuning walkthrough is the most reusable part: send a sine sweep from a 1 ms task, log it at 1 kHz in J-Scope, fit a transfer function in MATLAB, then tune in Simulink. The team warns that simulated gains show trends and do not transfer exactly.
- Spring gravity balancing for the pitch axis fell short of theory: springs bent, suitable sizes were hard to buy, and the gimbal sagged at high angles. The fix was slotted, adjustable mounts plus a parametric calculator.
- Outsourced machining is named as the worst cause of delay, leaving embedded and vision groups without a robot to test. The plan allows two weeks for outside parts, 3-4 days for assembly and one week for joint testing.
- Checking each group's spending every two weeks did not work: it duplicated progress meetings, and shared part orders were hard to split by robot. The team now approves budgets up front and investigates only categories close to overspending.
- Funding: 150,000 yuan from the school, 20,000 from advisors, about 50,000 expected from contract projects and about 40,000 from a sponsor. Recruits get three weeks of training and an internal contest that cuts about 60%.

## Where to look

| Pages | Topic |
|---|---|
| 5-7 | Goals, self-assessment, group structure, ROS control plan |
| 8-14 | Team culture and activity calendar |
| 15-19 | 2023 rule and field changes |
| 19-26 | Infantry and balancing infantry plans |
| 27-32 | Sentry requirements, design table, schedule |
| 33-42 | Hero plan (33-37) and engineer plan (38-42) |
| 42-49 | Dart (three-stage friction wheel launcher, 25 m range target), radar station, drone, operator UI |
| 50-55 | Shooter, magazine and suspension trade-offs for the sentry |
| 55-65 | Gravity balance, bottom feed, feeder wheel script, pitch-axis feed options, engineer arm |
| 65-72 | Chassis power limiting, jam clearing (65-67); system identification, PID tuning, RTOS move (68-72) |
| 73-75 | Ore detection camera, practice power rune design and light logic |
| 76-83 | Supercapacitor and board work, ore and rune vision, ROS framework |
| 84-91 | Roles, recruiting and training |
| 92-101 | Equipment list, work tools, schedule control, budget |
| 102-108 | Publicity plan and sponsorship plan |
| 109-122 | Team charter: reviews, testing, meetings, finance, lab rules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
