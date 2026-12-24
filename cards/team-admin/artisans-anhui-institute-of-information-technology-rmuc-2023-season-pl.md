# Artisans (Anhui Institute of Information Technology) RMUC 2023 Season Plan

<!-- source: https://bbs.robomaster.com/article/9231 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2023 season plan from the Artisans team, with performance targets for each robot, training schedules, budget lessons and team rules. -->

Season plan for RMUC 2023 by the Artisans team, released December 2022. It covers rule analysis, goals for every robot, team structure, training, inventory, budget problems and team rules. It is a plan, not a build report, and it relies on 2023 rules that later seasons changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/21/212459xirlkk5umwu4ukyh.attach/%E5%AE%89%E5%BE%BD%E4%BF%A1%E6%81%AF%E5%B7%A5%E7%A8%8B%E5%AD%A6%E9%99%A2-Artisans%E6%88%98%E9%98%9F-%E8%B6%85%E7%BA%A7%E5%AF%B9%E6%8A%97%E8%B5%9B.pdf) · [Forum post](https://bbs.robomaster.com/article/9231) · 83 pages · Artisans, Anhui Institute of Information Technology · 2023

## Key points

- Infantry targets: 98% hits at 3 m and over 90% at 5 m, up to 20 rounds/s, muzzle speed variation within 0.5 m/s, and gimbal pitch from 30 degrees down to 45 degrees up. Budget is 19,000 per robot (presumably yuan): chassis 5,500, gimbal 9,000, vision 4,500.
- Sentry plan for its first season off the rail: omni wheel chassis, two yaw axes with two barrels, and LiDAR with ROS for position. Magazine and feeder wheel sit on the chassis to cut gimbal inertia, feeding through a 3D-printed path with an 18 mm radius.
- Hero targets: 90% hits at 5 m and 85% at 10 m with 42 mm projectiles at 15 m/s. The team plans a smaller magazine to save weight, a new pitch axis mounting position to lower the center of gravity and steady the gimbal, and separate PID settings for lob shots.
- Engineer plan: two suction cups with printed supports against deformation, an internal friction wheel mechanism to flip ore, storage for one extra ore, and adaptive suspension. The obstacle block gripper uses a motor so that it needs no air bottle.
- Drone: last season's gimbal jammed. The new one replaces the V-groove bearing that holds back single rounds with a U-groove bearing for more contact with the projectile. Repeated tests narrowed the key feed path dimension to a 0.1 mm range, though the plan does not say which dimension.
- Radar station layout: three cameras and one LiDAR, with the left camera angled 10 degrees and the right 20 degrees from the LiDAR axis. Deep learning detects dart launches, and warnings reach operators through the custom UI.
- Existing technology: a synchronous buck-boost supercapacitor controller on an STM32F334, and power rune prediction that fits the phase with Ceres least squares using the rotation between two frames.
- Operator interface rules: one key resets the robot to its start state, one key locks gimbal and chassis, and key count stays low. A timer checks data links, warns the operator on the UI and shuts down the faulty mode.
- Budget lessons: the first plan exceeded available funds by over 10,000 (presumably yuan). Causes were weak purchase review, too many storage boxes, parts lost while tidying the lab, inaccurate aluminum tube cuts and wrong drawings sent to outside machinists.
- Recruit training has dated schedules from October to February. Embedded recruits go from CubeMX and timers through CAN, encoders and buck/boost circuits to PID. Two screening projects follow: closed-loop motor speed control, and sending range sensor readings to a PC. Recruits then join a robot group.
- Attendance is tracked by location check-in. Under 29 hours for two weeks in a row leads to a talk, and three weeks leads to being asked to leave. The team wants fewer than 40% of veterans to leave by season end.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Team goals |
| 9-11 | 2023 rule analysis and tactics |
| 11-16 | Infantry goals and budget |
| 16-20 | Sentry design |
| 20-25 | Hero design |
| 25-28 | Engineer design |
| 28-31 | Dart system |
| 31-33 | Radar station |
| 33-36 | Drone |
| 37-38 | Operator interface and custom UI |
| 39-41 | Existing technology and research goals |
| 42-50 | Team roles, recruiting and promotion |
| 50-56 | Training schedules by group |
| 57-59 | Parts and tool inventory |
| 61-64 | Reference links, overspending and fixes |
| 65-72 | Publicity, sponsorship and past awards |
| 73-82 | Team rules: recruiting, meetings, attendance, purchasing, projects |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
