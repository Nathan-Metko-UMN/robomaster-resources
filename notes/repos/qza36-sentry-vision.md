# Sentry_vision: sentry auto-aim and power rune code, COD team (USTL), 2025

<!-- source: https://github.com/qza36/Sentry_vision -->
<!-- section: vision/auto-aim -->
<!-- about: COD's 2025 sentry vision code in ROS 2 Humble C++, based on Central South University's FYT 2024 stack: auto-aim, power rune, camera, serial and auto-start, without navigation. -->

ROS 2 Humble C++ vision packages for a sentry, kept by the COD team at University of Science and Technology Liaoning and based on Central South University's FYT 2024 code. Covers auto-aim, power rune, camera, serial and auto-start. Localization, navigation and decision code is not included.

[Repository](https://github.com/qza36/Sentry_vision) · C++ · COD (University of Science and Technology Liaoning) · 2025 · license: Apache-2.0 · last change 2025-04-20

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- Hikvision (Hikrobot) industrial camera and its driver
- fmt (`libfmt-dev`)
- Sophus and g2o, both built from source, for armor plate yaw optimization
- OpenVINO for power rune detection (README links the 2022.3 docs; GPU dependencies suggested)
- Ceres (`libceres-dev`) for power rune curve fitting
- Navigation only: Livox SDK2, Navigation2, PCL

## Build and run

1. Install the camera driver, fmt, Sophus, g2o, OpenVINO and Ceres. Delete packages for functions you do not need.
2. Install remaining dependencies: `rosdep install --from-paths src --ignore-src -r -y`
3. Choose which functions start in `rm_bringup/config/launch_params.yaml`.
4. Build with limited parallel jobs: `colcon build --symlink-install --parallel-workers 4`
5. Start: `source install/setup.bash`, then `ros2 launch rm_bringup bringup.launch.py`
6. For auto-start, set `NAMESPACE`, `NODE_NAMES` (nodes the watchdog monitors) and `WORKING_DIR` in `rm_upstart/rm_watch_dog.sh`.
7. In `rm_upstart`, register the service: `sudo chmod +x ./register_service.sh`, then `sudo ./register_service.sh`
8. Check it with `systemctl status rm`. Stop with `systemctl stop rm`; remove auto-start with `systemctl disable rm`. Logs are in `screen.output` or `~/fyt2024-log`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/qza36/Sentry_vision/blob/master/README.md) | Package layout, dependencies, build and auto-start steps (Chinese) |
| [`rm_bringup/`](https://github.com/qza36/Sentry_vision/tree/master/rm_bringup) | Launch and parameter files, including `config/launch_params.yaml` |
| [`rm_auto_aim/`](https://github.com/qza36/Sentry_vision/tree/master/rm_auto_aim) | Auto-aim algorithm |
| [`rm_rune/`](https://github.com/qza36/Sentry_vision/tree/master/rm_rune) | Power rune detection and prediction |
| [`rm_hardware_driver/`](https://github.com/qza36/Sentry_vision/tree/master/rm_hardware_driver) | Hardware drivers; README lists camera and serial drivers here |
| [`rm_robot_description/`](https://github.com/qza36/Sentry_vision/tree/master/rm_robot_description) | Robot URDF, which defines the coordinate frames |
| [`rm_interfaces`](https://github.com/qza36/Sentry_vision/blob/master/rm_interfaces) | Custom ROS messages and services; listed without a trailing slash, unlike the folders |
| [`rm_utils/`](https://github.com/qza36/Sentry_vision/tree/master/rm_utils) | PnP solving, trajectory compensation and logging |
| [`rm_upstart/`](https://github.com/qza36/Sentry_vision/tree/master/rm_upstart) | systemd service registration and watchdog script |
| [`calculation_k_r/`](https://github.com/qza36/Sentry_vision/tree/master/calculation_k_r) | Not explained in the README |
| [`.gitmodules`](https://github.com/qza36/Sentry_vision/blob/master/.gitmodules) | Git submodule list; check it before building |

## Good to know

- The README reports two power rune program crashes in matches. It gives no cause or fix.
- The README mentions lidar localization and autonomous navigation, but localization, perception, navigation, decision and the Livox driver are not supplied here. It points to https://github.com/baiyeweiguang/CSU-RM-Sentry for them.
- `rm_interfaces` may be a git submodule, since it is listed without a slash and `.gitmodules` exists. If the folder is empty after cloning, try `git submodule update --init`.
- Two more Chinese Markdown files sit at the top level: a usage guide and a record of FYT's changes to rm_vision. Their contents were not reviewed for this note.
- The README does not say what COD changed from the FYT code. It still carries the FYT title and names FYT Vision Group as maintainer.
- For another robot, expect to review the URDF, launch parameters, camera setup and serial driver. The README does not describe the serial protocol or camera calibration.
- The README gives no onboard computer model, camera model, frame rate, latency or accuracy figures.
- The README credits rm_vision as the base, rmoss_base for the serial driver, TUP (Shenyang Aerospace University) for rune detection, prediction and model training, and Sichuan University for OpenVINO deployment.
- Apache-2.0 license. The repository was created 2025-04-16 and last changed 2025-04-20.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
