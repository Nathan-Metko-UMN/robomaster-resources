# Changkong Yufeng (Nanjing Univ. of Aeronautics and Astronautics) RMUC 2023 Season Plan

<!-- source: https://bbs.robomaster.com/article/9428 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2023 season plan from Changkong Yufeng (NUAA) with rule analysis, plans for every robot, training calendar, inventory and purchasing rules. -->

Full RMUC 2023 season plan by the Changkong Yufeng team of Nanjing University of Aeronautics and Astronautics, issued December 2022. It covers rule analysis, plans for every robot, staffing, training, resources and team rules. Its rule analysis is specific to 2023; later seasons changed the rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202309/09/132742vprt5rrrrxhdg01d.attach/%E5%8D%97%E4%BA%AC%E8%88%AA%E7%A9%BA%E8%88%AA%E5%A4%A9%E5%A4%A7%E5%AD%A6%E9%95%BF%E7%A9%BA%E5%BE%A1%E9%A3%8E%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9428) · 68 pages · Changkong Yufeng, Nanjing University of Aeronautics and Astronautics · 2023

## Key points

- Goals: top 16 at national finals, with a regional top 4 as the minimum. The team reads the 2023 rules as pushing group fights, so it favors accuracy, firepower and mobility. It would build a lob-shot hero but not depend on it, expecting later rules to discourage that tactic.
- Infantry: improve last season's balancing robot. Admitted faults are a chassis plate close to breaking, unstable muzzle speed and trajectory, and jams. Fixes include a new feeder wheel, a single-shot stop and a steadier 3508 motor mount; a double-barrel version needs a better twin-worm feed.
- Sentry: omni wheel chassis with self-adapting independent suspension, 150 W chassis power, double barrels and a bottom ammo feed for 750 preloaded 17 mm projectiles.
- Sentry navigation: multi-line LiDAR was judged too expensive, so the plan is visual SLAM fused with IMU, wheel odometry and radar station data through a two-layer EKF. Path planning uses the ROS Navigation Stack on a 2D map.
- Hero: keep the bottom ammo feed, add a durable single-shot stop to end jams, swap the carbon plate chassis frame for large-section aluminum tube, and try spinning the projectile for stability. A catapult-type hero is early research, meant to avoid sideways drift from uneven friction wheel contact.
- Engineer: for the 6-degree-of-freedom ore exchange, the team puts a gantry robot with a 3-axis gripper first because it is proven, and a robot arm second. Arm inverse kinematics and trajectory planning already work. Priorities: collect ore, exchange, contest ore, then rescue.
- Dart: elastic bands to slow the slide and cut pitch variation, a longer launch stroke, and a magnet-fixed base for yaw stability. A guided dart would use an OpenMV camera and servo-driven tail fins. Target: at least 1 hit per launch window for both guided and unguided darts.
- Radar station: two industrial cameras, one LiDAR and a wide-angle camera on a tripod, with a red-dot sight for fast setup. The older motion-based detection did poorly in matches, so the team is moving to a YOLO network. Limited test space and little match footage are stated risks.
- Drone: quadcopter with 28-inch propellers, quick-release structure, 1500 projectiles and a straight feed into the gimbal. A timing belt lets a small, light motor drive the gimbal. Weight against strength is called the hardest problem.
- Recruiting: about 600 applicants are cut to about 20 through three stages (C language, a C51 smart car, then STM32) from September to May. No prior experience is required.
- Money: about 100,000 yuan from the university, 10,000 yuan from student innovation project funds and 3,000 yuan from club funds. Purchases over 1,000 yuan, or for a project already over budget, need two-person approval, and project budgets are released in stages.
- Routine: weekly all-hands meeting on Sunday, mechanical drawing review on Thursday, four weekday evenings in the lab (19:00-21:30) and all day Saturday (9:00-16:00). Parts are bought or machined only after a project passes its mid-term review.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Season goals and technical targets |
| 10-11 | 2023 rule analysis and tactics |
| 12-18 | Infantry: design, schedule, difficulties |
| 18-21 | Sentry: design and navigation |
| 21-23 | Hero: design and schedule |
| 24-27 | Engineer: gantry versus arm |
| 27-30 | Dart and dart launcher |
| 30-33 | Radar station |
| 33-36 | Drone |
| 36-37 | Operator UI, arm and catapult hero research |
| 37-43 | Team roles and requirements |
| 43-47 | Recruiting and training calendar |
| 48-50 | Inventory, funds, machines and workspace |
| 50-58 | Software tools, handover and budgeting |
| 59-63 | Publicity and sponsorship |
| 64-67 | Team rules, attendance and purchase control |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
