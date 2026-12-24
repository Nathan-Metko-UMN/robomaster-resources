# USTC RoboWalker 2025 sentry technical report: navigation, chassis control and auto-aim

<!-- source: https://bbs.robomaster.com/article/803727 -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: USTC RoboWalker's 2025 sentry report: LiDAR-wheel odometry, mapping, MINCO planning, MPC tracking, chassis force control and auto-aim lessons. -->

Technical report by team RoboWalker (University of Science and Technology of China) on its 2025 RMUC/RMUL sentry. Mostly the ROS2 navigation stack, from odometry to MPC, plus chassis force control and auto-aim lessons. Dated August 2025; tuned to the 2025 field.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/a8c6049af2e54634badc54c41affa0481756104610028/%E4%B8%AD%E7%A7%91%E5%A4%A7%E5%93%A8%E5%85%B52025%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/803727) · 28 pages · RoboWalker, University of Science and Technology of China · 2025

## Key points

- Chassis: two swerve wheels at the rear and two omni wheels at the front, kept narrow for the tunnel. The LiDAR is fixed to the chassis for a rigid mount, and a big-plus-small gimbal carries more ammo and responds faster.
- The sentry has no supercapacitor and runs at about 85 W maximum. Wheel torques come from a pseudoinverse force split, then are shifted toward the slowest wheels on slopes; a wheel spinning freely in the air gets zero torque.
- Power control caps the steering motors first, then scales all drive motor currents by one shared factor. This keeps the computed force split intact.
- Batch-LIWO odometry modifies Point-LIO: it updates on 1 ms batches of points and fuses wheel speed. On one NUC 1240p thread it handles 60,000 points/s at 30-40% load, and stayed stable at 14 rad/s spinning and 3 m/s impacts.
- There is no separate relocalization module. A prebuilt map and start pose are loaded, and startup tolerates about 20 cm and 30 degrees of yaw error. One failure at nationals: false wheel speeds after chassis power loss made odometry drift.
- Perception ports ROG-Map to ROS2 with parallel raycasting and fading of old obstacles. Obstacles are split by height difference and occupancy per x-y cell, which beat PatchWork++ and similar methods in their tests.
- Planner: JPS search, then MINCO trajectories optimized with L-BFGS on a 2D ESDF. Quadratic interpolation fixes vanishing gradients in narrow gaps, and two-stage optimization cut planning time from about 80 ms to 10 ms.
- The MPC tracker is solved as a QP with qpOASES, 40 steps in about 1 ms on average. A second solve slows progress along the path to reduce sideways error in tunnels.
- Admitted weakness: MPC force was not sent as feedforward, so the robot struggled to start from rest. The workaround, a minimum speed command, hurt low-speed tracking and may explain several jams at the tunnel entrance.
- Auto-aim, rebuilt from RM Vision, moved from PID to MPC gimbal control with acceleration, speed and position sent down. The team reports a 32.2% hit rate and 1184 average damage per game, and warns that MPC is hard to tune.
- Aiming lessons: calibrate gyro bias and latency nightly. The same code lagged about 10 ms on infantry but almost none on the sentry, which they blame on geared motors with timing belts. A worn NUC that shut down from vibration also hurt infantry hits.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | System overview, season goals, mechanical layout |
| 3-6 | Embedded layers, chassis kinematics, force split, power control |
| 7 | Navigation stack summary |
| 8-9 | Batch-LIWO odometry and wheel speed fusion |
| 10 | Global localization approach |
| 10-12 | Occupancy grid mapping and obstacle segmentation |
| 13-14 | ESDF versus safe corridors, and ESDF fixes |
| 15-16 | JPS front end and time allocation |
| 16-18 | MINCO optimization in two stages |
| 18-19 | Replanning strategy and flowchart |
| 20-23 | Controller comparison and MPC formulation |
| 23-25 | MPC implementation, delay compensation, known problems |
| 25-27 | Auto-aim upgrades, lessons and match results |
| 28 | Reference projects |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
