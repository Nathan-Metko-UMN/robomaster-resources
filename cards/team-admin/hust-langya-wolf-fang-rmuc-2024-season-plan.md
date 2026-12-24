# HUST Langya (Wolf Fang) RMUC 2024 season plan

<!-- source: https://bbs.robomaster.com/article/9564 -->
<!-- section: team-admin/season-plans -->
<!-- about: HUST Langya's 2024 RMUC season plan, with rule analysis, designs for every robot, known faults from 2023, staffing and a 440,658 yuan budget. -->

Season plan for RMUC 2024, published December 2023 by the Langya team of Huazhong University of Science and Technology. It covers rule analysis, design plans for every robot, staffing, budget and publicity. These are plans, not results, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/07/220614ib3qu99p697vc8e9.attach/华中科技大学%2B狼牙%2B规划文档.pdf) · [Forum post](https://bbs.robomaster.com/article/9564) · 89 pages · Langya (Wolf Fang), Huazhong University of Science and Technology · 2024

## Key points

- Starting point: the team reached only the regional top 16 in 2023 and failed in the repechage. It blames poor reliability, loose test procedures and slow management. The 2024 floor was regional top 8 and national top 16, with a first version of all robots due before February.
- Infantry: swerve becomes the main build and mecanum with low ammo feed the fallback. One pneumatic suspension should act as normal springing, lift the chassis for 150 mm steps, or lower it for the tunnel. Moving the magazine down adds capacity and lowers the gimbal's center of mass.
- Balancing infantry: a wheel-legged robot with Unitree A1 joint motors, targeting jumps above 15 cm. LQR and VMC leg control already work. Plans are to grow the LQR model from 6 to 10 states by adding yaw, then add whole-body control and MPC against wheel slip.
- Hero: the old gooseneck feed sometimes jammed in its chute and pitch response was slow. The new design uses side feed, three centered polyurethane friction wheels, and three V-groove bearings that center the ball and stop double shots.
- Engineer: 2023 was its best-run project, credited to calculation before building, three main mechanical members and three custom controller versions. For 2024 it wants three linear plus three rotary axes for level 5 ore exchange, with vision-guided alignment.
- Drone: it held a stable 8 m trajectory in 2023 but often crashed, spun or lost height in matches. Goals are 12 m with at least 85% hits on small armor and a body under 12 kg. LM5050 ORing MOSFETs could burn out when battery voltages differed too much, and sudden friction wheel stops burned TVS diodes.
- Dart: the launcher changes from friction wheels to extension springs, with a rotary reloader and spring tension sensing. Guided darts using a camera or IMU are also planned. Radar station: LiDAR replaces the home-made stereo camera, and one network finds robots while a second classifies their armor plates.
- Supercapacitor: the BQ24640-based board discharged inefficiently below 11 V and was too dense to repair easily. The replacement is a bidirectional buck-boost with two half bridges, better heat dissipation, isolated power and control, and improved cell balancing.
- Vision: the team's NanoDet four-point armor model was slightly slower than YOLOX-nano but more accurate, yet it finally ran the open-source model from T-UP (Shenyang Aerospace University). It blames weak datasets and plans YOLOv8 keypoints and better OpenVINO use.
- Sentry: tightly coupled LiDAR odometry gave centimeter-level indoor accuracy, but move_base ignored omnidirectional motion and the PID path tracker overshot. Plans are fast-planner or ego-planner style planning, model-based tracking and fallback localization sources.
- Budget is stated as 440,658 yuan, though the listed items add up to about 443,551: travel 110,000, shared consumables 90,000, infantry 86,344 (balancing 50,006), sentry 33,751, drone 31,439, hero 25,024, operations 24,000, radar station 16,948, engineer 14,257, dart 11,788.
- In-house PC tools: one finds which serial or CAN link on a robot has failed, and one fits a quadratic trajectory correction from measured drop at several distances. The team requires that fit for every robot on every competition day.

## Where to look

| Pages | Topic |
|---|---|
| 6-8 | Goals, 2023 review and management lessons |
| 8-17 | 2024 rule analysis by robot |
| 17-30 | Infantry and balancing infantry plans |
| 30-32 | Hero plan |
| 32-37 | Engineer plan |
| 37-42 | Sentry plan |
| 42-46 | Drone plan |
| 47-52 | Dart and dart launcher plan |
| 52-56 | Radar station, operator UI and custom controllers |
| 56-60 | Swerve, simulation, communication and trajectory test tools |
| 60-62 | Drone power, supercapacitor and modular boards |
| 62-64 | Deep learning detection, datasets and deployment |
| 64-68 | Hero shooter, dart, balance control and engineer arm |
| 68-70 | Sentry navigation and decision making |
| 71-78 | Team structure, resources and budget |
| 79-88 | Publicity, merchandise and sponsorship |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
