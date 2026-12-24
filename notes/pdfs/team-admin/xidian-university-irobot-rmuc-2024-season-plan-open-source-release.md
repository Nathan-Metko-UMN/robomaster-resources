# Xidian University IRobot: RMUC 2024 season plan (open-source release)

<!-- source: https://bbs.robomaster.com/article/9577 -->
<!-- section: team-admin/season-plans -->
<!-- about: Xidian University IRobot's 2024 season plan: 2023 lessons, design targets and option comparisons for every robot, team roles, inventory and budget. -->

The full 2024 season plan of team IRobot, Xidian University (Xi'an), dated December 2023. It covers goals, a review of 2023, plans for every robot type, team roles, inventory, budget and publicity. These are plans, not results, and later seasons changed the 2024 rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/11/214047bun31v7ujlbmp2bm.attach/赛季规划%2B西安电子科技大学IRobot%2BRM2024%20赛季规划开源.pdf) · [Forum post](https://bbs.robomaster.com/article/9577) · 122 pages · IRobot, Xidian University · 2024

## Key points

- 2023 mistakes they admit: a risky 6-axis engineer arm with poorly checked link lengths and hard stops only reached level 1 exchange within the size limit and was dropped. At nationals they could exchange level 4 ore while most rivals did level 5, and they blame the lost economy for their exit.
- Other 2023 lessons: weak vetting of members, reserve members ignored until most left, too little operator practice, and poor documentation. A very low final report score meant starting regional matches 75 gold down.
- Infantry plan: waist-level ammo feed, 500+ projectiles preloaded, 20 Hz fire without jams, muzzle speed within 0.5 m/s, and mass under 17 kg (was 18.55 kg). The chassis uses a cross-shaped frame and single-side wheel mounts, with swerve or two swerve plus two omni wheels preferred.
- Wheel-legged balancing infantry targets: jump a 20 cm step, land a 50 cm drop, stop from 2.5 m/s within 1 m, and hold position within 5 cm on a 17 degree slope. The plan is LQR plus Kalman filtering for attitude and wheel slip, with an H7 board and MPC on a NUC as upgrades.
- Hero: two shooters developed in parallel, pneumatic and three-friction-wheel. The pneumatic goal is a steady 15.5 m/s and under 20 cm spread at 25 m, but at 0.7 MPa chamber pressure the average speed still fell short. Gimbal mass and airtightness are the other named risks.
- Engineer: after scoring the options they chose a gantry with a small arm over a full 6-axis arm. Goals are three silver ores in 10 s and two gold ores in 20 to 30 s, using separate extending mechanisms, chain-driven lift and a custom controller.
- Sentry: four-wheel swerve chassis with two small gimbals under 2 kg each, a gooseneck feed path meant to pass 1,000 projectiles without a jam, and two NUCs so aiming and navigation fail separately. Navigation uses Point-LIO/Faster-LIO, A* and a behavior tree, with a 0.1 m position error goal.
- Dart: they chose a spring launcher because friction wheels are temperature sensitive and hard to tune on site. Pitch covers 25 to 45 degrees on twin lead screws, a self-locking screw holds yaw, and a gripper arm should load two darts in 15 s. Unguided darts come first; guided ones stay exploratory.
- Radar: the main experiment is replacing LiDAR with camera-only ranging, since point cloud processing was slower than the cameras. Stereo SGBM is the fallback and learned depth estimation the stretch goal, with map 'wall' limits to reject impossible jumps.
- Budget is 200,000 yuan: 100,000 for travel, 15,000 each for infantry, hero and sentry, 10,000 each for balancing infantry, engineer, drone and radar, and 5,000 each for dart, operations and field props. University funding is usually about 400,000 yuan a year.
- Management: 29 full and 28 reserve members in crossed technical, robot and test groups. Robot groups meet weekly and technical groups every two weeks. Members of other robot groups join acceptance tests so nobody goes easy on their own robot.

## Where to look

| Pages | Topic |
|---|---|
| 5-10 | Team status, season goals and how they plan to reach them |
| 11-13 | Review of the 2023 season and lessons |
| 13-15 | Reading of the 2024 rule changes |
| 15-27 | Infantry: option comparison, targets, schedule |
| 27-32 | Balancing infantry |
| 32-40 | Hero, including pneumatic and three-wheel shooters |
| 40-49 | Engineer: scored options, arm, ore exchange |
| 50-60 | Sentry: chassis, dual gimbals, navigation |
| 60-65 | Drone |
| 65-69 | Dart and dart launcher |
| 70-76 | Radar station |
| 76-83 | Semi-automatic infantry and operator UI |
| 83-87 | Technology reserve lists by group |
| 88-98 | Team structure, roles and headcount |
| 99-111 | Resources, inventory, tools and budget |
| 112-121 | Publicity, merchandise and sponsorship |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
