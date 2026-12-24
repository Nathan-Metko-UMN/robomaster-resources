# DynamicX (Guangdong University of Technology) RMUC 2023 season plan

<!-- source: https://bbs.robomaster.com/article/9218 -->
<!-- section: team-admin/season-plans -->
<!-- about: DynamicX's full RMUC 2023 season plan, with robot design plans, known faults, budget, training schedules and team rules. -->

Open-sourced 120-page season plan by the DynamicX team for RMUC 2023, dated December 2022. It covers goals, every robot, team roles, training, budget, sponsorship and team rules. It is a plan, not a results report, and its robot choices follow the 2023 rules, so check them against the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/17/122304d6ssmgn5eywq5yt8.attach/%E5%B9%BF%E4%B8%9C%E5%B7%A5%E4%B8%9A%E5%A4%A7%E5%AD%A6%20DynamicX%20%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9218) · 120 pages · DynamicX, Guangdong University of Technology · 2023

## Key points

- The team admits it won no match at its 2022 regional: little was handed over from the year before, robots were built in a rush, and tuning lasted only two to three weeks. The 2023 floor goal is the national top 32.
- All robots run rm_controls, a ROS stack on an onboard PC with no embedded controller. A new robot mostly needs new config files. A USB board gives the PC CAN, serial, DBus and GPIO; a BMI088 IMU board reports at 800 Hz.
- Custom M3508 gearbox: ratio selectable from 1:11 to 1:21, about 270 g when face-mounted, and saves about 1.4 kg per robot. The plan also lists its high failure rate and upkeep cost as problems to fix.
- A custom slip ring fits around the GM6020 yaw motor, freeing chassis space for bottom ammo feed. Its weak points in 2022 were durability, stability and complicated wiring.
- Infantry fixes planned: replace the spring-leaf single-shot stop with a TPU one, reshape the feed layer plates and feeder wheel to cut jams and empty feeds, and make the chassis-mounted feed removable as one module.
- Hero pitch axis is balanced by a spring linkage that acts like a zero-free-length spring, avoiding motor overheating and added counterweight inertia. For lob shots the team wants muzzle speed variation within 0.1 (unit not given).
- Engineer plan targets level 4 ore exchange: six-axis arm, swerve chassis, chain lift with constant-force springs, and suction cup. MoveIt plans motion and IKFast solves inverse kinematics in microseconds.
- Sentry plan: omni wheel chassis based on the infantry, 500-750 projectiles, depth camera, octomap for local planning. Known faults: visual odometry drift, and ramps treated as obstacles, which elevation mapping should solve.
- Supercapacitor module: with battery output held at 50 W, it delivered 200 W for up to 8 s in testing. The next version is planned as a digitally controlled bidirectional DC-DC converter.
- Balancing infantry was a top priority after stalling in 2022. The design uses sliding momentum blocks driven by GM6020 motors, direct-drive M3508 wheels and LQR, with the dynamics model derived in Python using SymPy.
- Budget is 100,000 yuan: sentry 30,000, balancing infantry 13,000, darts 8,000, engineer 3,000, field 5,000. Funding is a 200,000 yuan school reimbursement quota plus 48,762 yuan carried over.
- Staffing: 52 main members, about 50 trainees and only 13 returning veterans. Main members owe 40 logged hours a week, rising to 60 near competition; three short weeks lead to a talk, then removal if it continues.
- Tasks are entered in ONES Project with an owner, dates, prerequisites and acceptance target, and should normally last no more than three weeks. A lab blackboard also shows each robot group's progress.

## Where to look

| Pages | Topic |
|---|---|
| 9-18 | Goals, view of rival teams, past technical work, team-building targets |
| 19-26 | Team culture: member survey, view of the 2023 season, activity timeline |
| 27-28 | Team's reading of the 2023 rule changes |
| 28-33 | Infantry and balancing infantry plans |
| 33-36 | Engineer robot and arm plan |
| 36-39 | Sentry plan and navigation problems |
| 39-44 | Hero and dart system plans |
| 44-48 | Drone, radar station and operator UI plans |
| 48-54 | Technical reserves: slip ring, gearbox, gravity balance, supercapacitor, rm_controls, arm |
| 55-61 | Team structure, role descriptions and headcounts |
| 62-73 | Recruiting channels and training schedules by group |
| 74-76 | Funds, workshop equipment and parts inventory |
| 76-86 | Fusion 360, Overleaf, Git, ONES and DingTalk use |
| 86-87 | Links to the team's open-source forum posts |
| 87-88 | Funding sources and cost control |
| 89-106 | Publicity calendar, sponsorship plan, budget and sponsor benefits |
| 107-113 | Team charter, attendance, penalties, contribution score, lab rules |
| 113-119 | Finance process, task review and acceptance |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
