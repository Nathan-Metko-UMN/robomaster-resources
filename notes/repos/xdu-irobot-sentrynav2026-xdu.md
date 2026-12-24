# SentryNav2026_XDU: ROS 2 sentry navigation and decision stack, Xidian University, 2026

<!-- source: https://github.com/XDU-IRobot/SentryNav2026_XDU -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble and Nav2 navigation and decision stack for Xidian University's 2026 sentry, with Livox MID360 localization, custom planner, controller and costmap plugins, and a behavior tree. -->

Autonomous navigation and decision software for the 2026 RoboMaster sentry of IRobot, Xidian University. It covers LiDAR-inertial odometry, relocalization, Nav2 planning and control, a behavior tree, CAN communication and referee system input. Simulation and mapping tools and logs from 2026 are included.

[Repository](https://github.com/XDU-IRobot/SentryNav2026_XDU) · C++ · IRobot (Xidian University) · 2026 · license: not stated · last change 2026-12-01 · **[Code tour](../code-tours/xdu-irobot-sentrynav2026-xdu.md)**

## What you need

- Ubuntu 22.04
- ROS 2 Humble with Nav2, RMW set to `rmw_cyclonedds_cpp`
- C++17 compiler, PCL, OpenCV, Pangolin
- Livox MID360 LiDAR
- Intel RealSense D435 depth camera, feeding the costmap voxel layer
- Odin LiDAR, only for the Odin relocalization mode
- Onboard computer (the README calls it a NUC, model not stated) with a CAN link to the embedded controller
- Gazebo for the target tracking simulation

## Build and run

1. Install system dependencies: `bash script/depend_install.sh`
2. Build everything: `bash script/build.sh`. It builds Pangolin, then lightning-lm on its own, then the full colcon workspace. The README advises against building lightning-lm in parallel with other packages.
3. Set LiDAR extrinsics in `src/bringup/config/lidar.yaml` and CAN settings in `src/bringup/config/can_params.yaml`.
4. Choose a localization mode by commenting nodes in or out in `src/bringup/config/sequential_nodes.yaml`: LiDAR relocalization, LiDAR odometry only, or Odin relocalization.
5. To map, start the LiDAR with `ros2 launch livox_ros_driver2 msg_MID360_launch.py`, then run `ros2 run lightning run_slam_online --config ./src/bringup/config/default_livox.yaml`.
6. Save the map: `ros2 service call /lightning/save_map lightning/srv/SaveMap "{map_id: 'new_map'}"`
7. For relocalization, convert the PCD with `pcd_to_nav_map`, then put `map.pcd`, `map.pgm` and `map.yaml` in `src/bringup/map/`. Test with `ros2 run lightning run_loc_online --config ./src/bringup/config/default_livox.yaml`.
8. Start navigation with `bash start.sh`. For simulation, use `ros2 launch sim sim.launch.py`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/XDU-IRobot/SentryNav2026_XDU/blob/main/README.md) | Architecture, package tables, build and start commands, data flow, key topics |
| [`src/bringup/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/main/src/bringup) | Central launch sequence and the parameter files for all subsystems, including `config/nav2_params.yaml` |
| [`src/bringup/config/sequential_nodes.yaml`](https://github.com/XDU-IRobot/SentryNav2026_XDU/blob/main/src/bringup/config/sequential_nodes.yaml) | List of nodes to start; selects the localization mode |
| [`src/navigation/sentry_navigation/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/main/src/navigation/sentry_navigation) | TF tree management and Nav2 launch |
| [`src/navigation/nav2_plugins/elastic_tracker_nav2/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/main/src/navigation/nav2_plugins/elastic_tracker_nav2) | Global planner that follows a moving target using MINCO trajectory optimization |
| [`src/navigation/nav2_plugins/pri_adaptive_mppi/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/main/src/navigation/nav2_plugins/pri_adaptive_mppi) | MPPI controller with uphill, downhill and normal modes |
| [`src/navigation/nav2_plugins/teammate_cost_layer/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/main/src/navigation/nav2_plugins/teammate_cost_layer) | Costmap layer that adds a circular cost gradient around teammates |
| [`src/decision/sentry_nav_bt/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/main/src/decision/sentry_nav_bt) | Behavior tree for navigation, shooting and strategy |
| [`src/communication/can_comm/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/main/src/communication/can_comm) | Two-way CAN link between onboard computer and embedded controller; bundles librm |
| [`src/communication/rm_referee_ros2/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/main/src/communication/rm_referee_ros2) | Referee system data parser and mock |
| [`src/perception/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/main/src/perception) | Super-LIO, LiDAR and depth camera drivers and filters, lightning-lm |
| [`src/tools/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/main/src/tools) | Gazebo simulation, referee mock, PCD to map converter, IMU tilt calibration, rosbag recorder |

## Good to know

- No license is stated for the repository as a whole. The README lists Super-LIO as GPL-3.0, GCOPTER as MIT, and librm and rm_referee_ros2 as Apache-2.0. It gives no license for Elastic-Tracker or Lightning-LM.
- Relocalization mode needs `Lightning-LM` and `tf_odom_publisher` enabled and `tf_only_odom` disabled. Odometry-only mode reverses all three.
- Odin mode uses the sensor's built-in SLAM and relocalization. It needs `Odin-Driver` and `Odin-TF` enabled, and the Livox driver, LiDAR filter, Super-LIO and Lightning-LM disabled.
- The CAN package is the link in current use. The USB serial package `serial_comm` is deprecated and kept only for reference.
- For another robot, change at least the LiDAR extrinsics and CAN parameters, and make your own map. The robot's own points are removed by a box filter in `cpp_lidar_filter`, so its bounds probably need changing too.
- Teammate avoidance depends on referee system data: positions pass through `rm_referee_ros2` and `ground_pos_relay` before reaching the costmap layer.
- The README gives no measured results such as localization error, top speed or CPU load, and does not describe the chassis or the embedded controller firmware.
- The top level also holds a navigation experience document in Chinese, University Championship and University League map folders, and behavior tree logs in `26UC_data/`. Their contents were not reviewed for this note.
- The README's contact says they have retired from the team and may not reply quickly.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
