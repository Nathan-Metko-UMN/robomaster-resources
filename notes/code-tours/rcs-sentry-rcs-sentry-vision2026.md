# Code tour: RCS 2026 sentry: Nav2 navigation, auto-aim and behavior tree (Xiamen University)

<!-- source: https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026 -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble sentry code from RCS (Xiamen University), 2026: YOLO auto-aim, PB2025/Nav2 navigation, scripted missions and a behavior tree with a simulator. -->

ROS 2 Humble workspace for the sentry's onboard computer: YOLO armor detection, auto-aim, Nav2 navigation and a behavior tree, linked by serial to the embedded controller. It has match, scripted-test and simulation launches. Goal coordinates are placeholders, and rule actions still need embedded control work.

[Repository](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026) · RCS (Xiamen University) · 2026 · license: not stated · commit `c430b3d` of 2026-06-29 · [README notes](../repos/rcs-sentry-rcs-sentry-vision2026.md)

## How it runs

1. Start: `src/rm_bringup/launch/sentry_bringup.launch.py` starts the whole robot by flags. `rm_hw_bridge` opens `/dev/rm_serial` at 460800 baud. With serial on, camera and vision start 2 s later. Decision, command mux and goal executor are off by default.
2. Camera and detection: `rm_hik_driver` supplies images. `src/rm_vision/src/vision_detector_node.cpp` reads `/camera/image_raw`, keeps only the newest frame, runs YOLO on the CPU in its own thread, filters by color and publishes `/detector/armors`.
3. Auto-aim: `src/rm_autoaim/src/autoaim_node.cpp` aligns IMU data to the image time, solves PnP, tracks with `CsuArmorTracker`, adds `ManualCompensator` offsets, and `Aimer` decides angles and fire. In the match setup the output is `/autoaim/gimbal_cmd_raw`.
4. Navigation: `src/rm_bringup/launch/sentry_pb2025_takeover.launch.py` starts the PB2025 chain (configured for a Livox MID-360 and Point-LIO) and the Nav2 servers. The velocity result ends up on `/cmd_vel`.
5. Speed safety (optional): `src/rm_bringup/src/second_lidar_safety_limiter_node.cpp` scales or stops `/cmd_vel` using `/second_lidar_obstacle_cloud` and publishes `/cmd_vel_safe`.
6. Chassis output: `pb_cmd_vel_to_nav_cmd.py` in `src/rm_bringup/scripts/` converts the velocity to `/nav_cmd` at 20 Hz. The input times out after 0.25 s, and `force_zero_angular_z` is true by default.
7. Decision: `SentryBtNode` in `src/sentry_bt/main.cpp` ticks the tree at 20 Hz. `TickDecision()` copies referee data into `RobotContext`, runs the tree and publishes `/sentry/intent`. It waits until the first `/gimbal_status` arrives.
8. Scripted alternative: `src/rm_sentry_decision/src/sentry_mission_runner_node.cpp` publishes `/sentry/intent` from the steps in `sentry_mission.yaml`. It moves on when the goal is reached, the duration ends or the step times out.
9. Goals: `src/rm_sentry_decision/src/sentry_goal_executor_node.cpp` looks up `goal_id` in `sentry_goals.yaml` and sends a Nav2 `NavigateToPose` goal. Defaults for arrival are 0.45 m held for 0.30 s, reported on `/sentry/nav_status`.
10. Final command: `src/rm_sentry_decision/src/sentry_command_mux_node.cpp` merges auto-aim and intent into `/gimbal_cmd`. Firing needs an auto-aim request, `fire_policy` of 2 or more, and passing HP, ammo, shooter power and barrel heat checks.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026/blob/c430b3d5d6a912a9e3bfe04ba746805dbef65c87/README.md) | Field guide in Chinese: build, mapping, goal measurement, scripted test, match launch command, systemd autostart |
| [`src/rm_bringup/launch/sentry_bringup.launch.py`](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026/blob/c430b3d5d6a912a9e3bfe04ba746805dbef65c87/src/rm_bringup/launch/sentry_bringup.launch.py) | Whole-robot entry point: every flag, topic name, lidar pose and safety distance |
| [`src/rm_interfaces/msg/`](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026/tree/c430b3d5d6a912a9e3bfe04ba746805dbef65c87/src/rm_interfaces/msg) | 11 message files, including `GimbalCmd`, `GimbalStatus`, `SentryIntent`, `SentryNavStatus`, `AutoaimTargetStatus` |
| [`src/rm_hw_bridge/`](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026/tree/c430b3d5d6a912a9e3bfe04ba746805dbef65c87/src/rm_hw_bridge) | Serial bridge `hw_bridge_node` and its `config/params.yaml` (node source not shown to this tour) |
| [`src/rm_hik_driver/`](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026/tree/c430b3d5d6a912a9e3bfe04ba746805dbef65c87/src/rm_hik_driver) | Hikrobot camera node, exposure settings, calibration file and vendor SDK headers |
| [`src/rm_vision/src/vision_detector_node.cpp`](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026/blob/c430b3d5d6a912a9e3bfe04ba746805dbef65c87/src/rm_vision/src/vision_detector_node.cpp) | Asynchronous YOLO detector node, team color selection and debug image |
| [`src/rm_autoaim/src/autoaim_node.cpp`](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026/blob/c430b3d5d6a912a9e3bfe04ba746805dbef65c87/src/rm_autoaim/src/autoaim_node.cpp) | Auto-aim pipeline node: parameters, IMU interpolation, target selection, command output |
| [`src/rm_autoaim/src/core/`](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026/tree/c430b3d5d6a912a9e3bfe04ba746805dbef65c87/src/rm_autoaim/src/core) | 3 source files; matching headers cover `ArmorPoseEstimator`, `CsuArmorTracker` and `ManualCompensator` |
| [`src/rm_autoaim/config/params.yaml`](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026/blob/c430b3d5d6a912a9e3bfe04ba746805dbef65c87/src/rm_autoaim/config/params.yaml) | Camera matrix, camera-to-gimbal transform, aim offset tables, tracker and fire limits |
| [`src/rm_bringup/launch/sentry_pb2025_takeover.launch.py`](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026/blob/c430b3d5d6a912a9e3bfe04ba746805dbef65c87/src/rm_bringup/launch/sentry_pb2025_takeover.launch.py) | Navigation chain: static transforms, Nav2 servers, second lidar and velocity bridge |
| [`src/rm_bringup/config/pb2025_xmu_nav_params.yaml`](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026/blob/c430b3d5d6a912a9e3bfe04ba746805dbef65c87/src/rm_bringup/config/pb2025_xmu_nav_params.yaml) | Parameters for Point-LIO, terrain analysis, slam_toolbox, planner and velocity smoother |
| [`src/rm_bringup/src/second_lidar_safety_limiter_node.cpp`](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026/blob/c430b3d5d6a912a9e3bfe04ba746805dbef65c87/src/rm_bringup/src/second_lidar_safety_limiter_node.cpp) | Directional speed limiter fed by a second lidar |
| [`src/rm_sentry_decision/`](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026/tree/c430b3d5d6a912a9e3bfe04ba746805dbef65c87/src/rm_sentry_decision) | Goal executor, mission runner and command mux, plus `sentry_goals.yaml` and `sentry_mission.yaml` |
| [`src/sentry_bt/main.cpp`](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026/blob/c430b3d5d6a912a9e3bfe04ba746805dbef65c87/src/sentry_bt/main.cpp) | Behavior tree node: parameters, goal name to ID table, intent and debug output |
| [`src/sentry_bt/`](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026/tree/c430b3d5d6a912a9e3bfe04ba746805dbef65c87/src/sentry_bt) | Tree files in `tree/`, 14 simulation scenarios in `scenarios/`, and launch files for bench and onboard use |
| [`tools/`](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026/tree/c430b3d5d6a912a9e3bfe04ba746805dbef65c87/tools) | Includes `sentry.service` and `start_sentry_watchdog_systemd.sh` for starting at boot |

