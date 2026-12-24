# Origin Vision 2025: ROS 2 auto-aim and power rune code, Origin team (ECUST), season 2025

<!-- source: https://github.com/superg258/origin-vision-2025 -->
<!-- section: vision/auto-aim -->
<!-- about: ROS 2 Humble auto-aim and power rune stack from ECUST's Origin team, based on FYT2024, with Kalman tracking, trajectory and delay compensation, and a systemd watchdog. -->

ROS 2 Humble vision stack by the Origin team of East China University of Science and Technology for RoboMaster 2025. It detects armor plates, tracks and predicts targets, solves aim with trajectory compensation, and handles the power rune. It extends the FYT2024 code. The README does not name a robot type.

[Repository](https://github.com/superg258/origin-vision-2025) · C++ · Origin (East China University of Science and Technology) · 2025 · license: Apache-2.0 · last change 2025-11-26

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- Daheng industrial camera with its SDK and driver (model not stated)
- Auto-aim: fmt, Sophus, G2O, `libeigen3-dev`, `libspdlog-dev`, `libsuitesparse-dev`
- Power rune: OpenVINO and Ceres
- Embedded controller on a serial link (board and protocol not described in the README)
- Optional, for navigation: Livox SDK2, Navigation2, PCL

## Build and run

1. Place the repository in the `src` folder of a ROS 2 workspace and install the Daheng camera SDK.
2. From the workspace root, install missing dependencies: `rosdep install --from-paths src --ignore-src -r -y`
3. Edit `rm_bringup/config/launch_params.yaml`: camera or serial source, auto-aim or rune mode, compensation values and target TF frame.
4. Replace the camera-to-gimbal extrinsics in `rm_robot_description` and `rm_bringup/config/` with your own calibration.
5. Build: `colcon build --symlink-install --parallel-workers 4`, then `source install/setup.bash`
6. Start: `ros2 launch rm_bringup bringup.launch.py`
7. Optional autostart: in `rm_upstart`, run `sudo chmod +x ./register_service.sh`, then `sudo ./register_service.sh`. This creates the systemd service `rm`.
8. Manage the service with `systemctl status rm`, `systemctl stop rm` and `systemctl disable rm`.

## Where things are

| Path | What is there |
|---|---|
| `rm_bringup/config/launch_params.yaml` | Central settings for auto-aim, rune and hardware drivers |
| `rm_auto_aim/armor_detector` | Light-bar filtering, number classifier and PnP pose; replaceable networks are in `model/` |
| `rm_auto_aim/armor_solver` | Kalman tracking, plate association, delay and trajectory compensation, gimbal command output |
| [`rm_rune/`](https://github.com/superg258/origin-vision-2025/tree/main/rm_rune) | Power rune recognition and prediction, with Ceres curve fitting |
| [`rm_hardware_driver/`](https://github.com/superg258/origin-vision-2025/tree/main/rm_hardware_driver) | Industrial camera and serial drivers, including a simulated serial port |
| [`rm_interfaces/`](https://github.com/superg258/origin-vision-2025/tree/main/rm_interfaces) | Custom ROS messages and services |
| [`rm_robot_description/`](https://github.com/superg258/origin-vision-2025/tree/main/rm_robot_description) | Robot URDF and coordinate frames |
| [`rm_utils/`](https://github.com/superg258/origin-vision-2025/tree/main/rm_utils) | Math, logging, video recording and heartbeat tools |
| [`rm_upstart/`](https://github.com/superg258/origin-vision-2025/tree/main/rm_upstart) | systemd registration script and `rm_watch_dog.sh` |
| [`gimbal_process/`](https://github.com/superg258/origin-vision-2025/tree/main/gimbal_process) | Present at top level but not explained in the README |
| [`rm_gimbal_port/`](https://github.com/superg258/origin-vision-2025/tree/main/rm_gimbal_port) | Present at top level but not explained in the README |

## Good to know

- The filter state is position, velocity, yaw rate and spin radius. The README calls it a constant-acceleration model, but the listed state has no acceleration term, so check the code before relying on that name.
- Above the yaw rate set by `max_tracking_v_yaw`, aim moves from individual plates to the center of the spinning target. `side_angle` and `max_match_yaw_diff` control switching between plates.
- Image-to-solver and solver-to-controller delays are set separately with `prediction_delay` and `controller_delay`. Trajectory compensation has a gravity mode and an air-drag mode.
- Tuning advice from the team: set the `sigma2` noise values and delays on a recorded rosbag first, then tune trajectory compensation on the real robot.
- The watchdog restarts all nodes if heartbeats stop for 10 s (default). For another robot, change `NAMESPACE`, `NODE_NAMES` and `WORKING_DIR` in `rm_watch_dog.sh`.
- Localization, perception, navigation, decision and the Livox driver are described as optional modules that are not included in the repository.
- The README gives no accuracy, frame rate, latency or hit-rate results, and does not name the onboard computer or camera model.
- Logs and recordings go to `~/fyt2024-log/` by default, a name kept from FYT2024.
- Licensed under Apache-2.0. The last repository change listed is 2025-11-26.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
