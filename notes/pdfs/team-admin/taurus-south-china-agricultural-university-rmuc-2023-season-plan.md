# Taurus (South China Agricultural University) RMUC 2023 season plan

<!-- source: https://bbs.robomaster.com/article/9238 -->
<!-- section: team-admin/season-plans -->
<!-- about: Taurus's RMUC 2023 season plan with performance targets for each robot, training dates, a 145,000 yuan sponsorship budget and team rules. -->

Season plan by the Taurus team of South China Agricultural University, dated December 2022, for RMUC 2023. It covers goals for every robot, staffing, training, budget, sponsorship and team rules. It relies on 2023 rules, which later seasons changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/25/183838u4pabxk2n2gg3ren.attach/%E5%8D%8E%E5%8D%97%E5%86%9C%E4%B8%9A%E5%A4%A7%E5%AD%A6%20Taurus%E6%88%98%E9%98%9F%20%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9238) · 68 pages · Taurus, South China Agricultural University · 2023

## Key points

- Infantry targets: spread within 10 x 10 cm at 7 m and 30 m/s, no obvious friction wheel wear within 2,500 rounds, 95% recognition accuracy on targets moving at 3.4 m/s, and 90% success on the large power rune.
- Hero: the team planned to test a pneumatic shooter first. It judged that friction wheels lose accuracy with temperature, humidity and wheel hardness, and that air has a higher ceiling for lob shots than its 3508 motor shooter.
- Sentry: pose from IMU plus odometry, LiDAR localization with AMCL or ICP, and planning based on a modified move_base. Auto-aim would pick targets by armor number and remaining health; operators send simple preset commands through the referee system.
- Balancing infantry: loose couplings on the 3508 wheel drive caused play that hurt balance. Fixes considered were 9025 or 9015 motors, a new coupling and faster wheel assembly, plus one added wheel-legged robot.
- Engineer: work shifts from grabbing ore to exchanging it. Plans add a yaw axis to the existing roll and pitch gripper, move the lateral slide down to the chassis to lower the center of mass, and use a ducted fan to push ore toward the gripper.
- Drone: 500-round magazine, spread within one small armor plate at 7 m, and optical-flow indoor positioning kept from 2022. The extra 17 mm shooter goes on the drone, so the team dropped its double-barrel infantry.
- Budget: the sponsorship target is 145,000 yuan. Estimates are 30,000 for infantry, 20,000 each for hero, engineer and sentry, 15,000 for the drone, 5,000 each for dart and radar station, and 30,000 for travel and other costs.
- Sponsor tiers: 100,000 yuan or more buys naming rights; 50,000 or more buys logo space on uniforms, robots and media. The team ranks contact methods as in-person meeting, phone, WeChat, then email.
- Training is dated by group from October 2022 to February 2023. Embedded recruits go through staged tasks, then one-on-one coaching on a robot, with sessions on STM32, debugging tools, PID and the team code framework.
- Attendance rules: 20 h per week for full members and 10 h for trainees. Full members pay 5 yuan per missed hour, and more than five unexcused absences means demotion. Missing two weekly reports in a row also leads to demotion.
- Operator aids: remappable keys with tap or hold triggers, and four LEDs on the STM32 board showing the state of the gyroscope, chassis motors, gimbal and shooter motors, and supercapacitor for checks in the 3-minute setup.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | Team goals and technical targets |
| 7-10 | Team culture plan |
| 11 | 2023 rule analysis |
| 12-16 | Infantry and balancing infantry |
| 16-18 | Sentry |
| 19-21 | Hero and engineer |
| 22-25 | Dart, radar station and drone |
| 26-28 | Key bindings, status LEDs and remote control debug mode |
| 28-29 | Finished and pending technology by group |
| 30-38 | Roles, headcount, recruiting and promotion |
| 38-41 | Training schedules by group |
| 42-48 | Funds, equipment, tools and cost control |
| 49-52 | Publicity calendar |
| 52-57 | Sponsorship plan, budget and sponsor tiers |
| 59-66 | Reviews, purchasing, reports, attendance and meetings |
| 66-68 | Lab safety rules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
