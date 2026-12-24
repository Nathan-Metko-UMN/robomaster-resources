# Code tour: Sentry Nav 26: ROS 2 sentry navigation stack, Aurora (Jiangsu University), season 2026

<!-- source: https://github.com/Aurora-UJS/sentry_nav_26 -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Jazzy sentry navigation: live distance-field mapping, JPS and kinodynamic A* planning, quintic trajectory optimization, 50 Hz MPC tracking and an RMUC 2025 simulation. -->

ROS 2 Jazzy packages that take a mecanum sentry from lidar-inertial odometry through mapping and planning to 50 Hz velocity commands. Runs on Ubuntu 24.04, with a Gazebo Harmonic simulation. The simulation path is wired end to end; the tree shows no real-robot launch file and no serial link to the main controller.

[Repository](https://github.com/Aurora-UJS/sentry_nav_26) · AURORA (Jiangsu University) · 2026 · license: not stated · commit `0da2112` of 2026-08-23 · [README notes](../repos/aurora-ujs-sentry-nav-26.md)

## How it runs

1. `src/sentry_bringup/launch/bringup.launch.py` only includes `sim_test.launch.py`. That starts the `rm_sim_26` world, RViz, a static `map` to `odom` transform and teleop, then odometry after 6 s and both planners after 12 s.
2. Submodule `src/small_point_lio` (source not shown) publishes `/Odometry`, including velocity, and the world-frame point cloud `/cloud_registered`.
3. `src/plan_env/src/sensor_processor.cpp`: `processCloud` downsamples to 0.08 m, estimates normals, keeps points from -0.2 to +0.15 m around robot height, raycasts free space and marks cells steeper than 30 deg as obstacles.
4. `src/plan_env/src/map_core.cpp`: `thresholdLogodds` merges live cells (3.5 s timeout) with the static map, and `updateESDF2d` builds the signed distance field (ESDF). `sdf_map.cpp` checks for updates every 0.05 s.
5. `src/sentry_global_planner/src/global_planner_node.cpp`: each `/goal_pose` triggers one JPS search on the prior map. `pushAwayFromObstacles` moves waypoints toward 0.6 m clearance, then `/global_path` is published.
6. `src/sentry_local_planner/src/sentry_local_planner_node.cpp`: a 10 Hz check replans when needed toward a point 2.5 m ahead on `/global_path`. A separate 50 Hz loop tracks, checks the path ahead for collisions, and slows or brakes.
7. `src/path_searching/src/kinodynamic_astar.cpp`: `search` expands acceleration steps within a 40 ms budget, requires 0.28 m clearance and respects one-way regions. `getSamples` returns the path as evenly timed points.
8. `src/sentry_local_planner/src/minco_trajectory.cpp`: `setup` fits quintic segments through the points, then `runOptimization` moves the inner points with NLopt L-BFGS in two stages (8 ms coarse, 12 ms fine).
9. `src/sentry_local_planner/src/trajectory_tracker.cpp`: `compute` uses MPC while spinning at 3 rad/s. In narrow gaps or on slopes it stops spinning, aligns heading and drives at 0.8 m/s. Output goes to `/cmd_vel_world`.
10. `src/sentry_local_planner/src/chassis_cmd_node.cpp`: on every `/chassis/imu` sample it rotates the world-frame command by gyro yaw and publishes body-frame `/cmd_vel`. It sends zero if commands stop for 0.2 s.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Aurora-UJS/sentry_nav_26/blob/0da21120a58ef8039df76de1deca8f92d9ae0c4e/README.md) | Feature list, data-flow diagram, topic tables, install and build commands (Chinese) |
| [`src/sentry_bringup/launch/sim_test.launch.py`](https://github.com/Aurora-UJS/sentry_nav_26/blob/0da21120a58ef8039df76de1deca8f92d9ae0c4e/src/sentry_bringup/launch/sim_test.launch.py) | The real entry point: start order, delays, map and label file paths |
| [`src/sentry_local_planner/config/planner_params.yaml`](https://github.com/Aurora-UJS/sentry_nav_26/blob/0da21120a58ef8039df76de1deca8f92d9ae0c4e/src/sentry_local_planner/config/planner_params.yaml) | Almost all tuning: map, A*, MPC, alignment mode, replanning, stuck detection, safety, optimizer |
| [`src/sentry_local_planner/src/sentry_local_planner_node.cpp`](https://github.com/Aurora-UJS/sentry_nav_26/blob/0da21120a58ef8039df76de1deca8f92d9ae0c4e/src/sentry_local_planner/src/sentry_local_planner_node.cpp) | Top-level local node: parameters, odometry, replanning, control loop, stuck handling (middle part not reviewed) |
| [`src/sentry_local_planner/include/sentry_local_planner/planner_fsm.hpp`](https://github.com/Aurora-UJS/sentry_nav_26/blob/0da21120a58ef8039df76de1deca8f92d9ae0c4e/src/sentry_local_planner/include/sentry_local_planner/planner_fsm.hpp) | IDLE, EXEC, SLOWDOWN, BRAKE state machine (described by the README, source not shown) |
| [`src/sentry_local_planner/include/sentry_local_planner/safety_monitor.hpp`](https://github.com/Aurora-UJS/sentry_nav_26/blob/0da21120a58ef8039df76de1deca8f92d9ae0c4e/src/sentry_local_planner/include/sentry_local_planner/safety_monitor.hpp) | Look-ahead collision check on the running trajectory (source not shown) |
| [`src/sentry_local_planner/src/trajectory_tracker.cpp`](https://github.com/Aurora-UJS/sentry_nav_26/blob/0da21120a58ef8039df76de1deca8f92d9ae0c4e/src/sentry_local_planner/src/trajectory_tracker.cpp) | Normal MPC mode, narrow-gap and slope alignment mode, crawl fallback, speed slew limits |
| [`src/sentry_local_planner/include/sentry_local_planner/mpc_controller.hpp`](https://github.com/Aurora-UJS/sentry_nav_26/blob/0da21120a58ef8039df76de1deca8f92d9ae0c4e/src/sentry_local_planner/include/sentry_local_planner/mpc_controller.hpp) | Linear MPC on a 2D double integrator, 10 steps, matrices factored once per configuration |
| [`src/sentry_local_planner/src/minco_trajectory.cpp`](https://github.com/Aurora-UJS/sentry_nav_26/blob/0da21120a58ef8039df76de1deca8f92d9ae0c4e/src/sentry_local_planner/src/minco_trajectory.cpp) | Quintic trajectory, collision, one-way, smoothness and speed or acceleration costs |
| [`src/path_searching/src/kinodynamic_astar.cpp`](https://github.com/Aurora-UJS/sentry_nav_26/blob/0da21120a58ef8039df76de1deca8f92d9ae0c4e/src/path_searching/src/kinodynamic_astar.cpp) | Kinodynamic A* with a direct polynomial shot to the goal and partial-path salvage |
| [`src/plan_env/src/`](https://github.com/Aurora-UJS/sentry_nav_26/tree/0da21120a58ef8039df76de1deca8f92d9ae0c4e/src/plan_env/src) | Sensor processing, sliding ring-buffer map, distance field, one-way and obstacle label layer |
| [`src/sentry_global_planner/`](https://github.com/Aurora-UJS/sentry_nav_26/tree/0da21120a58ef8039df76de1deca8f92d9ae0c4e/src/sentry_global_planner) | JPS global planner node, prior map loader, `global_planner_params.yaml` |
| [`src/sentry_bringup/map/`](https://github.com/Aurora-UJS/sentry_nav_26/tree/0da21120a58ef8039df76de1deca8f92d9ae0c4e/src/sentry_bringup/map) | RMUC 2025 map image, its YAML, and `rmuc_2025.trav.yaml` with labeled regions |
| [`src/sentry_trav_rviz_plugin/`](https://github.com/Aurora-UJS/sentry_nav_26/tree/0da21120a58ef8039df76de1deca8f92d9ae0c4e/src/sentry_trav_rviz_plugin) | RViz panel and tool for drawing free, obstacle and one-way polygons |
| docs/ and scripts/diag/ | Review notes, deadlock report, and scripts that record tracking error, false obstacles and ramp behavior |
| [`src/sentry_sim/`](https://github.com/Aurora-UJS/sentry_nav_26/tree/0da21120a58ef8039df76de1deca8f92d9ae0c4e/src/sentry_sim) | Separate simple simulation with its own robot model and controllers; not started by `sim_test.launch.py` |

## To run it on your robot

- Robot size: in `planner_params.yaml` set `search.robot_radius`, `minco_opt.robot_radius` (both 0.3 m), `search.accept_clearance` (0.28 m), `safety.margin_*` and `corridor_*` distances. Also `jps.safety_dist` (0.3 m) in `global_planner_params.yaml`.
- Motion limits: `search.max_vel` 3.0 m/s, `search.max_acc` 2.0 m/s^2 and `controller.spin_rate` 3.0 rad/s in `planner_params.yaml`. A comment says 3.0 m/s^2 tipped their robot over while spinning at 3 rad/s.
- Main controller: no serial node is in the tree. Send `/cmd_vel_world` to your board, implement the `ChassisYawEstimator` logic and the 0.2 s timeout there, and remove `chassis_cmd_node` from `planner.launch.py`.
- Map: replace the `rmuc_2025` files in `src/sentry_bringup/map/`. The names are hard-coded in `sim_test.launch.py` and `planner.launch.py`. In the local static layer, any pixel at 250 or below counts as occupied.
- Frames: `sim_test.launch.py` publishes a zero `map` to `odom` transform as a placeholder. Both planners use the map directly in `odom`, so add relocalization or start the robot exactly at the map zero pose.
- Lidar mounting: set `sdf_map.cloud_min_height` (-0.2 m) and `cloud_max_height` (0.15 m) relative to odometry height, which `sdf_map.cpp` clamps to +/-0.5 m. `sensor_processor.cpp` drops points within 0.6 m of the robot.
- Topics: `sdf_map.cloud_topic` and `manager.odometry` are parameters, but `sentry_local_planner_node.cpp` also subscribes to a hard-coded `/Odometry`. The IMU topic is `imu_topic` in `chassis_cmd_node.cpp`.
- Chassis type: `mpc_controller.hpp` assumes the robot can accelerate in any direction. Mecanum, omni wheel and swerve chassis fit; a differential or wheel-legged chassis needs a new model and tracker.

## Worth reusing

- `chassis_yaw_estimator.hpp`: gyro yaw integration with odometry correction only below 0.5 rad/s. One header, standard library only, with unit tests. Easy to move to firmware.
- `mpc_controller.hpp`: small position and velocity tracking MPC that solves one pre-factored system per tick. One header, needs only Eigen.
- `map_core.cpp` with its headers: sliding 2D occupancy grid and distance field with obstacle timeout. No ROS calls in the shown source; uses Eigen.
- `sensor_processor.cpp`: separates walls from drivable slopes by surface normal, which tolerates pose error while spinning. Needs PCL and `MapCore`.
- `traversability_layer.cpp` plus `sentry_trav_rviz_plugin`: draw one-way steps and hidden pits in RViz, then query them in a planner. Needs yaml-cpp, Eigen, Qt and RViz.
- `scripts/diag/tracking_recorder.py`: sends a goal and logs cross-track error, speed and plan-to-plan jitter to CSV. Needs `rclpy` and the same topic names.

## Watch out

- Spins without a goal: with no trajectory, `TrajectoryTracker::compute` commands 3 rad/s on flat, open ground. Lift the wheels or set `controller.spin_rate` to 0 for first tests.
- Two publishers on `/cmd_vel`: `sim_test.launch.py` starts keyboard teleop by default next to `chassis_cmd_node`. Use `start_teleop:=false` for autonomous runs. Teleop also needs `gnome-terminal` and the path `~/sentry_nav_26`.
- Global planner `mode: "online"` will fail with the shipped YAML: `SDFMap::initMap` defaults to `use_global_map` true with an empty `global_map_path` and throws. Keep `prior` or add the `sdf_map` parameters.
- The label layer is not off in simulation. README and launch comments say it is disabled by default, but `rmuc_2025.trav.yaml` holds one one-way region and `sim_test.launch.py` passes it to both planners.
- Code defaults differ from the YAML: `corridor_enter_dist` 0.55 vs 0.30 m, `min_turn_radius` 0.6 vs 1.2 m, `minco_opt.dist0` 0.05 vs 0.30 m, `occ_timeout` 0 (off) vs 3.5 s. The map resolution key is spelled `resolusion_`.
- `getOnewayDistance` in `traversability_layer.cpp` multiplies a 3-4 chamfer count by cell size without dividing by 3, so distances look about 3 times too large. Check how `jps_searcher.hpp` (not shown) uses them.
- Possible data race: replanning runs in a second thread, and the shown parts of `sdf_map.cpp` and `map_core.cpp` have no lock around the distance field. Check the headers before relying on it.
- No repository-level license is in the file tree; only `sentry_bringup`, `sentry_msgs` and `sentry_sim` have a LICENSE file. Ask the team before reusing the planners. Set a build type too: the README says unoptimized A* is far too slow.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
