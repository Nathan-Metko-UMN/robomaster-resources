# QD_Vision2026: Qidian team ROS 2 auto-aim stack, 2026 season

<!-- source: https://github.com/QYG-Vision/QYG_QDVision2026 -->
<!-- section: vision/auto-aim -->
<!-- about: Qidian team's 2026 ROS 2 Humble auto-aim stack based on FYT2024_vision, with Hikrobot camera and serial drivers, a new-outpost EKF, bag recording, and Docker images for x86 and ARM64. -->

ROS 2 Humble vision code for RoboMaster auto-aim by the Qidian team, built on Central South University's FYT2024_vision. It covers camera and serial drivers, armor plate tracking, trajectory compensation, recording and autostart. Power rune aiming is still on the to-do list. The README names no specific robot type.

[Repository](https://github.com/QYG-Vision/QYG_QDVision2026) · C++ · 2026 · license: Apache-2.0 · last change 2026-12-22

## What you need

- Ubuntu 22.04 and ROS 2 Humble for a local install
- Hikrobot USB camera (udev rule uses vendor ID 2bdf)
- USB serial link to the embedded controller (ttyUSB or ttyACM, linked as rm_usb0)
- OpenVINO (README links the 2022.3 install guide); GPU dependencies recommended
- libfmt-dev and libceres-dev
- ros-humble-asio-cmake-module, which rosdep does not install
- Docker images: slirute/qidian:latest (x86) or slirute/qidian:arm64v8 (ARM64)
- Pixi, as an alternative to Docker or a manual install

## Build and run

1. Add the camera and serial udev rules from the README, then run `sudo udevadm control --reload-rules` and `sudo udevadm trigger -v --action=add`.
2. Docker: pull `slirute/qidian:latest` or `slirute/qidian:arm64v8`, leave exactly one `command` active in `docker-compose.yaml`, then run `docker compose up -d`.
3. Enter the container with `docker exec -it rv_devel_ bash`, then `cd /ros_ws`.
4. Without Docker: run `pixi install` and `pixi shell`, or install the apt packages and OpenVINO, then `rosdep install --from-paths src --ignore-src -r -y`.
5. Choose which functions start in `src/rm_bringup/config/launch_params.yaml`.
6. Build with `colcon build --symlink-install --parallel-workers 4`, or `pixi run build` under Pixi. Suggested workers: 2 for 8 GB RAM, 4 for 16 GB, no limit for 32 GB.
7. Start with `source install/setup.bash`, then `ros2 launch rm_bringup bringup_SingleProcess.launch.py`.
8. Autostart: in Docker, activate the `rm_watch_dog.sh` command in `docker-compose.yaml`. Locally, set `NAMESPACE`, `NODE_NAMES` and `WORKING_DIR` in that script, then run `sudo ./register_service.sh` in `rm_upstart`.

## Where things are

| Path | What is there |
|---|---|
| [`SERIAL_PROTOCOL.md`](https://github.com/QYG-Vision/QYG_QDVision2026/blob/main/SERIAL_PROTOCOL.md) | By its name, the serial protocol; read it before connecting your own embedded controller |
| `src/rm_bringup/config/launch_params.yaml` | Selects which functions are launched |
| `src/rm_bringup` | Launch and parameter files |
| `src/rm_auto_aim` | Auto-aim algorithms |
| `src/rm_hardware_driver` | Hikrobot camera driver (hik-camera) and serial driver (rm_serial_driver) |
| `src/rm_robot_description` | Robot URDF files that define the coordinate frames |
| `src/rm_utils` | Math tools (PnP solving, trajectory compensation) and logging library |
| `src/rm_interfaces` | Custom ROS messages and services |
| `src/rm_rune` | Power rune package; power rune auto-aim is still listed as future work |
| `src/rm_upstart` | Watchdog and systemd autostart scripts |
| `src/rm_auto_replay` | Automatic playback of recorded bags |
| [`Dockerfile`](https://github.com/QYG-Vision/QYG_QDVision2026/blob/main/Dockerfile) | Reference for any dependency missing from a local install |

## Good to know

- Changes listed since the FYT 2024 base: ternary-search yaw solving (from Shanghai Jiao Tong University), bag recording, dual-head support, a translation motion model, and a Tongji-style EKF adapted to the new outpost.
- Known bug: with the translation model, hitting one armor plate makes the aim switch to another, because the plate's light goes out when hit.
- Known bug: Mahalanobis distance matching has no acceptance threshold, so the tracker always takes the closest match.
- Known bug: matching fails when an armor plate rotates at the edge. The planned fix is to reset the filter when an NIS check detects divergence.
- Not yet tested: the effect on auto-aim of slopes, chassis roll or a crooked barrel, and RK4 trajectory solving.
- Planned, not done: power rune auto-aim, Tongji's MPC trajectory planning, operator target priority, a web debugging page, and removing ROS from the core.
- For another robot, expect to check the URDF frames, launch parameters and serial protocol. The README has no camera calibration or tuning guide.
- The README gives no measured results such as hit rate, latency or frame rate, and does not name the camera model or onboard computer.
- The README states Apache License 2.0, but the file list shows no top-level LICENSE file and GitHub reports no license. The neural network model is credited to Shenzhen University's RobotDetectionModel.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
