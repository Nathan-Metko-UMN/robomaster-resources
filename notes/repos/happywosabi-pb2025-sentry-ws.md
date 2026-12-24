# pb2025_sentry_ws: ROS 2 sentry workspace, PolarBear (Shenzhen MSU-BIT University), 2025

<!-- source: https://github.com/happywosabi/pb2025_sentry_ws -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble sentry workspace with PolarBear's 2025 manual: sp_vision_25 auto-aim, Point-LIO and Nav2 navigation, behavior tree decisions, and install scripts. -->

Full software workspace for a RoboMaster 2025 sentry: auto-aim, lidar navigation, behavior tree decisions and the serial link to the STM32. It carries the manual of team PolarBear, Shenzhen MSU-BIT University, but is hosted on a personal account. The manual is v2.0, dated 2026-04-22.

[Repository](https://github.com/happywosabi/pb2025_sentry_ws) · C++ · Polar bear (Shenzhen MSU-BIT University) · 2025 · license: not stated · last change 2026-08-27

## What you need

- Ubuntu 22.04 with ROS 2 Humble
- OpenVINO 2023.3 (inference for sp_vision_25 and the old OpenVINO detector)
- small_gicp (point cloud registration for relocalization)
- BehaviorTree.CPP v4
- Nav2 and Point-LIO
- Ignition Fortress (Gazebo simulation)
- Industrial camera; the ROS driver is hik_camera_ros2_driver (model not stated in the README)
- Lidar with IMU (model not stated in the README)
- STM32 embedded controller on a serial link, via standard_robot_pp_ros2

## Build and run

1. Run `./scripts/install_env.sh`. It installs apt and ROS packages, OpenVINO and small_gicp, then generates `scripts/env.sh`. It can be run again safely.
2. Run `source scripts/env.sh` in every new terminal.
3. Run `./scripts/build_ws.sh` for a Release build with `colcon build --symlink-install`. Extra colcon arguments can follow, e.g. `--packages-select sp_vision_25`.
4. Manual alternative, step 1: `rosdep install -r --from-paths src --ignore-src --rosdistro $ROS_DISTRO -y`
5. Manual alternative, step 2: `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release --parallel-workers 10`, then `source install/setup.bash`
6. Set the navigation parameters in `src/pb2025_sentry_bringup/params/node_params.yaml` and the auto-aim YAML, `sentry.yaml` in the example launch.
7. Start: `ros2 launch pb2025_sentry_bringup bringup.launch.py world:=<YOUR_WORLD_NAME> use_sp_vision:=True sp_vision_config:=sentry.yaml use_rviz:=True params_file:=$(pwd)/src/pb2025_sentry_bringup/params/node_params.yaml`
8. Old vision stack, for comparison only: `ros2 launch pb2025_sentry_bringup bringup.launch.py world:=<YOUR_WORLD_NAME> use_sp_vision:=False detector:=opencv use_rviz:=True`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/happywosabi/pb2025_sentry_ws/blob/main/README.md) | Overview, four-layer architecture, build and launch commands, index of the manual |
| [`docs/`](https://github.com/happywosabi/pb2025_sentry_ws/tree/main/docs) | Chinese manual: architecture, layers, topics, parameters, debugging, installation. Files 09 and 13 cover sp_vision_25 internals and hand-eye calibration |
| Chinese-named .md file in the root | Camera calibration and test guide for sp_vision_25 |
| [`scripts/`](https://github.com/happywosabi/pb2025_sentry_ws/tree/main/scripts) | `install_env.sh` and `build_ws.sh`; the generated `env.sh` also goes here |
| `src/sp_vision_25/` | Current auto-aim: YOLO detection, EKF tracking, trajectory solving, fire decision |
| `src/pb2025_sentry_bringup/` | Integration package with the main launch file for all layers |
| `src/pb2025_sentry_bringup/params/node_params.yaml` | Shared parameter file passed to the main launch |
| [`dependencies.repos`](https://github.com/happywosabi/pb2025_sentry_ws/blob/main/dependencies.repos) | List of the dependency repositories |
| [`sp_vision_25_dependency_check.md`](https://github.com/happywosabi/pb2025_sentry_ws/blob/main/sp_vision_25_dependency_check.md) | By its name, a dependency check for sp_vision_25 (content not reviewed) |
| [`test_sentry_ros2.sh`](https://github.com/happywosabi/pb2025_sentry_ws/blob/main/test_sentry_ros2.sh) | By its name, a ROS 2 test script for the sentry (content not reviewed) |

## Good to know

- sp_vision_25 opens the camera directly. With `use_sp_vision:=True`, `hik_camera_ros2_driver` is not started.
- sp_vision_25 makes the fire decision itself and publishes `/cmd_gimbal` and `/cmd_shoot`. The behavior tree handles only navigation and tactics, ticking at 5 Hz.
- The older `pb2025_rm_vision` (armor_detector, armor_tracker, projectile_motion) is deprecated. It runs only with `use_sp_vision:=False`, for regression comparison.
- Navigation chain: lidar and IMU into Point-LIO, then terrain analysis, costmap and Nav2, which sends `/cmd_vel` over serial. small_gicp does relocalization.
- For another robot, expect to redo camera calibration and hand-eye calibration, supply your own world name, and retune both parameter files. The manual has guides for calibration and tuning.
- The STM32 firmware is not described in the README. Your embedded controller must match the serial protocol used by `standard_robot_pp_ros2`.
- The README gives no measured results: no hit rate, latency, localization error or onboard computer requirements.
- No license is stated for the repository as a whole. Check each package and ask the authors before reusing code.
- The README links the PolarBear team's GitHub organization, SMBU-PolarBear-Robotics-Team. Compare with the team's own repositories before building on this personal copy.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
