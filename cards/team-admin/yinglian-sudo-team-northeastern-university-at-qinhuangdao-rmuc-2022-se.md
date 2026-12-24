# Yinglian sudo team (Northeastern University at Qinhuangdao): RMUC 2022 season plan

<!-- source: https://bbs.robomaster.com/article/8697 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2022 season plan from a young Chinese team, with hero jam fixes, gimbal and power control lessons, a sponsorship timeline and team rules. -->

Season plan for RMUC 2022, dated December 2021, by a two-year-old team at Northeastern University at Qinhuangdao, China. It covers robot plans, team structure, budget, sponsorship and team rules. It relies on an early 2022 rulebook, and later seasons changed those rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/02/191926v789wxlqr1r119l1.attach/%E4%B8%9C%E5%8C%97%E5%A4%A7%E5%AD%A6%E7%A7%A6%E7%9A%87%E5%B2%9B%E5%88%86%E6%A0%A1%E8%8B%B1%E8%81%94sudo%E6%88%98%E9%98%9F%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/8697) · 58 pages · Yinglian sudo, Northeastern University at Qinhuangdao · 2022

## Key points

- Goals: top 16 nationally, with top 32 as the minimum. The team wants about 40 trainees and 20 full members, with more than 15 trainees ready to compete for full places by March 2022.
- Hero ammo feed: 42 mm projectiles jam where they touch three points or rub between feeder and magazine wall. The team says a redesigned magazine cut the jam rate from about 10% to 0.5%; the target is 0.01% or less.
- Hero hard stop: on sudden stops or steps, a heavy 42 mm projectile can slip past the stop and touch the friction wheels, causing jams, weak shots or excess barrel heat. The new design separates the stop from the pitch pivot.
- Hero gimbal: a 5M timing belt replaces direct motor drive to reduce shock from bumps. Gravity compensation is planned because the onboard computer sits on the gimbal and holding it up by motor stall current can damage the motor.
- Gimbal control went through three versions: GM6020 servo mode (some tuning parameters had no effect), CAN current control with encoder feedback (not precise enough when spinning), then IMU angle feedback on the gimbal with a low-pass filter.
- Chassis power: scaling motor current down from referee system data only capped power and left some of the allowance unused. The team moved to a power loop on top of the speed loop, with a different target power for each phase of motion.
- Engineer plan gives time and people per module: chassis 2 months and ore gripper 1.5 months (1 mechanical and 2 control members each); tow hook, obstacle gripper and rescue card arm 0.5 month each (1 and 1).
- The team skipped balancing and automatic infantry despite their stronger 2022 stats, citing too few people and high cost. It planned two standard infantry designs instead: mecanum with adaptive suspension, and a new swerve chassis.
- Money: 170,000 yuan from the university and 13,000 yuan from the company Yinglian. The sponsorship goal is 30,000 to 50,000 yuan, narrowing from 20 contacts in January to 10 in February and 3 contracts in March.
- Recruiting: a one-month training camp takes about 200 students, picks 90 after two weeks of theory, and has groups build a line-following car. 16 groups then enter an on-campus contest.
- Team rules: each project has at least two checkpoints and a five-level final grade. Trainees log at least 10 hours a week, and three unexcused meeting absences in a season mean being asked to leave.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | Season goals and skill targets |
| 7-12 | Reading of the 2022 rules: economy, map, robot roles |
| 12-16 | Hero: requirements, design and known problems |
| 16-17 | Engineer: functions, people and time per module |
| 18-19 | Infantry design choices |
| 20 | Drone parts and design |
| 20-22 | Sentry |
| 22-23 | Dart and dart launcher |
| 23-24 | Radar station |
| 24-26 | Gimbal control, power control and communication |
| 26-28 | Vision: armor plate and power rune detection |
| 29-36 | Team roles, recruiting and training |
| 37-41 | Resources, servers and reference links |
| 42-43 | Budget, purchasing and reimbursement |
| 44-49 | Publicity and sponsorship plan |
| 50-57 | Team rules: projects, meetings, attendance, rewards |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
