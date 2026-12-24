# Code tour: sentry-mid360-navigation: MID360 mapping and low-speed Nav2 navigation for a sentry

<!-- source: https://github.com/ZAHT2/sentry-mid360-navigation -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble workspace for a sentry with a MID360 LiDAR: Point-LIO odometry, small_gicp relocalization, Nav2 planning and a serial bridge to an A-board chassis. -->

ROS 2 Humble workspace for a sentry's onboard computer. It maps with a Livox MID360, localizes against a saved point cloud, plans with Nav2 and sends velocities to an A-board over serial. The README calls the low-speed workflow stable. The A-board firmware is not in the file tree.

[Repository](https://github.com/ZAHT2/sentry-mid360-navigation) · license: not stated · commit `8aa80ad` of 2026-09-07 · [README notes](../repos/zaht2-sentry-mid360-navigation.md)

## How it runs

1. Start: `src/sentry_bringup/launch/map11_navigation.launch.py` publishes three static TFs, includes `rm_navigation_reality_launch.py` (source not shown) and starts `chassis_bridge_node`. `terrain_traversability_node` is optional and off by default.
2. LiDAR input: `src/livox_ros_driver2` is set in `src/pb2025_nav_bringup/config/reality/nav2_params.yaml` to 20 Hz, frame `front_mid360`, `xfer_format: 4`. Point-LIO reads `livox/lidar` and `livox/imu`.
3. Localization: `src/pb2025_nav_bringup/launch/localization_launch.py` starts `pointlio_mapping`, `map_server` and `small_gicp_relocalization_node`. The README says relocalization owns `map -> odom`.
4. Odometry: `navigation_launch.py` starts `loam_interface_node` (inputs `aft_mapped_to_init`, `cloud_registered`) and `sensor_scan_generation_node`. The README says `odom -> base_footprint` comes from LiDAR odometry.
5. Obstacles: `navigation_launch.py` also starts `terrainAnalysis` and `terrainAnalysisExt`. The README says the costmaps use these terrain clouds, while localization uses `/registered_scan`.
6. Planning: the Nav2 servers use `ThetaStarPlanner` from the reality `nav2_params.yaml`. With `use_composition` false, `navigation_launch.py` starts the navigation lifecycle manager after 15 s.
7. Velocity chain in `navigation_launch.py`: `controller_server` -> `cmd_vel_controller` -> `velocity_smoother` -> `cmd_vel_nav2_result` -> `fake_vel_transform_node` -> `cmd_vel`.
8. Output: `src/sentry_hardware/src/chassis_bridge_node.cpp` maps `/cmd_vel` through a 2x2 matrix, fills a `DownlinkFrame` (vx, vy, wz, CRC16) and writes it at 50 Hz by default. After 0.5 s without a command it sends zeros.
9. Feedback: `parseUplink()` in `chassis_bridge_node.cpp` checks the header and CRC16 of each `UplinkFrame`, then `publishOdom()` publishes `/chassis/odom_raw`. This is for monitoring only; the launch file sets `publish_tf` to False.
10. Mapping mode is a separate start: `mid360_mapping.launch.py` in `sentry_bringup` (source not shown). The README chain is MID360 -> Point-LIO -> `sensor_scan_generation` -> `slam_toolbox` -> RViz.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/ZAHT2/sentry-mid360-navigation/blob/8aa80ad27d7a6b911fb5190d08f347b4bd3316e1/README.md) | English and Chinese overview: data chains, fixed TFs, build and launch commands. |
| [`ISSUES.md`](https://github.com/ZAHT2/sentry-mid360-navigation/blob/8aa80ad27d7a6b911fb5190d08f347b4bd3316e1/ISSUES.md) | Known issues list. The mapping and navigation procedures are two more Markdown files in the root folder, with Chinese file names. |
| [`firmware_nav2_cmdvel_patch.md`](https://github.com/ZAHT2/sentry-mid360-navigation/blob/8aa80ad27d7a6b911fb5190d08f347b4bd3316e1/firmware_nav2_cmdvel_patch.md) | Notes on the A-board firmware change that accepts Nav2 velocity commands. |
| [`src/sentry_bringup/launch/map11_navigation.launch.py`](https://github.com/ZAHT2/sentry-mid360-navigation/blob/8aa80ad27d7a6b911fb5190d08f347b4bd3316e1/src/sentry_bringup/launch/map11_navigation.launch.py) | Main navigation entry point: static TFs, navigation stack, chassis bridge and default map paths. |
| [`src/pb2025_nav_bringup/config/reality/nav2_params.yaml`](https://github.com/ZAHT2/sentry-mid360-navigation/blob/8aa80ad27d7a6b911fb5190d08f347b4bd3316e1/src/pb2025_nav_bringup/config/reality/nav2_params.yaml) | Main real-robot parameters for the driver, Point-LIO, terrain analysis, relocalization, `slam_toolbox` and Nav2. |
| [`src/pb2025_nav_bringup/config/reality/mid360_user_config.json`](https://github.com/ZAHT2/sentry-mid360-navigation/blob/8aa80ad27d7a6b911fb5190d08f347b4bd3316e1/src/pb2025_nav_bringup/config/reality/mid360_user_config.json) | LiDAR and host IP addresses and ports. |
| [`src/pb2025_nav_bringup/launch/`](https://github.com/ZAHT2/sentry-mid360-navigation/tree/8aa80ad27d7a6b911fb5190d08f347b4bd3316e1/src/pb2025_nav_bringup/launch) | PolarBear launch files: `bringup_launch.py`, `localization_launch.py`, `navigation_launch.py`, joystick and simulation. |
| [`src/sentry_hardware/`](https://github.com/ZAHT2/sentry-mid360-navigation/tree/8aa80ad27d7a6b911fb5190d08f347b4bd3316e1/src/sentry_hardware) | Serial bridge to the A-board: `chassis_bridge_node.cpp`, `protocol.hpp`, `serial_driver.hpp`. |
| [`src/sentry_bringup/config/`](https://github.com/ZAHT2/sentry-mid360-navigation/tree/8aa80ad27d7a6b911fb5190d08f347b4bd3316e1/src/sentry_bringup/config) | `chassis_bridge_nav.yaml` for the serial bridge, a second MID360 config and Cartographer settings. |
| [`src/small_gicp_relocalization/`](https://github.com/ZAHT2/sentry-mid360-navigation/tree/8aa80ad27d7a6b911fb5190d08f347b4bd3316e1/src/small_gicp_relocalization) | Aligns the live cloud with the saved PCD map. |
| [`src/point_lio/`](https://github.com/ZAHT2/sentry-mid360-navigation/tree/8aa80ad27d7a6b911fb5190d08f347b4bd3316e1/src/point_lio) | LiDAR and IMU odometry. `config/` has presets for MID360, Avia, Horizon, Ouster and Velodyne. |
| [`src/fake_vel_transform/`](https://github.com/ZAHT2/sentry-mid360-navigation/tree/8aa80ad27d7a6b911fb5190d08f347b4bd3316e1/src/fake_vel_transform) | Converts `cmd_vel_nav2_result` to `cmd_vel`; uses the `gimbal_yaw_fake` frame and a `cmd_spin` input. |
| [`src/pb_omni_pid_pursuit_controller/`](https://github.com/ZAHT2/sentry-mid360-navigation/tree/8aa80ad27d7a6b911fb5190d08f347b4bd3316e1/src/pb_omni_pid_pursuit_controller) | Nav2 path-following controller plugin for chassis that can move sideways. |
| [`src/terrain_traversability/`](https://github.com/ZAHT2/sentry-mid360-navigation/tree/8aa80ad27d7a6b911fb5190d08f347b4bd3316e1/src/terrain_traversability) | Optional node that publishes height, slope and traversability maps plus tilt and stuck warnings. |
| [`src/sentry_navigation/`](https://github.com/ZAHT2/sentry-mid360-navigation/tree/8aa80ad27d7a6b911fb5190d08f347b4bd3316e1/src/sentry_navigation) | Separate, simpler setup on stock `nav2_bringup`, with `base_link` and `/scan`. The main launch file does not use it. |
| [`real_maps/`](https://github.com/ZAHT2/sentry-mid360-navigation/tree/8aa80ad27d7a6b911fb5190d08f347b4bd3316e1/real_maps) | Example 2D maps. The README says PCD point clouds are ignored by git. |

## To run it on your robot

- LiDAR pose: `base_footprint -> front_mid360` is hard-coded in `map11_navigation.launch.py` and `docker_nav_chassis_bridge.launch.py` as x=-0.001 m, y=0.17185 m, z=0.200 m, roll=0.7854 rad. Change every copy.
- Gravity: `gravity` and `gravity_init` in the reality `nav2_params.yaml` are [-0.0257, -0.7309, -0.6820] in g (rounded here), which fits the tilted LiDAR mount. Measure new values for another mounting angle.
- Network: `mid360_user_config.json` expects the LiDAR at 192.168.1.104 and the computer at 192.168.1.50. Set both for your unit.
- Serial link: set the `serial_port` launch argument (default `/dev/ttyABoard`). Code default is 115200 baud; check `chassis_bridge_nav.yaml` (not shown) for overrides. Your firmware must match the frames in `protocol.hpp`.
- Chassis axes: set `cmd_vx_from_ros_x`, `cmd_vx_from_ros_y`, `cmd_vy_from_ros_x`, `cmd_vy_from_ros_y` and `cmd_wz_scale` for `chassis_bridge_node` so ROS x, y and yaw match your chassis directions.
- Paths: `WORKSPACE_ROOT` in `map11_navigation.launch.py` is `/home/zaht/sentry_nav_ws`. Edit it, or pass `map` and `prior_pcd_file`. Relocalization `init_pose` is all zeros; check it if the robot does not start at the map origin.
- Speed and size: set `velocity_smoother` limits, the costmap footprint and the controller limits in the reality `nav2_params.yaml`. The costmap and controller sections were cut from the text read for this tour.
- Moving gimbal: `gimbal_yaw`, `gimbal_yaw_fake` and `front_mid360` are all fixed TFs in `map11_navigation.launch.py`. If your LiDAR turns with the gimbal, publish `gimbal_yaw` from the real joint angle and attach `front_mid360` to it.

## Worth reusing

- `src/sentry_hardware`: small `/cmd_vel` to serial bridge with CRC16, a command timeout and an axis matrix. Needs ROS 2, tf2 and firmware that uses the same frames.
- `src/terrain_traversability/src/terrain_traversability_node.cpp`: one-file 2.5D height, slope and traversability map. Needs a cloud in the `odom` frame, 6D odometry and TF.
- `src/pb_omni_pid_pursuit_controller`: Nav2 controller plugin with PID, lookahead, slowdown in curves and a collision check. Depends on Nav2.
- `src/small_gicp_relocalization`: map relocalization node. Needs a prior PCD file, a registered cloud and TF.
- Reality `nav2_params.yaml`: a starting set of MID360 values for Point-LIO, terrain analysis and `slam_toolbox`.

## Watch out

- With `use_composition` false (the default in `map11_navigation.launch.py`), `behavior_server` has no `cmd_vel` remap in `navigation_launch.py`. Recovery moves then skip `fake_vel_transform`. The composed version does have the remap.
- The README says low speed, but `velocity_smoother` in the reality `nav2_params.yaml` allows 2.5 m/s, 3.0 rad/s and 4.5 m/s^2. Lower these before a first test.
- `chassis_bridge_node` opens the serial port once, at start-up. If that fails it logs an error and keeps running, and no retry is visible in this file (`serial_driver` was not shown).
- `parseUplink()` returns at most one frame per 50 Hz timer cycle. If the A-board sends faster than that, old frames can pile up and `/chassis/odom_raw` will lag.
- In `/chassis/odom_raw`, `twist.angular.z` is the last commanded yaw rate, not a measured one.
- `bringup_launch.py` and `localization_launch.py` default to `params/nav2_params.yaml`, but the file tree shows no `params` folder in `pb2025_nav_bringup`. Pass `params_file` if you start them directly; `map11_navigation.launch.py` already does.
- Terrain settings: a comment warns that with `clearDyObs` on (it is on), places a moving object crossed become impassable. Another says not to combine `useSorting` with `considerDrop`.
- No license is stated for the whole repository. Some files shown carry Apache-2.0, BSD or MIT headers; `chassis_bridge_node.cpp` and the Point-LIO files shown carry none. Check each package before reuse. PCD maps are not in git, so record your own.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
