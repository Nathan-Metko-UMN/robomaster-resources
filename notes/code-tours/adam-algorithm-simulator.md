# Code tour: hk_sim: Daedalus closed-loop auto-aim simulator for FYT2024 and sp_vision_25 (2026)

<!-- source: https://github.com/Adam-algorithm/simulator -->
<!-- section: autonomy/simulation -->
<!-- about: ROS 2 simulator that feeds rendered camera images to the FYT2024 or sp_vision_25 auto-aim stack, fires simulated 17 mm projectiles and reports the hit rate. -->

Connects the Daedalus 3D simulator (Rust, Bevy, Avian physics) to two auto-aim stacks over ROS 2 and counts hits. Runs on an Ubuntu 24.04 PC with ROS 2 Jazzy and a Vulkan GPU. The README describes both loops as working; the bundled TJURM stack cannot run because its ONNX models are missing.

[Repository](https://github.com/Adam-algorithm/simulator) · 2026 · license: not stated · commit `fd55446` of 2026-08-06 · [README notes](../repos/adam-algorithm-simulator.md)

## How it runs

1. `scripts/start_sim.sh` starts Daedalus. `bevy_robomaster_simulator/src/main.rs` loads `config.toml`, adds `RoboMasterPlugins` and `ConfigPlugin`, sets gravity (9.81 m/s^2) and physics (120 Hz, 8 substeps), then adds `ROS2Plugin` if built with `ros2`.
2. Each frame `main.rs` runs the sets `Input`, `GameLogic`, `Camera`, `Cleanup` in order. `automatic_target_motion` drives the target robot in `FixedUpdate`. The bodies of these systems are in `src/systems/`, which is not shown.
3. `src/capture.rs` keeps a capture camera aligned with the entity marked `CaptureSource`. `src/capture/driver.rs` copies the rendered image from the GPU into CPU buffers and converts it to RGB.
4. `src/ros2/capture.rs` publishes each frame as `rgb8` (or JPEG) plus `CameraInfo` with zero distortion, in frame `camera_optical_frame`. The README names the topics `/image_raw`, `/camera_info`, `/tf` and `/gimbal_pose`.
5. FYT option, `scripts/start_fyt.sh`: `armor_detector_node.cpp` looks up the camera rotation in `odom`, finds light bars and armor plates, classifies numbers with `lenet.onnx`, solves the pose and publishes `armor_detector/armors`.
6. `armor_solver_node.cpp` tracks the robot with a 10-state EKF (center, speeds, yaw, radius, height offset). A 4 ms timer (250 Hz) calls `Solver::solve` and publishes `GimbalCmd` on `armor_solver/cmd_gimbal`.
7. SuperPower option, `scripts/start_sp_vision.sh`: runs `daedalus_sp_vision` from `integrations/sp_vision_25` with `configs/demo.yaml`. The README lists its chain as YOLO or classic detection, Solver, Tracker, Aimer, Shooter. That source is not shown.
8. Commands from either stack reach Daedalus on `/rm_gimbal/cmd` (the link from the FYT topic is not shown). External auto-aim is off at start (`SubscribeAutoAim` in `main.rs`); `F5` in the simulator window toggles it. The space bar fires by hand.
9. `projectile_launch` (registered in `main.rs`) spawns 17 mm projectiles at 25 m/s. The collision layers in `src/components/physics.rs` let them hit opposing armor plates and the field.
10. Hit counts are kept in `ProjectileStatistics` (`src/statistic.rs`, not shown). The README says the hit rate over the last 100 shots goes out on `/simulator/projectile_stats` and is shown in a separate window.

## Read in this order

| File | What is there |
|---|---|
| [`bevy_robomaster_simulator/config.toml`](https://github.com/Adam-algorithm/simulator/blob/fd55446ccea52532accb66cdde6a149c66d28e26/bevy_robomaster_simulator/config.toml) | Main settings: camera size, vehicle speed, target motion, projectile, physics rate, simulated lidar |
| [`bevy_robomaster_simulator/src/main.rs`](https://github.com/Adam-algorithm/simulator/blob/fd55446ccea52532accb66cdde6a149c66d28e26/bevy_robomaster_simulator/src/main.rs) | Simulator entry point: plugins, resources and the order of all systems |
| [`bevy_robomaster_simulator/src/config.rs`](https://github.com/Adam-algorithm/simulator/blob/fd55446ccea52532accb66cdde6a149c66d28e26/bevy_robomaster_simulator/src/config.rs) | `SimulationConfig` structs, fallback defaults and hot reload of `config.toml` |
| [`bevy_robomaster_simulator/src/ros2/`](https://github.com/Adam-algorithm/simulator/tree/fd55446ccea52532accb66cdde6a149c66d28e26/bevy_robomaster_simulator/src/ros2) | ROS 2 side: `capture.rs` (camera), `livox.rs` (point cloud from depth), `prelude.rs` (axis conversion); topic and plugin files not shown |
| [`bevy_robomaster_simulator/src/capture/`](https://github.com/Adam-algorithm/simulator/tree/fd55446ccea52532accb66cdde6a149c66d28e26/bevy_robomaster_simulator/src/capture) | Offscreen rendering and GPU readback: `driver.rs`, `depth.rs`, `view_copy.rs` |
| [`bevy_robomaster_simulator/src/systems/`](https://github.com/Adam-algorithm/simulator/tree/fd55446ccea52532accb66cdde6a149c66d28e26/bevy_robomaster_simulator/src/systems) | Vehicle, gimbal, shooting, camera and target motion systems (8 files, not shown) |
| [`bevy_robomaster_simulator/src/components/`](https://github.com/Adam-algorithm/simulator/tree/fd55446ccea52532accb66cdde6a149c66d28e26/bevy_robomaster_simulator/src/components) | Marker components for robots and cameras, and the collision layers in `physics.rs` |
| [`bevy_robomaster_simulator/src/robomaster/`](https://github.com/Adam-algorithm/simulator/tree/fd55446ccea52532accb66cdde6a149c66d28e26/bevy_robomaster_simulator/src/robomaster) | Game objects: `armor`, `outpost`, `power_rune`, `tech_core`, `vehicle`, plus robot types in `common.rs` |
| [`bevy_robomaster_simulator/crates/talos-ipc/`](https://github.com/Adam-algorithm/simulator/tree/fd55446ccea52532accb66cdde6a149c66d28e26/bevy_robomaster_simulator/crates/talos-ipc) | Shared-memory image, pose and gimbal command link, stated to be compatible with the C++ `talos-cpp` |
| [`sim_integration_ws/src/daedalus_bridge/`](https://github.com/Adam-algorithm/simulator/tree/fd55446ccea52532accb66cdde6a149c66d28e26/sim_integration_ws/src/daedalus_bridge) | Python ROS 2 package in the workspace; by its name, the link between FYT and Daedalus (not shown) |
| [`scripts/`](https://github.com/Adam-algorithm/simulator/tree/fd55446ccea52532accb66cdde6a149c66d28e26/scripts) | Start, stop and environment scripts: `start_sim.sh`, `start_fyt.sh`, `start_sp_vision.sh`, `stop_autoaim.sh`, `fire_once.sh`, `env_sim.sh` |
| [`integrations/FYT2024_vision/rm_auto_aim/`](https://github.com/Adam-algorithm/simulator/tree/fd55446ccea52532accb66cdde6a149c66d28e26/integrations/FYT2024_vision/rm_auto_aim) | FYT `armor_detector` and `armor_solver` packages |
| [`integrations/FYT2024_vision/rm_bringup/config/node_params/`](https://github.com/Adam-algorithm/simulator/tree/fd55446ccea52532accb66cdde6a149c66d28e26/integrations/FYT2024_vision/rm_bringup/config/node_params) | FYT tuning files for detector, solver, camera, serial port and power rune |
| [`integrations/sp_vision_25/`](https://github.com/Adam-algorithm/simulator/tree/fd55446ccea52532accb66cdde6a149c66d28e26/integrations/sp_vision_25) | SuperPower stack: `tasks/auto_aim`, `configs/`, `io/`, `tools/` |
| [`integrations/FYT2024_vision/rm_rune/`](https://github.com/Adam-algorithm/simulator/tree/fd55446ccea52532accb66cdde6a149c66d28e26/integrations/FYT2024_vision/rm_rune) | FYT power rune detector and solver; `rune: false` in `launch_params.yaml` |
| integrations/TJURM-2024/ and integrations/OpenRM-2024/ | Third stack and its library, kept as source only; models are missing |

## To run it on your robot

- Own auto-aim stack: read `/image_raw`, `/camera_info`, `/tf` and `/gimbal_pose`, and publish to `/rm_gimbal/cmd`. Check the message type and units in `src/ros2/` and `daedalus_bridge`, which are not shown here.
- Camera: set `[capture.color]` (1440 x 1080) and `[camera] fov` (45 degrees) in `config.toml` to match your lens. `compute_camera_intrinsics` in `src/capture.rs` derives fx, fy, cx and cy from image size and vertical field of view.
- Robot motion in `config.toml`: `[vehicle]` has 6 m/s top speed, 12 m/s^2 acceleration, 3 rad/s gimbal speed and 0.785 rad pitch limit. `[mecanum]` has 0.076 m wheel radius, 0.18 m half wheelbase and 0.15 m half track width.
- Projectile: keep `[projectile] speed` (25 m/s) in `config.toml` equal to `solver.bullet_speed` (25.0) in `armor_solver_params.yaml`. If you enable drag, also change `solver.compensator_type`, now `ideal`.
- Target: `[target_motion]` in `config.toml` sets path center, 5 m travel, 0.5 m/s and 1 rad/s. Armor size, number and plate count per robot are constants in `src/robomaster/common.rs`, for example `INFANTRY_THREE_CONFIG`.
- FYT detection: retune `binary_thres` (90), `detect_color` (1), `light.*` and `armor.*` in `armor_detector_params.yaml`. For a real camera also raise `classifier_threshold`: it is 0.0 here, while the code default is 0.7.
- Paths: README commands use `~/Desktop/hk_sim` and `/opt/intel/openvino_2024`; the scripts find the project root themselves. Create the four FYT package links in `sim_integration_ws/src` again on each new computer.
- FYT on a real robot: set `video_play` and `virtual_serial` to false in `launch_params.yaml`, then set `port_name` (`/dev/ttyUART`), `protocol` (`infantry`), the camera file and the `odom2camera` offset (0.10, 0.0, 0.05).

## Worth reusing

- `src/capture/driver.rs`: GPU frame capture for Bevy with RGB and depth channels, pluggable handlers and unit tests. Depends on Bevy's render app.
- `src/ros2/prelude.rs`: `transform()` converts Bevy axes to ROS axes, with the macros `add_tf_frame!` and `pose!`. Needs `bevy` and `r2r`.
- `src/ros2/livox.rs`: builds a Livox-style `PointCloud2` (x, y, z, intensity, tag, line) from a depth image. Needs the capture module and `r2r`.
- `src/config.rs`: TOML settings with reload on save, using `notify`, `serde`, `toml` and `crossbeam_channel`.
- `crates/talos-ipc`: Rust shared-memory link for images, poses and gimbal commands. Its header says it does not depend on Bevy.
- `src/bin/talos_gimbal_mock_server.rs`: plays a video file or stream into the `talos-ipc` link and prints returned gimbal commands. Needs FFmpeg and `clap`.

## Watch out

- Do not run FYT and SuperPower together: both publish `/rm_gimbal/cmd`. Run `scripts/stop_autoaim.sh` before switching.
- `config.toml` is opened by relative path. If it is not found, the simulator only warns and uses other defaults: drag on, 0.017 kg projectile and 0.1 s cooldown, instead of drag off, 0.0032 kg and 0.04 s.
- Results are likely optimistic: no camera noise, lens distortion, serial or CAN delay, mechanical backlash or motor current loop. Drag is also off in the supplied `config.toml`.
- Projectiles pass through robot bodies. `src/components/physics.rs` lets them hit only opposing armor colliders and the environment, so a shot the chassis should block can still count.
- `armor_solver_node.cpp` uses the x noise value in some z and yaw terms of the EKF process noise (`q_z_z`, `q_z_vz`, `q_yaw_vyaw`). Changing `ekf.sigma2_q_x` therefore also changes z and yaw behavior.
- The FYT detector reads `camera_info` once and then unsubscribes. Restart it after changing image size or field of view. `solver.gravity` is 10.0, while the simulator uses 9.81.
- FYT rune parameters have name mismatches: `bullet_speet` is declared but the live update checks `bullet_speed`; `min_lightness` is declared but the update checks `binary_thresh`. Live changes to these two have no effect.
- No license is stated for the whole repository. Most FYT source files shown have an Apache 2.0 header, two with an added MIT notice. Check each bundled project before reusing its code.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
