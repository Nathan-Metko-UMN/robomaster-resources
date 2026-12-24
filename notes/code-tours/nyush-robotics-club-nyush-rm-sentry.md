# Code tour: nyush_rm_sentry: ROS 2 sentry navigation, decision, auto-aim; NYU Shanghai, 2026

<!-- source: https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: NYU Shanghai's 2026 sentry stack in ROS 2 Humble: Mid-360 localization, Nav2, behavior tree strategy, auto-aim and a Gazebo RMUL 2026 field. -->

ROS 2 Humble software for a sentry's onboard computer: Livox Mid-360 localization, Nav2, a BehaviorTree.CPP match strategy and camera auto-aim, plus Gazebo simulation. Firmware shows up only as backup copies such as `robot_cmd.c`. The default match tree has three simple states; power rune detection is unfinished.

[Repository](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry) · NYUSH Robotics (New York University Shanghai) · 2026 · license: MIT · commit `2ce6e1a` of 2026-08-13

## How it runs

1. `rm_nav_bringup/launch/bringup_real.launch.py` starts `livox_ros_driver2_node` (10 Hz, frame `livox_frame`), the IMU filter on `/livox/imu`, and the robot model from `sentry_robot_real.xacro`. `bringup_sim.launch.py` starts Gazebo instead of the lidar driver.
2. `ground_segmentation_node` (settings in `segmentation_real.yaml`) splits the cloud and outputs `/segmentation/obstacle`. `pointcloud_to_laserscan_node` flattens points from -1.0 to 0.1 m height and 0.45 to 10 m range into `/scan`.
3. `bringup_real.launch.py` runs FAST-LIO or Point-LIO for odometry. With `mode:=nav`, `localization` selects `slam_toolbox`, `amcl` or `icp` (ICP starts after 7 s). `mode:=mapping` runs `async_slam_toolbox_node`.
4. `rm_navigation/launch/bringup_rm_navigation.py` starts Nav2 in `nav2_container`. `nav2_params_real.yaml` uses the NavFn planner and TEB controller at 20 Hz; `nav2_params_sim.yaml` uses MPPI at 25 Hz.
5. `rm_behavior_tree.launch.py` loads `config/<style>.xml`. Per `README_BEHAVIOR_TREE_FLOW.md`, `center_attack_simple.xml` reads `robot_status` and `game_status` each tick and enters match logic only when `game_progress == 4`.
6. That tree sends the robot to `Center2026` (6.33, 4.32). Within 0.35 m it stops scanning, allows auto-aim and spins at 0.5 rad/s. HP below 250, heat above 350, or no match sends it to `Home` (0.8, 7.8).
7. `SendGoal` calls Nav2 `navigate_to_pose` at 1 Hz. `plugins/action/robot_control.cpp` publishes `/robot_control` with scan, auto-aim permission, search pitch and chassis spin fields.
8. Per the same guide, `bt_comm_adapter.py` merges `/cmd_vel_chassis` and `chassis_spin_vel` into `/cmd_vel_chassis_bt`, which `serial_sender` passes toward the embedded controller. The code of these two programs was not checked.
9. Vision settings are in `rm_vision_bringup/config/node_params.yaml`: camera, `armor_detector`, `armor_tracker` (EKF, frame `gimbal_odom`) and `serial_driver`. The guide says auto-aim goes from vision over serial to the embedded controller.
10. In the backup `robot_cmd.c`, behavior tree flags are valid for 1000 ms. They choose gimbal scan, auto-aim or search. Auto-aim commands are slew-limited, and telemetry returns to the onboard computer at 100 Hz.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry/blob/2ce6e1a9440a63d368cfc5783e9c08e80577317d/README.md) | Central index of the document set: overview, build order, shortest start-up. |
| [`README_BEHAVIOR_TREE_FLOW_EN.md`](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry/blob/2ce6e1a9440a63d368cfc5783e9c08e80577317d/README_BEHAVIOR_TREE_FLOW_EN.md) | English version of the behavior tree guide `README_BEHAVIOR_TREE_FLOW.md`: states, thresholds, goals, nodes. |
| [`README_COMMUNICATION.md`](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry/blob/2ce6e1a9440a63d368cfc5783e9c08e80577317d/README_COMMUNICATION.md) | Serial protocol, `sentry_bridge`, frames and topics. Read before touching the serial link. |
| [`README_COMMANDS.md`](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry/blob/2ce6e1a9440a63d368cfc5783e9c08e80577317d/README_COMMANDS.md) | Commands, environment variables, map handling and staged tests on the real robot. |
| [`rm_decision_ws/rm_behavior_tree/config/`](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry/tree/2ce6e1a9440a63d368cfc5783e9c08e80577317d/rm_decision_ws/rm_behavior_tree/config) | Strategy XML files, including the default `center_attack_simple.xml`, and the Groot project `Project.btproj`. |
| [`rm_decision_ws/rm_behavior_tree/src/rm_behavior_tree.cpp`](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry/blob/2ce6e1a9440a63d368cfc5783e9c08e80577317d/rm_decision_ws/rm_behavior_tree/src/rm_behavior_tree.cpp) | Behavior tree main program. |
| [`rm_decision_ws/rm_behavior_tree/plugins/`](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry/tree/2ce6e1a9440a63d368cfc5783e9c08e80577317d/rm_decision_ws/rm_behavior_tree/plugins) | Action, condition and decorator nodes, such as `robot_control.cpp` and `is_near_goal.cpp`. |
| [`rm_decision_ws/rm_decision_interfaces/msg/`](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry/tree/2ce6e1a9440a63d368cfc5783e9c08e80577317d/rm_decision_ws/rm_decision_interfaces/msg) | Six message definitions, including `RobotControl`. |
| [`rm_navigation_ws/src/rm_nav_bringup/launch/`](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry/tree/2ce6e1a9440a63d368cfc5783e9c08e80577317d/rm_navigation_ws/src/rm_nav_bringup/launch) | `bringup_real.launch.py` and `bringup_sim.launch.py`, the main navigation entry points. |
| [`rm_navigation_ws/src/rm_nav_bringup/config/`](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry/tree/2ce6e1a9440a63d368cfc5783e9c08e80577317d/rm_navigation_ws/src/rm_nav_bringup/config) | `reality/` and `simulation/` settings for lidar, odometry, segmentation, SLAM and Nav2. |
| [`rm_navigation_ws/src/rm_navigation/`](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry/tree/2ce6e1a9440a63d368cfc5783e9c08e80577317d/rm_navigation_ws/src/rm_navigation) | Nav2 launch files and `fake_vel_transform`, the velocity frame conversion node. |
| [`rm_navigation_ws/src/rm_simulation/pb_rm_simulation/`](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry/tree/2ce6e1a9440a63d368cfc5783e9c08e80577317d/rm_navigation_ws/src/rm_simulation/pb_rm_simulation) | Gazebo worlds for `RMUC` (2024), `RMUL` (2024) and `RMUL2026`, with spawn poses in `rm_simulation.launch.py`. |
| [`rm_vision_ws/src/`](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry/tree/2ce6e1a9440a63d368cfc5783e9c08e80577317d/rm_vision_ws/src) | Hikvision camera driver, armor plate detector and tracker, power rune detector, serial driver and bringup. |
| [`scripts/`](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry/tree/2ce6e1a9440a63d368cfc5783e9c08e80577317d/scripts) | 19 files, including `watch_center_attack_state.py` for behavior tree debugging. |
| [`logo_low_latency_client/client/`](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry/tree/2ce6e1a9440a63d368cfc5783e9c08e80577317d/logo_low_latency_client/client) | Separate Python client that sends RGB-D frames to a navigation server and saves returned trajectories. |
| [`backups/`](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry/tree/2ce6e1a9440a63d368cfc5783e9c08e80577317d/backups) | Dated March 2026 snapshots of navigation settings and firmware files. Use only for history. |

