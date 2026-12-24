# DREAMER (Chongqing Univ. of Technology) 2022 Infantry Racing and Smart Shooting Season Plan

<!-- source: https://bbs.robomaster.com/article/8755 -->
<!-- section: team-admin/season-plans -->
<!-- about: 2022 season plan for a mecanum infantry robot in the RMUT racing and shooting event, with shooter dimensions, yaw bearing fix, filters, schedule and budget. -->

Season plan by team DREAMER of Chongqing University of Technology for one mecanum infantry robot in the 2022 RMUT infantry racing and smart shooting single event. Dated December 2021, so check its field and rule figures against the current rulebook.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/20/221329deok9o46gtgegglk.attach/%E9%87%8D%E5%BA%86%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%20%E5%A3%AB%E7%BB%A7%20DREAMER%20%E6%AD%A5%E5%85%B5%E7%AB%9E%E9%80%9F%E4%B8%8E%E6%99%BA%E8%83%BD%E5%B0%84%E5%87%BB%20%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8755) · 37 pages · DREAMER, Chongqing University of Technology · 2022

## Key points

- Rule analysis: the racing route has 5 slopes and 1 broken bridge. Power rune plates sit between 986 mm and 3786 mm high while the robot stands on an 850 mm platform, so gimbal pitch range within the height limit drives the design.
- Mecanum was chosen over swerve. Swerve wastes less power when spinning, but it needs 4 extra 6020 motors, weighs and costs more, and one failed 6020 disables the chassis. The team also called its swerve technology immature.
- Chassis: stacked aluminum frame based on Shanghai Jiao Tong University's open-source design, with a 20 x 20 mm, 1 mm wall square tube bumper, independent suspension and carbon fiber wheel plates checked by static stress analysis.
- Lesson on yaw: mounting the gimbal directly on the 6020 motor loaded it axially, opened a gap between rotor and stator, and risked the gimbal breaking off. They added a crossed roller bearing that passes the loads into fiberglass plates.
- Ammo feed moved from bottom to top because the long bottom-feed path jammed. Deep groove ball bearings sit where curved and straight tube sections meet. A one-way rotary damper and hard stops handle pitch imbalance and power loss.
- Shooter numbers: friction wheels 74 mm between centers with a 14 mm gap, polyurethane at Shore 55A on 6061 cores. Two U-groove bearings (4 x 13 x 6 mm) 29 mm apart position the projectile, 11.5 mm from the friction wheels.
- PID tuning uses two methods: watching motor response on a serial waveform viewer, and identifying the motor transfer function with MATLAB System Identification, then auto-tuning in PID Tuner.
- The first-order low-pass filter adapts its coefficient: reset to zero when the change reverses direction (treated as jitter), raised step by step when it keeps one direction, and raised faster when the difference passes a threshold.
- Funding plan totals 17,000 (currency not stated, presumably RMB): 10,000 from the school, 5,000 sponsorship, 2,000 club fees. The largest single cost is a 4,900 onboard computer; the camera is 350.
- Schedule: training from September, modeling in mid to late November, assembly by January 10, first version debugged by February 1, vision work on the gimbal in February, code and operator settings in March.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Rule analysis for the single event |
| 4-6 | Chassis frame, wheel choice, suspension |
| 7 | Yaw bearing between gimbal and chassis |
| 7-9 | Ammo feed, pitch axis, shooter dimensions |
| 9-12 | Hardware diagram, boards, gyro and camera choice |
| 13-15 | Software layers, communication, PID tuning |
| 16-19 | Adaptive first-order filter |
| 19-20 | Kalman filter equations and limits |
| 20-24 | PID basics (textbook material) |
| 24-30 | Generic software testing and continuous integration |
| 30-31 | Schedule by group |
| 31-33 | Staffing, roles, team building |
| 34-35 | Budget and funding |
| 36 | Open-source designs used as references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
