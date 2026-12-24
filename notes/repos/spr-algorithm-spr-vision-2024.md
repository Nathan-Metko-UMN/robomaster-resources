# SPR-Vision: ROS 2 auto-aim and power rune code, SPR (CUP Beijing), 2025

<!-- source: https://github.com/SPR-Algorithm/SPR-Vision-2024 -->
<!-- section: vision/auto-aim -->
<!-- about: Archived ROS 2 Humble auto-aim and power rune code from SPR (2025), lightly adapted from Central South University's 2024 release, with a detailed setup guide. -->

Vision code from team SPR, China University of Petroleum (Beijing), for its robots' auto-aim and power rune shooting. It is Central South University's 2024 release, itself built on rm_vision, with little beyond local adaptation. The repository is archived.

[Repository](https://github.com/SPR-Algorithm/SPR-Vision-2024) · C · SPR (China University of Petroleum, Beijing) · 2025 · license: Apache-2.0 · last change 2025-07-17

## What you need

- Ubuntu 22.04 LTS
- ROS 2 Humble desktop, plus image-transport-plugins, asio-cmake-module, foxglove-bridge and serial-driver packages
- MindVision USB camera and its driver
- CH341 USB serial link to the embedded controller; gcc-12 may be needed to build the driver
- OpenVINO, a version from 2022 to 2024, installed through APT (power rune detection)
- fmt 10.2.1 and spdlog 1.14, built with -fPIC
- g2o 20230806_git, built with -fPIC; Sophus 1.22.10 as its dependency
- Ceres Solver 2.0.0 (README says possibly 2.2.0)
- For navigation only: Livox lidar with Livox SDK2, Navigation2, PCL

## Build and run

1. Install Ubuntu 22.04, ROS 2 Humble and the listed `ros-humble-*` packages. Keep the workspace path free of Chinese characters.
2. Run the dependency script. The README calls it `install_from_zips.sh`, but the top level has `install_and_configure.sh`. If it fails, follow the README's manual library steps.
3. Run `sudo apt remove brltty`, then build the CH341 driver. If `insmod` reports an unknown symbol, run `sudo modprobe usbserial`. Check with `lsmod | grep ch34`.
4. Copy `camera.rules` and `serial.rules` to `/etc/udev/rules.d/`, reboot, then install OpenVINO through APT.
5. From the folder above `src`: `rosdepc update`, `rosdepc install --from-paths src --ignore-src -r -y`, `colcon build --symlink-install --parallel-workers 4`. Run `source install/setup.bash` in each new terminal.
6. Run `ros2 run mindvision_camera mindvision_camera_node` and calibrate with `camera_calibration`, using your board's size. Then run `ros2 run armor_detector armor_detector_node` and adjust focus and aperture.
7. Set the camera intrinsics and the camera-to-gimbal xyz offset for your robot, and choose the modules to start in `rm_bringup/config/launch_params.yaml`.
8. Run `ros2 launch rm_bringup bringup.launch_mvtest.py` (original project: `bringup.launch.py`). For autostart, edit `rm_watch_dog.sh` in `rm_upstart`, then run `sudo ./register_service.sh`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SPR-Algorithm/SPR-Vision-2024/blob/main/README.md) | SPR's setup guide and error notes, then the original project's guide with package list and changelog |
| [`install_and_configure.sh`](https://github.com/SPR-Algorithm/SPR-Vision-2024/blob/main/install_and_configure.sh) | Setup script, by its name; probably the one-step installer the README describes |
| [`Main_ws/`](https://github.com/SPR-Algorithm/SPR-Vision-2024/tree/main/Main_ws) | By its name, the main ROS 2 workspace; contents were not listed |
| [`Utils/`](https://github.com/SPR-Algorithm/SPR-Vision-2024/tree/main/Utils) | Contents were not listed |
| [`docs/`](https://github.com/SPR-Algorithm/SPR-Vision-2024/tree/main/docs) | Documentation folder; contents were not listed |
| [`LICENSE`](https://github.com/SPR-Algorithm/SPR-Vision-2024/blob/main/LICENSE) | Apache-2.0 license text |

## Good to know

- Packages named in the README: `rm_auto_aim`, `rm_rune`, `rm_hardware_driver`, `rm_robot_description`, `rm_bringup`, `rm_utils` and `rm_upstart`. Their exact paths in this repository were not checked.
- The original guide says localization, perception, navigation, decision and the Livox driver are not included; they are in `baiyeweiguang/CSU-RM-Sentry`. Check `Main_ws/` before counting on sentry navigation here.
- Serial packets are 16 bytes (the README says 16-bit), header 0xFF, tail 0xFE. To the controller: fire 1 byte, then yaw, pitch and distance at 4 bytes each, 1 spare byte.
- Packets from the controller: header, color 1 byte, padding 2 bytes, pitch 4 bytes, yaw 4 bytes, tail 0xFE, then 3 unused bytes. Your embedded code must match both layouts.
- Aiming uses an extended Kalman filter with Jacobians from Ceres automatic differentiation; a particle filter is also available. g2o refines armor plate yaw.
- The aiming solution runs on a fixed-rate timer. A mutex fixes an earlier power rune crash caused by creating OpenVINO inference requests during inference.
- If `libg2o_core.so` is not found, confirm g2o was built with -fPIC, add `/usr/local/lib` to `/etc/ld.so.conf` and run `sudo ldconfig`. If a build freezes the PC, lower the `make -j` number.
- The README gives no accuracy, frame rate or hit rate figures and does not name the onboard computer used.
- Apache-2.0 license. The repository name says 2024, but the README describes the 2025 season project. Last change was 2025-07-17.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