## To run it on your robot

- Lidar pose: set `base_link2livox_frame` in `config/reality/measurement_params_real.yaml` (now xyz 0.0, 0.045, 0.49 m, no rotation). Set the lidar network in `config/reality/MID360_config.json`.
- Map: put matching files in `rm_nav_bringup/map/` and `rm_nav_bringup/PCD/`, then pass `world:=<name>`. The real launch defaults to `world:=328`.
- Goals and limits: edit `Home`, `Center2026`, the 250 HP and 350 heat thresholds and the 0.35 m radius in `center_attack_simple.xml`. Pass the same coordinates to `watch_center_attack_state.py`.
- Robot size and speed: in `nav2_params_real.yaml` check the costmap robot size, then set TEB `max_vel_x` and `max_vel_y` (2.0 m/s), acceleration (4.5 and 4.0 m/s^2), `min_obstacle_dist` (0.25 m) and the `velocity_smoother` limits.
- Velocity axes: `fake_vel_transform.launch.py` sets `swap_nav_xy`, `chassis_x_sign` and `chassis_y_sign`. `bringup_real.launch.py` does not set them, so add them there if your axes differ.
- Serial: `node_params.yaml` sets `device_name` `/dev/ttyACM0`, 115200 baud and `timestamp_offset` 0.006 s. Your embedded controller must implement the protocol in `README_COMMUNICATION.md`.
- Camera: replace `camera_info.yaml` with your calibration, set `exposure_time` (2500) and `gain` (12.0) in `node_params.yaml`, and `gimbal_odom2camera` (0.083, 0.00, 0.1 m) in `launch_params.yaml`.
- Laser scan slice: the -1.0 to 0.1 m height window relative to `livox_frame` is written directly in `bringup_real.launch.py`. Change it with lidar height, along with the sensor height in the segmentation settings.

