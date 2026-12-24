# Code tour: rm2023_auto_sentry_ws: Taurus 2023 sentry navigation with 2D LiDAR ICP localization

<!-- source: https://github.com/SCAU-RM-NAV/rm2023_auto_sentry_ws -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS Noetic sentry navigation from Taurus (2023): 2D LiDAR ICP localization with an EKF, a path follower that works while the chassis spins, and a Gazebo RMUC field. -->

ROS Noetic workspace (Ubuntu 20.04) that localizes a sentry on a known map with a 2D LiDAR, plans with move_base and follows the path while spinning. The README names an i7-1165G7 onboard computer. It is set up for Gazebo simulation; the launch files shown start no LiDAR, IMU or chassis drivers.

[Repository](https://github.com/SCAU-RM-NAV/rm2023_auto_sentry_ws) · Taurus (South China Agricultural University) · 2023 · license: not stated · commit `be2be56` of 2026-07-23 · [README notes](../repos/scau-rm-nav-rm2023-auto-sentry-ws.md)

## How it runs

1. `simple_meca_car/launch/race.launch` starts Gazebo, spawns the field from `urdf/rmus_map_2.urdf` and the robot from `urdf/waking_robot.xacro` at x 7.5, y 6.0, z 0.25 m, yaw 1.57 rad, then starts the joint and robot state publishers.
2. `auto_nav/launch/navi_simple_meca_car_pid.launch` starts `map_server` with `map/rmuc_map_draw.yaml`, RViz, the localization launch file, `move_base` and the path follower.
3. `scan_to_map/src/scan_to_map_location.cpp`: `MapCallback` turns the occupancy grid into a point cloud. `OdomCallback` queues `odom` messages (default length 300).
4. Same file, `ScanCallback`: for each `/scan` it reads the map to `base_link` transform as first guess, applies a 0.1 m voxel filter, removes points over 1.0 m from the map, then calls `ScanMatchWithICP`.
5. The ICP pose goes out on `location_match`. The 80 Hz EKF (`scan_to_map/param/robot_localization.yaml`) fuses its x, y, yaw with `/odom` vx, vy, `/imu` yaw rate, ax, ay, and velocity commands. Per the README it maintains the map to odom transform.
6. `move_base` runs `global_planner/GlobalPlanner` at 3 Hz on the global costmap (static, obstacle and inflation layers, set in `auto_nav/config/point_pid_params/`). Its own velocity output is remapped away from `/cmd_vel`.
7. `auto_nav/src/pid_position_follow.cpp`: `GlobalPathCallback` stores `/move_base/GlobalPlanner/plan`. A 50 Hz timer calls `Plan`, which takes the robot position plus up to 20 path points, starting near the robot.
8. `GenTraj` in `auto_nav/include/cubic_spline/cubic_spline_ros.h` smooths those points with a cubic spline sampled every 0.1 m.
9. `FollowTraj` in `pid_position_follow.cpp` steers toward the second spline point, rotates the velocity from map to robot frame by the current yaw, and adds a constant spin (3 in the launch file). It publishes `/base_vel`, remapped to `/cmd_vel`.
10. Within `goal_dist_tolerance` (0.25 m) of the path end, `Plan` stops translation and sends one message with `linear.z` = 1 as an arrival flag. The robot keeps spinning until a new path arrives.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/SCAU-RM-NAV/rm2023_auto_sentry_ws/blob/be2be563db77335f5d8641a500515cf736dc62b9/README.md) | Chinese overview: package tree, install steps, launch commands, and the reasons for replacing AMCL with ICP |
| [`src/auto_nav/launch/navi_simple_meca_car_pid.launch`](https://github.com/SCAU-RM-NAV/rm2023_auto_sentry_ws/blob/be2be563db77335f5d8641a500515cf736dc62b9/src/auto_nav/launch/navi_simple_meca_car_pid.launch) | Main launch file; shows which nodes run and which options are commented out |
| [`src/scan_to_map/src/scan_to_map_location.cpp`](https://github.com/SCAU-RM-NAV/rm2023_auto_sentry_ws/blob/be2be563db77335f5d8641a500515cf736dc62b9/src/scan_to_map/src/scan_to_map_location.cpp) | Localization node: scan and map conversion, ICP matching, relocalization service |
| [`src/scan_to_map/include/scan_to_map_location.h`](https://github.com/SCAU-RM-NAV/rm2023_auto_sentry_ws/blob/be2be563db77335f5d8641a500515cf736dc62b9/src/scan_to_map/include/scan_to_map_location.h) | Class `Scan2MapLocation`: every member, threshold and publisher |
| [`src/scan_to_map/param/icp_params.yaml`](https://github.com/SCAU-RM-NAV/rm2023_auto_sentry_ws/blob/be2be563db77335f5d8641a500515cf736dc62b9/src/scan_to_map/param/icp_params.yaml) | ICP thresholds, frames, restricted zones and relocalization settings |
| [`src/scan_to_map/param/robot_localization.yaml`](https://github.com/SCAU-RM-NAV/rm2023_auto_sentry_ws/blob/be2be563db77335f5d8641a500515cf736dc62b9/src/scan_to_map/param/robot_localization.yaml) | EKF inputs, noise matrices and control limits; mostly translated package comments |
| [`src/scan_to_map/launch/`](https://github.com/SCAU-RM-NAV/rm2023_auto_sentry_ws/tree/be2be563db77335f5d8641a500515cf736dc62b9/src/scan_to_map/launch) | Starts the ICP node and the `robot_localization` EKF |
| [`src/auto_nav/src/pid_position_follow.cpp`](https://github.com/SCAU-RM-NAV/rm2023_auto_sentry_ws/blob/be2be563db77335f5d8641a500515cf736dc62b9/src/auto_nav/src/pid_position_follow.cpp) | Path follower: class `RobotCtrl`, timer `Plan`, service `/pid_planner_status` |
| [`src/auto_nav/include/pid_position_follow.h`](https://github.com/SCAU-RM-NAV/rm2023_auto_sentry_ws/blob/be2be563db77335f5d8641a500515cf736dc62b9/src/auto_nav/include/pid_position_follow.h) | `RobotCtrl` declaration and planner states: 0 still, 1 spin in place, 2 follow path |
| [`src/auto_nav/launch/pid_follow_planner.launch`](https://github.com/SCAU-RM-NAV/rm2023_auto_sentry_ws/blob/be2be563db77335f5d8641a500515cf736dc62b9/src/auto_nav/launch/pid_follow_planner.launch) | Follower speeds, spin rate, tolerances and the `/cmd_vel` remap |
| [`src/auto_nav/include/cubic_spline/`](https://github.com/SCAU-RM-NAV/rm2023_auto_sentry_ws/tree/be2be563db77335f5d8641a500515cf736dc62b9/src/auto_nav/include/cubic_spline) | Cubic spline math and the `GenTraj` ROS wrapper |
| [`src/auto_nav/include/utility.h`](https://github.com/SCAU-RM-NAV/rm2023_auto_sentry_ws/blob/be2be563db77335f5d8641a500515cf736dc62b9/src/auto_nav/include/utility.h) | TF helpers: robot pose lookup, pose transforms, distance |
| [`src/auto_nav/config/point_pid_params/`](https://github.com/SCAU-RM-NAV/rm2023_auto_sentry_ws/tree/be2be563db77335f5d8641a500515cf736dc62b9/src/auto_nav/config/point_pid_params) | Costmap settings, plus TEB planner settings that are loaded but not used |
| [`src/auto_nav/map/`](https://github.com/SCAU-RM-NAV/rm2023_auto_sentry_ws/tree/be2be563db77335f5d8641a500515cf736dc62b9/src/auto_nav/map) | Hand-drawn RMUC grid map at 0.05 m per pixel, origin (-6.0, -7.5) m |
| [`src/roborts_msgs/`](https://github.com/SCAU-RM-NAV/rm2023_auto_sentry_ws/tree/be2be563db77335f5d8641a500515cf736dc62b9/src/roborts_msgs) | Custom messages and services: `GameStatus`, `LocationInfo`, `RobotStatus`, `PidPlannerStatus`, `Relocate` |
| [`src/simple_meca_car/`](https://github.com/SCAU-RM-NAV/rm2023_auto_sentry_ws/tree/be2be563db77335f5d8641a500515cf736dc62b9/src/simple_meca_car) | Gazebo robot model, RMUC field and world files |

## To run it on your robot

- Drivers: supply nodes for `/scan` (`LaserScan`), `/odom`, `/imu` and the odom to `base_link` transform, plus a chassis node that reads `/cmd_vel`. There `linear.z` is an arrival flag, not a speed. `/joint_states` is read but has no effect.
- Clock: `navi_simple_meca_car_pid.launch` and `scan_to_map_location.launch` set `use_sim_time` to true, while `robot_localization_icp.launch` sets it to false. Set all of them to false on a real robot.
- Frames: `icp_params.yaml` sets `lidar_frame` to `base_link`, and `ScanCallback` has the LiDAR offset commented out. If your LiDAR is off-center, restore `base_to_lidar_` or convert the scan first.
- Frames: `GetGlobalRobotPose` in `auto_nav/include/utility.h` hard-codes `base_footprint`. Publish that frame or change the string.
- Map: replace `rmuc_map_draw.pgm` and its yaml (resolution, origin) in `auto_nav/map/`. If you use `location_restricted_zone` in `icp_params.yaml`, enter new [x1, y1, x2, y2] boxes.
- Robot size: `robot_radius` is 0.2 m and `inflation_radius` is 1.0 m in the inflation layer of `costmap_common_params.yaml`. Set them for your chassis.
- Speed: set `max_x_speed`, `max_y_speed` (2), `p_value` (1.5), `set_yaw_speed` (3) and `goal_dist_tolerance` (0.25 m) in `pid_follow_planner.launch`.
- EKF: tune `acceleration_limits` and `deceleration_limits` (1.5 for x and y, 9 for yaw) and the noise matrices in `robot_localization.yaml`. Set the ICP variances (0.2, 0.2, 0.1) in `icp_params.yaml`.

## Worth reusing

- `scan_to_map` package: ICP localization for a 2D LiDAR on an occupancy grid. Needs PCL, Eigen, tf2 and `roborts_msgs`.
- `robot_localization.yaml`: worked example of fusing a scan-matching pose with odometry and IMU. Needs the `robot_localization` package.
- `FollowTraj` in `pid_position_follow.cpp`: moves in map directions while the chassis spins. Needs a path and the robot's position and yaw in the same frame.
- `cubic_spline.h` and `cubic_spline_ros.h`: path smoothing with yaw and curvature. Needs Eigen, ROS messages and `tf`.
- `simple_meca_car`: RMUC field and robot model for Gazebo tests. Needs `gazebo_ros` and `xacro`.

## Watch out

- `race.launch` loads `$(find simple_meca_car)/empty_world.world`, but the file is in the `world/` subfolder. Fix the path if the world does not load.
- `ScanCallback` sets `relocalization_result` to false even after a successful relocalization, so the `relocalization` service always returns `success` false. The service also waits with no timeout.
- The follower is not the PID or Bezier tracker the README describes: it uses a cubic spline, and `i_value` and `d_value` are never used. `p_value` only scales a constant speed: 2 x 1.5 = 3, above the "max" of 2, with no slowdown near the goal.
- `Plan` ignores failed TF lookups, `FollowTraj` reads `traj.poses[1]` without a size check, and `JointstateCallback` throws if fewer than two joints arrive. An empty plan does not cancel the old path.
- `game_state_` starts at 4 and `planner_state_` at 2, so the robot spins as soon as the node starts, before any path or `/game_state` message. Planner state 1 spins it in any game state.
- The TEB planner is commented out in the launch file, so editing `teb_local_planner_params.yaml` changes nothing. The follower itself does no obstacle check; avoidance relies on the 3 Hz global replanning.
- `pid.h` lacks the semicolon after its class, and `pid.cpp` discards the result of `LIMIT_MIN_MAX`, so nothing is clamped. The follower does not use this class. `ANGLE_UPPER_THRESHOLD_` in `icp_params.yaml` has a stray underscore and is ignored.
- No license is stated for the repository; `cubic_spline_ros.h` and `example/pid.c` have GPL v3 headers. This tour did not see the middle of `scan_to_map_location.cpp`, including the ICP and relocalization function bodies.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
