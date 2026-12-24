# BNGU (Beijing Jiaotong University) RMUC 2024 Season Plan

<!-- source: https://bbs.robomaster.com/article/9588 -->
<!-- section: team-admin/season-plans -->
<!-- about: Season plan of a low-budget team entering its first RMUC in 2024, with pros and cons of design options for each robot, a 36,000 yuan budget and management lessons. -->

Season plan published December 2023 by BNGU, the Beijing Jiaotong University team, for its first University Championship (RMUC 2024). It covers goals, robot choices, team structure, budget and publicity for a young, low-budget team. Its rule analysis applies to the 2024 season only.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/18/223516zxjj6jzxthgh0xjt.attach/%E5%8C%97%E4%BA%AC%E4%BA%A4%E9%80%9A%E5%A4%A7%E5%AD%A6BNGU%E6%88%98%E9%98%9F%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/9588) · 36 pages · BNGU, Beijing Jiaotong University · 2024

## Key points

- Low-budget start: in 2023 the school gave only 5,000 yuan. The team spent slightly over 10,000 yuan on two infantry robots and a sentry, used some of the same parts as a DJI kit robot, and won second prize (lower division) in University League 3V3.
- The 2024 budget is about 36,000 yuan: sentry 14,000, infantry 12,000, hero 4,000, engineer 4,000, dart 1,000, operations 2,000, drone and radar 0 (the listed items add up to 37,000). The gap is about 20,000 yuan, covered by members at under 1,000 yuan each.
- To save design work, hero and engineer share one mecanum chassis with adaptive suspension, and the sentry's small gimbal is shared with the infantry. The swerve chassis, sentry chassis and sentry large gimbal were developed before the season.
- Infantry plan: a chassis with two swerve modules, a mid-mounted ammo feed and single-camera auto-aim using classical vision. The mid feed keeps the gimbal's mass properties constant with a shorter ammo path than a bottom feed, but makes the yaw area bulky.
- Hero plan: bottom ammo feed and friction wheels, so it can share the infantry gimbal framework. Listed drawbacks are no experience with 42 mm feeder wheels and accuracy that changes with temperature and humidity. Its main job is destroying the outpost from long range, not ground fights.
- Lessons from 2023: Snail motors on the friction wheels had too little torque to clear a jam, so M3508 motors were planned for 2024. The gimbal (yaw on an IMU speed-loop PID, pitch on motor encoder feedback, no filtering) visibly oscillated, so gravity compensation was planned.
- Engineer plan: a lift platform with a small arm, judged cheaper and easier to solve than a large arm though slightly slower, with ore stored inside the lift. Suction cup or ducted fan was still to be tested; a claw was seen as hard to fit in the resource island tunnel.
- Sentry plan: omni wheel chassis with a large and a small gimbal, so it can cover two directions and keep spinning. Autonomous navigation was not expected to be usable in 2024; the team only aimed to gain experience with ROS2, sensor fusion and ICP point cloud matching.
- Scope was cut on purpose: the drone was dropped, the dart system only had to throw a dart 10 m to pass technical review and inspection, and radar work stopped at collecting and first processing of sensor data. The custom controller depended on spare resources.
- The team admits that 2023 management was disorganized: the project manager did not do the job, so work ran late and was unevenly shared. For 2024 the captain manages projects directly, and temporary project groups draw members from the permanent technical groups.
- Recruiting moved from training plus a test to training plus an internship with real tasks guided by older members, to stop people slacking after passing an exam. Members who miss their tasks before winter break are moved down a level.

## Where to look

| Pages | Topic |
|---|---|
| 5-7 | Team background, season goals, management changes and progress tracking |
| 8 | Lessons from 2023 and reading of the 2024 rules |
| 9-11 | Infantry: drive, auto-aim, ammo feed and shooter options |
| 11-13 | Hero: chassis, suspension and launch method options |
| 13-15 | Engineer: chassis, arm and gripper options |
| 15-17 | Sentry: navigation sensors, aiming and gimbal layouts |
| 17 | Drone: short analysis and decision to drop it |
| 17-19 | Dart: development stages, loading and launch options |
| 19-20 | Radar station: marking rules and development stages |
| 20-22 | Operator UI, custom controller and technology reserve |
| 23-24 | Team structure and roles |
| 25-27 | Last season's spending, parts in stock and 2024 budget |
| 28-32 | Publicity goals, platform targets and calendar |
| 33-35 | Sponsorship targets, tiers and benefits |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
