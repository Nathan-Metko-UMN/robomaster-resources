# Tongji University SuperPower: RMUC 2024 season plan

<!-- source: https://bbs.robomaster.com/article/9555 -->
<!-- section: team-admin/season-plans -->
<!-- about: Tongji SuperPower's 110-page RMUC 2024 season plan, with per-robot targets, fault tables, schedules, budget figures, team roles and sponsorship packages. -->

Season plan by Tongji University's SuperPower team for RMUC 2024, published December 2023. The goal is the national finals, with the repechage round as the minimum. It covers rules, every robot, technical reserves, team structure, budget and sponsorship. It is a plan, not results, and covers 2024 rules only.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/06/224355pujx878rj4pz455r.attach/%E5%90%8C%E6%B5%8E%E5%A4%A7%E5%AD%A6SuperPower%E6%88%98%E9%98%9F%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9555) · 110 pages · SuperPower, Tongji University · 2024

## Key points

- Budget: last season planned 155,000 yuan and spent about 176,673. The team blames changed or broken motors and computers, no reserve for rework, and weak cash tracking. The fix is a spending check about every 2 weeks and a tagged asset list in Feishu.
- The 2024 budget is 168,000 yuan, including 25,000 each for infantry and engineer, 15,000 for hero, 12,000 each for sentry and drone, and 35,000 for travel. Funding is 125,000 from the college plus a 45,000 sponsorship target.
- About 70 members work in a matrix of four technical groups and seven robot groups. Admitted problems: robot groups repeated each other's work on 17 mm jams and suspension stiffness, and small groups lacked guidance. Newcomers now train in the larger groups first.
- Hero: the old robot dates from 2021 and suffers jams, wide spread and unstable muzzle speed. Planned fixes include a single-shot stop, stiffer friction wheel mounts, dual-hardness wheels, more wheel inertia and center feed. Three-wheel and pneumatic shooters are to be tested.
- Hero targets: 20 m lob shots grouped within one triangular armor plate, chassis weight cut to 18 kg, and the outpost destroyed with 10 42 mm projectiles (80% hits) within 30 s of reaching the firing point.
- Balancing infantry: the wheel-legged robot should pass the tunnel, climb a 30 degree slope, and reach 95% success on both ramp jumps and 150 mm steps at 18 kg. Self-righting and leg-length compensation already worked on a test platform.
- Engineer: a three-axis gantry frame plus a small arm with a differential wrist, chosen over a pure 6R arm for reach and control accuracy. The differential joint puts the ore center of mass about 160 mm from the pitch axis, which reduces motor load.
- Custom controller: an OAK depth camera on a Raspberry Pi runs visual odometry. Pose changes go over the video link and become arm joint speeds through the Jacobian. The team was starting from zero, with only open-source reports as reference.
- Sentry: planned work includes behavior-tree decisions, swerve suspension, multi-camera sensing and pitch gravity compensation. Last season's 1:2 yaw reduction left two possible gimbal angles after a revive, so the new robot is planned with 1:1.
- Power control: limiting only from referee system feedback can overshoot when that data is slow, or waste power if margins are large. The team moved to a fitted motor power model based on Guangdong University of Technology's open-source work, plus a constant term.
- Supercapacitor: the 2020 board sits on the output side, so low capacitor voltage trips ESC protection, and a dead robot can keep spinning. The new design uses a bidirectional four-switch buck-boost converter with a 24 V output and a 1760 J bank.
- Vision: the plan is to replace hand-tuned armor plate and power rune detection with neural networks. From talks with other teams, they estimate range could grow from 5 m to 8 m.

## Where to look

| Pages | Topic |
|---|---|
| 6-14 | Season goals, team building goals, key technical targets |
| 15-19 | Lessons from last season and 2024 rule analysis |
| 19-26 | Infantry: mecanum, swerve and balancing plans |
| 26-32 | Hero: fault table, targets and schedule |
| 32-39 | Engineer: mechanism comparison, tasks and costs |
| 39-48 | Sentry: requirements, fixes and schedule |
| 48-53 | Drone: open-source comparison and plan |
| 53-58 | Dart and dart launcher |
| 58-61 | Radar station: open-source comparison and plan |
| 61-63 | Custom controller |
| 63-70 | Mechanical and embedded control reserves, power control |
| 70-74 | Supercapacitor boards and other hardware |
| 75-78 | Vision and the sp_control framework |
| 78-84 | Robot-specific reserves: pneumatic hero, differential wrist, radar |
| 85-98 | Team roles, budget, inventory and risks |
| 99-109 | Publicity and sponsorship packages |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