## To run it on your robot

- Goals: measure every tactical point in the `map` frame and write `x`, `y`, `yaw` into `src/rm_sentry_decision/config/sentry_goals.yaml`. Read the pose with `ros2 run tf2_ros tf2_echo map gimbal_yaw_fake`.
- Paths: map and point cloud defaults point to `/home/rm/Desktop/SENTRY_FULL/maps/`, and `model_path` to `model/yolo11.xml`. Pass `map:=`, `prior_pcd_file:=` and `model_path:=` at launch. Also set `initial_pose_yaw` (default 2.15 rad).
- Serial: set `serial_device` and `baudrate` in `sentry_bringup.launch.py`. Your embedded controller must match the frame format in `src/rm_hw_bridge/include/rm_hw_bridge/` (not shown to this tour).
- Camera: replace `camera_matrix`, `dist_coeffs`, `r_cam_to_gimbal` (row-major) and `t_cam_to_gimbal` (0.1, 0.0, 0.525 m) in `src/rm_autoaim/config/params.yaml`. Exposure (2000 us) and gain (10 dB) are in `src/rm_hik_driver/config/params.yaml`.
- Aim offsets: re-measure `manual_compensator.pitch_lut` and `yaw_lut` (distance in m, offset in rad) in `src/rm_autoaim/config/params.yaml`. Also check `bullet_speed_default` (24.0 m/s), `fire_delay` (0.05 s) and `dynamic_lead_scale` (0.75).
- Lidar: set `lidar_x` to `lidar_yaw` and the `second_lidar_*` poses in `sentry_bringup.launch.py`, the network JSON files in `src/rm_bringup/config/`, and `gravity` and `extrinsic_T` in `pb2025_xmu_nav_params.yaml`.
- Chassis: change `vehicleHeight` (0.55 m) and `max_velocity` (2.5 m/s in x and y) in `pb2025_xmu_nav_params.yaml`, and the `second_lidar_body_box_*` limits (0.42 m each side) in `sentry_bringup.launch.py`.
- Referee rules: check `rfid.*_bits`, HP ratios and `patrol_goals` in `src/sentry_bt/config/sentry_bt_params.yaml`. `sentry_bt.launch.py` also sets the HP ratios and patrol goals. Fallback enemy color is `target_color` in `sentry_bringup.launch.py`.

