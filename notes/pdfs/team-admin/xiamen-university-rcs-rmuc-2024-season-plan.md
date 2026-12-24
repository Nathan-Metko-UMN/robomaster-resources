# Xiamen University RCS: RMUC 2024 season plan

<!-- source: https://bbs.robomaster.com/article/9567 -->
<!-- section: team-admin/season-plans -->
<!-- about: Xiamen University RCS season plan for RMUC 2024, with 2023 failure lessons, plans for every robot, test targets, team roles, budget and sponsorship. -->

70-page season plan by Xiamen University's RCS team for RMUC 2024, dated December 2023. It covers last season's faults, plans for every robot, team structure, inventory and sponsorship. These are plans, not results, and they follow the 2024 rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/08/104311dt4ioy0d1020z3to.attach/%E5%8E%A6%E9%97%A8%E5%A4%A7%E5%AD%A6%20RCS%E6%88%98%E9%98%9F%20%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9567) · 70 pages · RCS, Xiamen University · 2024

## Key points

- Engineer faults in 2023: the team's most likely cause of weak suction was two cups not sitting in one plane, so only one gripped at a time and ore could fall when the pitch axis turned. Lesson: design in more assembly tolerance and check for long or leaking air lines.
- The 2023 engineer lift overheated in matches. Its rack and pinion slipped, so the motors never reached target and kept pushing, and only two diagonally placed M3508 motors carried a heavy load.
- The 2023 balancing infantry could drive, turn, spin and change height, using virtual model control (VMC) with a five-bar leg model. Ramp jumps and step climbing failed. The team blames motor choice, risky high-torque joint tuning, too little time, and no full referee system until just before the event.
- 2024 infantry and engineer plans: a swerve infantry with one barrel, since two barrels jam more, and a bottom ammo feed. The engineer uses mecanum wheels and an arm whose last three joints are cable-driven, so their motors sit at the base. Its video link moves to the first arm joint for a better view.
- Hero plan: shrink the frame from 700 mm to 480 x 500 mm, with carbon fiber plate, aluminum square tube and soft rubber corner wheels as bumpers. An open rigid feed channel lined with bearings replaces the closed tube that risked 42 mm jams.
- Two hero shooters were to be built and compared for lob shots: a pneumatic one with a sealed pressure chamber and quick-exhaust valve, and an elastic-band one with a release catch. Firing is allowed only once loading is confirmed, for safety.
- Sentry plan: swerve chassis for faster spinning at the same power, LiDAR on the gimbal, LiDAR-inertial odometry replacing AMCL in ROS 2 Navigation2, A* global and TEB local planning. A suggested fallback starts the robot one minute after power-on even with no start signal.
- Drone landing legs made of hollow carbon tube broke on uneven landings, so the plan moves to T-shaped skids. The full-size net guard was fragile and slow to remove, so single-propeller arc guards return. No vision system is planned, to save weight and people.
- Dart plan: an electromagnetic launcher at 48 V and about 20 A, expected to give up to 1000 J, with an MPU6050 for speed feedback and OpenMV for aiming. No test data is given for this launcher, and the team calls speed control an open problem.
- Test targets worth reusing: 50 step descents in a row, three 20 cm drops, 60 s of repeated collisions, five ramp jumps in a row, and emptying a full magazine without a jam. Radar station: at least 25 fps and no more than 10 s of false detections in 30 min.
- Resources: 150,000 yuan from the school, 30,000 yuan carried over and 12,000 yuan from smaller funds, with a 60,000 yuan sponsorship goal. Stock includes 60 M3508 motors, 12 M6020 motors, 20 TB47D batteries, 6 3D printers and one CNC router.

## Where to look

| Pages | Topic |
|---|---|
| 5-7 | Season goals and team-building aims |
| 8-12 | Lessons from the 2023 engineer, hero and balancing infantry |
| 12-13 | 2024 rule changes and the team's reading of them |
| 14-20 | Infantry plan, test list and block diagrams |
| 21-27 | Hero plan, two shooter concepts, schedule and diagrams |
| 28-31 | Engineer plan and tests |
| 32-37 | Sentry plan: swerve, vision, navigation |
| 38-41 | Drone landing gear, guards and tests |
| 41-44 | Dart and electromagnetic launcher plan |
| 44-47 | Radar station plan and test targets |
| 47-49 | Operator UI, debug screen and custom controller |
| 49-50 | Shared technology reserves |
| 51-57 | Team structure and role duties |
| 58-61 | Budget, inventory, tools and workspace |
| 62-64 | Publicity channels, review process and events |
| 64-69 | Sponsorship targets, benefits table and timeline |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