## Worth reusing

- `pb_rm_simulation`: Gazebo RMUL 2026 world with a headless option. Needs `gazebo_ros`, a robot model and the bundled Livox simulation plugin for lidar data.
- `rm_behavior_tree` with `center_attack_simple.xml`: a small go, hold, retreat strategy. Needs the bundled BehaviorTree.ROS2, Nav2 and `rm_decision_interfaces`.
- `nav2_params_sim.yaml`: commented omnidirectional MPPI and AMCL settings with reasons for changes. Speeds are capped at 0.40 m/s, so retune for a real robot.
- `nav2_params_real.yaml`: TEB settings with a Chinese explanation beside almost every parameter. Needs `teb_local_planner` and the spatio-temporal voxel layer.
- `logo_low_latency_client`: latest-frame-only sender with HTTP or ZMQ transport and latency statistics. Needs ROS RGB-D topics and a compatible server; no server folder is listed.

## Watch out

- Both bringup files default `lio` to `fast_lio`, but the launch conditions test for `fastlio` or `pointlio`. With the default, no lidar odometry starts. Pass `lio:=fastlio`.
- `mode` and `localization` default to empty, so neither localization nor mapping starts unless you pass them. `bringup_real.launch.py` also loads the ICP settings from `config/simulation/icp_registration_sim.yaml`.
- `nav2_params_real.yaml` sets `min_y_velocity_threshold` to 0.1. The simulation file warns that 0.1 cuts off small sideways speeds on an omnidirectional chassis and uses 0.001.
- `rm_behavior_tree.launch.py` defaults to `style:=full` and an end goal of (10.965, -2.807). The behavior tree guide says the start scripts use `center_attack_simple`. Always pass `style` when launching by hand.
- `robot_control.cpp` sends 0.0 for an unset `search_pitch_deg`, while the backup `robot_cmd.c` treats only NaN as unset. If passed through unchanged, the old `stop_gimbal_scan` fallback is never used.
- Power rune detection does nothing useful yet: `ImageCallback` in `rm_rune_detector_node.cpp` calls `DetectRunes` and discards the result. A TODO marks the missing publisher.
- Several Nav2 files disagree: root `my_nav2_params.yaml` (DWB, 0.5 m/s), `nav2_params_real.yaml` (TEB, 2.0 m/s) and backups (MPPI). Check which one your start script loads. Comments in the root file are garbled.
- Full firmware is not in the file list. The index says MIT, but bundled parts carry their own terms: BehaviorTree.ROS2 is Apache 2.0, and the IMU filter and laser scan packages have BSD-style headers.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