## Worth reusing

- `second_lidar_safety_limiter_node.cpp`: single-file velocity limiter by direction. Needs only rclcpp, a `Twist` topic and a filtered `PointCloud2` in the robot frame.
- `sentry_goal_executor_node.cpp`: turns a goal ID into a Nav2 goal with its own arrival check and timeout. Needs Nav2, TF, yaml-cpp and `rm_interfaces`.
- `sentry_mission_runner_node.cpp`: YAML step runner for testing goals without the behavior tree. Needs yaml-cpp and `rm_interfaces`.
- `sentry_command_mux_node.cpp`: one place that combines aiming, decision and shooter checks. Needs `rm_interfaces` and referee data in `GimbalStatus`.
- `src/sentry_bt/` with `bench_debug.launch.py`: runs the tree against `sentry_bt_sim` and scenario files, with a live debug view. Needs BehaviorTree.CPP and `rm_interfaces`.
- The one-frame queue and inference thread in `vision_detector_node.cpp`: drops old images to keep delay low. Needs cv_bridge and the OpenVINO-based `YOLODetector`.

## Watch out

- `require_crc_check` is `false` in `src/rm_hw_bridge/config/params.yaml`, so corrupt serial frames are accepted. The file's own comment says it must be `true` before a match.
- README and code disagree: README lists HP resupply ratios 0.35/0.60 and `dead_return_goal=BASE_HOME`; the YAML and `sentry_bt.launch.py` use 0.65/0.98 and `SUPPLY_LEFT`.
- `sentry_bt.launch.py` overrides the YAML: `spin_min_on_ms` is 5000 in the YAML but 0 there, and its `patrol_goals` and `resupply_candidates` arguments are ignored (hard-coded lists). Whether `sentry_bringup.launch.py` uses this file was not visible.
- `GoalIdToProtocol()` in `src/sentry_bt/main.cpp` returns 0 for any unknown name, and goal 0 cancels navigation. `MID_PRESSURE` (ID 11), used in the README example, is not in that table. Mission steps use numeric IDs and are not affected.
- `SafetyOk()` in the command mux checks HP, ammo, power and heat but not the age of `/gimbal_status`, so old data can still allow fire. `fire_hold_sec` also defaults to 0.5 s of continued fire after auto-aim stops requesting it.
- README says remote HP, remote ammo and revive are not guaranteed to work. The embedded controller must convert the command fields to referee messages `0x0301` / `0x0120`, and may not yet act on `spin_mode`.
- `enable_small_gicp` is off by default: a static `map` to `odom` transform is used, so a wrong start pose or drift is not corrected. `enable_second_lidar_safety` is also off; when on, losing its point cloud for 0.5 s stops the chassis.
- No license is stated. `src/small_gicp/` and the Hikrobot SDK headers are third-party code. This tour saw 24 source files, some cut; tree logic, serial protocol, tracker and aimer internals were not visible.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
