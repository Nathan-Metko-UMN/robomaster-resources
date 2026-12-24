# Sentry Nav 26: ROS 2 Jazzy sentry navigation stack, Aurora (Jiangsu University), 2026

<!-- source: https://github.com/Aurora-UJS/sentry_nav_26 -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Jazzy sentry navigation stack from Aurora (Jiangsu University) with LIO, ESDF mapping, JPS, kinodynamic A*, MINCO, 50 Hz MPC and an RMUC 2025 Gazebo simulation. -->

Autonomous navigation stack for a RoboMaster sentry by team Aurora of Jiangsu University. It covers lidar-inertial localization, online mapping, global planning, local trajectories and 50 Hz tracking. The full loop runs in Gazebo on the RMUC 2025 field; real-robot support is marked partial.

[Repository](https://github.com/Aurora-UJS/sentry_nav_26) · C++ · AURORA (Jiangsu University) · 2026 · license: not stated · last change 2026-08-23 · **[Code tour](../code-tours/aurora-ujs-sentry-nav-26.md)**

## What you need

- Ubuntu 24.04, or a Fedora host with Podman using the supplied container
- ROS 2 Jazzy
- Gazebo Harmonic for simulation
- C++17 or newer
- Eigen3, PCL, OpenCV, NLopt, tf2
- `rmw_zenoh_cpp` middleware (recommended); a CycloneDDS config is included as fallback
- Livox lidar with IMU; the LIO has configs for Mid360 and Unilidar L2
- Optional NVIDIA GPU for the higher-accuracy RGL lidar simulation; `gpu_lidar` is the other mode
- On a real robot: chassis IMU and an embedded controller that rotates world-frame velocity commands

## Build and run

1. Install the apt packages listed in the README (Nav2, ros-gz, `ros-jazzy-rmw-zenoh-cpp`, NLopt, PCL, Eigen, OpenCV).
2. `git clone --recurse-submodules https://github.com/Aurora-UJS/sentry_nav_26`; if submodules are missing, run `git submodule update --init --recursive`.
3. `source /opt/ros/jazzy/setup.bash`, then `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=RelWithDebInfo`.
4. `export RMW_IMPLEMENTATION=rmw_zenoh_cpp`, then start the router in its own terminal: `ros2 run rmw_zenoh_cpp rmw_zenohd`.
5. In a second terminal: `source install/setup.bash`, then `ros2 launch sentry_bringup bringup.launch.py`. The planners start about 12 s after launch.
6. In RViz2, click 2D Goal Pose to send a target on `/goal_pose`.
7. Container route: `./scripts/podman-dev.sh submodules`, then `build-image`, `build`, and `zenoh`, `bringup`, `teleop` in three terminals.
8. To tune live, set `debug_mode` to true in `planner_params.yaml`, then use `ros2 param set`. Keep it false for matches.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Aurora-UJS/sentry_nav_26/blob/master/README.md) | Architecture, topics, parameter tables, module status and debugging tips (Chinese) |
| `src/sentry_bringup/` | Top-level launch files, RViz config and the RMUC 2025 static map |
| `src/plan_env/` | Online occupancy grid, slope and wall classification, distance field (ESDF) |
| `src/sentry_global_planner/` | Jump Point Search global planner and map loading |
| `src/path_searching/` | Kinodynamic A*, polynomial solver and geometry regression tests |
| `src/sentry_local_planner/` | Replanning, MINCO optimizer, MPC tracker, safety monitor and state machine |
| `src/sentry_local_planner/config/planner_params.yaml` | Main tuning file for speed, clearance, replanning and MPC |
| `src/sentry_trav_rviz_plugin/` | RViz plugin for drawing free, obstacle and one-way regions |
| `src/small_point_lio/` | Submodule: lidar-inertial odometry |
| `src/rm_sim_26/` | Submodule: RMUC 2025 Gazebo world |
| `docs/TRAVERSABILITY.md` | Region label format, planner rules and known limits |
| `docs/REVIEW.md` | Code audit with bugs and planned improvements |

## Good to know

- Real-robot use needs work: change the LIO input topics, replace the placeholder static `map` to `odom` transform with AMCL or visual localization, and move `chassis_cmd_node` logic into the embedded controller.
- Velocity is output in the world frame on `/cmd_vel_world` and rotated using gyro yaw, because LIO yaw is 50 to 70 ms old, too late for 50 Hz control while spinning.
- In narrow passages and on slopes the robot stops spinning, aligns its heading and drives through at constant low speed. If planning fails 5 times in a row, a slow crawl mode takes over.
- Always set the build type. With colcon's default of no optimization, one A* expansion took 35 to 56 ms and used up the replanning time budget.
- Defaults are 3.0 m/s and 2.0 m/s² limits. The team lowered acceleration from 3.0 after the robot tipped over while spinning at 3 rad/s.
- Lidar mounted high cannot see step faces, so drop-only steps look like flat ground. One-way labels in a `.trav.yaml` file fix this, but the shipped file is empty and the feature is off by default.
- Global planning uses a prior map by default. The `online` mode is untested end to end and crashes if enabled as is, because `sdf_map.*` parameters are missing.
- Not implemented: multi-layer occupancy for low-clearance passages, time-decay voxels, frustum clearing and online traversability fusion. The README reports 46 unit test cases; full launch integration tests are missing.
- The README says BSD-3-Clause, but GitHub detects no license and no LICENSE file is in the top-level list. Confirm with the team before reuse, and check submodule licenses separately.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
