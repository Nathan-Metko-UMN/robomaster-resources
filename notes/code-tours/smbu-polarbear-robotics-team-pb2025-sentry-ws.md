# Code tour: pb2025_sentry_ws: ROS 2 sentry bringup workspace, PolarBear (Shenzhen MSU-BIT), 2025

<!-- source: https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble workspace that fetches PolarBear's 2025 sentry modules and starts serial, vision, navigation, behavior tree and rosbag recording from one launch file. -->

Top-level ROS 2 Humble workspace for the sentry's onboard computer (Ubuntu 22.04). It holds one bringup package with launch files and parameters. The serial, vision, navigation and behavior tree code is in other repositories, fetched through `dependencies.repos`. Bringup looks complete, but no maps are included.

[Repository](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws) · Polar bear (Shenzhen MSU-BIT University) · 2025 · license: not stated · commit `5faf964` of 2025-11-24 · [README notes](../repos/smbu-polarbear-robotics-team-pb2025-sentry-ws.md)

## How it runs

1. Setup: per `README.md`, install OpenVINO 2023.3, build `small_gicp` from source, run `vcs import --recursive . < dependencies.repos`, `rosdep install`, then `colcon build --symlink-install`, so YAML and launch edits need only a restart.
2. Start: `src/pb2025_sentry_bringup/launch/bringup.launch.py` loads `params/node_params.yaml` for all modules. The `world` argument selects `map/<world>.yaml` and `pcd/<world>.pcd`.
3. Serial: `bringup.launch.py` includes `standard_robot_pp_ros2.launch.py`, set in `node_params.yaml` to `/dev/ttyACM0` at 115200 baud. It is skipped when `use_robot_state_pub:=True`.
4. Vision: `bringup.launch.py` includes `rm_vision_reality_launch.py`. In `node_params.yaml`, the Hik camera feeds `armor_detector_opencv` (default) or `armor_detector_openvino`, then `armor_tracker`.
5. Aiming: in `node_params.yaml`, `projectile_motion` reads `tracker/target`, solves the trajectory with the `gravity` solver, and names `cmd_gimbal` and `cmd_shoot` as its output topics.
6. Localization: `bringup.launch.py` includes `rm_navigation_reality_launch.py`. Per `node_params.yaml`, `point_lio` uses `livox/lidar` and `livox/imu`, `loam_interface` takes its output, and `small_gicp_relocalization` links `map` and `odom`.
7. Mapping: `slam:=True` on `bringup.launch.py` disables small_gicp and sends a static `map` to `odom` transform instead. `README.md` saves the 2D map with `map_saver_cli`.
8. Driving: per `node_params.yaml`, `terrain_analysis` rates ground height as travel cost. `fake_vel_transform` takes `cmd_vel_nav2_result` and `cmd_spin` and outputs `cmd_vel`.
9. Decisions: `bringup.launch.py` includes `pb2025_sentry_behavior_launch.py`. In `node_params.yaml` the behavior server ticks at 5 Hz and the client requests the tree `rmul_2025`.
10. Recording: `bringup.launch.py` starts `rosbag_recorder` idle. Per `README.md`, with `record_rosbag` true it starts at the referee system's 5 s countdown and stops at match settlement.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/blob/5faf964b121642d1c8d22dcabf683a13158c2351/README.md) | Install steps, build, launch commands for each module, rosbag recording and playback. Partly in Chinese. |
| [`dependencies.repos`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/blob/5faf964b121642d1c8d22dcabf683a13158c2351/dependencies.repos) | List of every module repository for `vcs import`. Contents not shown to this tour. |
| [`src/pb2025_sentry_bringup/launch/bringup.launch.py`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/blob/5faf964b121642d1c8d22dcabf683a13158c2351/src/pb2025_sentry_bringup/launch/bringup.launch.py) | Main entry point: all launch arguments, four module includes, optional RViz and the rosbag recorder node. |
| [`src/pb2025_sentry_bringup/params/node_params.yaml`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/blob/5faf964b121642d1c8d22dcabf683a13158c2351/src/pb2025_sentry_bringup/params/node_params.yaml) | Parameters for serial, camera, detectors, tracker, lidar, odometry, terrain, Nav2, behavior tree, joystick and recorder. About 10,900 characters in the middle were not shown. |
| [`src/pb2025_sentry_bringup/params/camera_info.yaml`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/blob/5faf964b121642d1c8d22dcabf683a13158c2351/src/pb2025_sentry_bringup/params/camera_info.yaml) | Calibration for `front_industrial_camera` at 1440 x 1080 with the `plumb_bob` distortion model. |
| [`src/pb2025_sentry_bringup/params/mid360_user_config.json`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/blob/5faf964b121642d1c8d22dcabf683a13158c2351/src/pb2025_sentry_bringup/params/mid360_user_config.json) | Livox MID360 network settings: lidar 192.168.1.119, host 192.168.1.50. |
| [`src/pb2025_sentry_bringup/launch/record_rosbag_launch.py`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/blob/5faf964b121642d1c8d22dcabf683a13158c2351/src/pb2025_sentry_bringup/launch/record_rosbag_launch.py) | Separate manual recorder: five sensor topics, zstd file compression, 15 s per bag file. |
| [`src/pb2025_sentry_bringup/launch/rviz_launch.py`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/blob/5faf964b121642d1c8d22dcabf683a13158c2351/src/pb2025_sentry_bringup/launch/rviz_launch.py) | Starts RViz and shuts down the launch when RViz exits. |
| [`src/pb2025_sentry_bringup/rviz/sentry_default_view.rviz`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/blob/5faf964b121642d1c8d22dcabf683a13158c2351/src/pb2025_sentry_bringup/rviz/sentry_default_view.rviz) | RViz layout that `bringup.launch.py` uses by default. |
| [`src/pb2025_sentry_bringup/map/`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/tree/5faf964b121642d1c8d22dcabf683a13158c2351/src/pb2025_sentry_bringup/map) | Place for 2D map files. Only a `.gitignore` is in the repository. |
| [`src/pb2025_sentry_bringup/pcd/`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/tree/5faf964b121642d1c8d22dcabf683a13158c2351/src/pb2025_sentry_bringup/pcd) | Place for prior point clouds. Only a `.gitignore` is in the repository. |
| [`script/.templates/`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/tree/5faf964b121642d1c8d22dcabf683a13158c2351/script/.templates) | Nine shell script templates named for real and simulated navigation, SLAM and rosbag recording. Hidden folder; contents not shown. |
| [`src/pb2025_sentry_bringup/package.xml`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/blob/5faf964b121642d1c8d22dcabf683a13158c2351/src/pb2025_sentry_bringup/package.xml) | Package manifest. Contents not shown. |

## To run it on your robot

- Serial: set `device_name` (`/dev/ttyACM0`) and `baud_rate` (115200) under `standard_robot_pp_ros2` in `node_params.yaml`. Your embedded controller must speak that package's protocol, which is not in this repository.
- Robot model: pass `robot_name` to `bringup.launch.py` (default `pb2025_sentry_robot`), the xmacro file name. Keep or remap the frames `gimbal_yaw`, `gimbal_pitch`, `chassis`, `base_footprint` and `front_mid360`.
- Camera: replace the calibration in `params/camera_info.yaml`. In `node_params.yaml`, retune `exposure_time` (5000 us), `gain` (12.0 dB) and `acquisition_frame_rate` (165 Hz).
- Lidar network: set your lidar and host IPs in the MID360 JSON that `user_config_path` in `node_params.yaml` points to. That is the copy in `pb2025_nav_bringup`, not the one in this package.
- Lidar mounting: in `node_params.yaml`, change `gravity` and `gravity_init` under `point_lio`. The values [0, 0.531, -0.838] match a lidar tilted about 32 degrees. `extrinsic_T` looks like the lidar-to-IMU offset; change it only for another sensor.
- Aiming: in `node_params.yaml`, measure and set `initial_speed` (21.5, unit not stated, presumably m/s), `offset_time` (0.1), `offset_pitch` and `offset_yaw` under `projectile_motion`.
- Speed limits: in `node_params.yaml`, `velocity_smoother` allows 2.5 in x and y and 3.0 in yaw, with acceleration 4.5, 4.5 and 5.0. Lower them for a slower chassis. Also check `vehicleHeight` (0.5) in `terrain_analysis`.
- Field: map with `slam:=True` and save a cloud with `pcd_save_en` under `point_lio` (off by default). Put `<world>.yaml` in `map/` and `<world>.pcd` in `pcd/`. Set `target_tree` (`rmul_2025`) to a tree for your competition.

## Worth reusing

- `bringup.launch.py` as a pattern for one launch file and one parameter file over several modules. Needs `nav2_common` for `RewrittenYaml`.
- Match-triggered recording: the `rosbag_recorder` node and its parameters. Needs `rosbag2_composable_recorder` and a serial driver that triggers it from referee system data.
- `record_rosbag_launch.py`: short standalone recorder. Needs only `ros2 bag` with zstd support; edit the topic list.
- `point_lio`, `terrain_analysis` and `small_gicp_relocalization` blocks in `node_params.yaml` as starting values for a MID360 sentry. Need the matching packages.
- `CalculateAttackPose` settings: 2.0 m attack radius, 36 sectors, cells above cost 50 treated as obstacles. The code is in `pb2025_sentry_behavior`.

## Watch out

- No algorithms are here. Detector, tracker, navigation and behavior tree bugs must be traced in the repositories listed in `dependencies.repos`.
- The main run command in `README.md` says `world:=<YOUR_PARAMS_FILE>`. `bringup.launch.py` expects a map name there; the parameter file goes in `params_file`. The default `world` is empty, which gives the path `map/.yaml`.
- Editing `params/mid360_user_config.json` here has no effect with the default settings, because `user_config_path` in `node_params.yaml` points to the `pb2025_nav_bringup` copy.
- `record_rosbag` is true by default and the topic list includes raw images. At 1440 x 1080, 8 bit and 165 Hz that is up to about 257 MB/s. Remove the image topics or lower the frame rate if you do not need them.
- Closing RViz emits a `Shutdown` event in `rviz_launch.py`. With `use_rviz:=True` this stops the whole bringup, including serial and navigation.
- `use_robot_state_pub:=True` is meant for bag playback. It turns off the serial driver, so do not set it on the live robot.
- Chinese notes in `terrain_analysis`: `useSorting` lets the robot climb slopes but conflicts with `considerDrop`, so never enable both. With `clearDyObs` on, ground that moving objects crossed can become impassable.
- No license file is in the tree. The three launch files carry Apache 2.0 headers; terms for the parameters and the imported modules must be checked separately.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
