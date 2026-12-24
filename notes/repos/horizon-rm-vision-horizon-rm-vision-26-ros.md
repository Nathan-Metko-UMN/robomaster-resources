# Horizon_Rm_Vision_26_ROS: ROS 2 auto-aim and power rune stack, team Horizon, season 2026

<!-- source: https://github.com/Horizon-Rm-Vision/Horizon_Rm_Vision_26_ROS -->
<!-- section: vision/auto-aim -->
<!-- about: Team Horizon's 2026 ROS 2 Humble vision stack for auto-aim and the power rune, adapted from Central South University's FYT_Vision_2024, without the navigation code. -->

ROS 2 Humble vision stack for RoboMaster robots: auto-aim, power rune detection and prediction, camera and serial drivers, and autostart. Team Horizon adapted it from Central South University's FYT_Vision_2024. Sentry localization, navigation and decision code is not included.

[Repository](https://github.com/Horizon-Rm-Vision/Horizon_Rm_Vision_26_ROS) · C · Horizon (North China University of Science and Technology) · 2026 · license: Apache-2.0 · last change 2026-01-17

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- Daheng camera driver
- Auto-aim: `libfmt-dev`, Sophus and G2O, the last two built from source
- Power rune: OpenVINO (README links the 2022.3 install guide; GPU dependencies advised) and Ceres (`libceres-dev`)
- Navigation only: Livox SDK2, Navigation2, PCL

## Build and run

1. Install ROS 2 Humble and the Daheng camera driver on Ubuntu 22.04. Delete packages you do not need.
2. For auto-aim, run `sudo apt install libfmt-dev` and install the G2O apt packages listed in the README. Then build Sophus first and G2O second from source, each with cmake, `make -j` and `sudo make install`.
3. For the power rune, install OpenVINO from its official guide and run `sudo apt install libceres-dev`.
4. Install remaining dependencies: `rosdep install --from-paths src --ignore-src -r -y`
5. Choose which functions start by editing `rm_bringup/config/launch_params.yaml`.
6. Build with limited parallelism: `colcon build --symlink-install --parallel-workers 4`
7. Start: `source install/setup.bash`, then `ros2 launch rm_bringup bringup.launch.py`
8. Autostart: in `rm_upstart`, set `NAMESPACE`, `NODE_NAMES` and `WORKING_DIR` in `rm_watch_dog.sh`, make `register_service.sh` executable and run it with sudo. Check with `systemctl status rm`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Horizon-Rm-Vision/Horizon_Rm_Vision_26_ROS/blob/main/README.md) | Chinese setup guide, package tree and change log |
| [`src/`](https://github.com/Horizon-Rm-Vision/Horizon_Rm_Vision_26_ROS/tree/main/src) | All source; the package names below come from the README tree, and their exact paths were not checked |
| `rm_bringup` | Launch and parameter files, including `config/launch_params.yaml` |
| `rm_auto_aim` | Auto-aim algorithms |
| `rm_rune` | Power rune detection and prediction |
| `rm_hardware_driver` | Camera driver and serial driver; the Livox lidar driver is listed but not included |
| `rm_robot_description` | Robot URDF, which defines the coordinate frames |
| `rm_interfaces` | Custom ROS messages and services |
| `rm_utils` | PnP solving, trajectory compensation and the fmt-based logger |
| `rm_upstart` | systemd autostart and watchdog scripts |

## Good to know

- Livox driver, localization, perception, navigation and decision packages are not in this repository. The README points to https://github.com/baiyeweiguang/CSU-RM-Sentry for them.
- The serial protocol was changed to Horizon's own format, including coordinate signs and the fire command. Another team must match it in its embedded controller or rewrite the serial driver. The README does not document the format.
- G2O refines armor plate yaw. OpenVINO detects the power rune and Ceres fits its motion curve. The extended Kalman filter gets its Jacobians automatically, and a particle filter is available as an alternative.
- Horizon's log lists added support for more cameras, arm64 support (extended to the power rune in M4), and a fix for stutter caused by periodic serial dropouts. The README does not list the supported camera models.
- For another robot, expect to review the URDF frames, camera intrinsics and parameters, launch settings and serial protocol. The README gives no calibration or tuning procedure.
- The README gives no accuracy, frame rate, latency or hit rate, and names no onboard computer.
- Logs and recorded video go to `~/fyt2024-log/` by default. Logging uses a custom fmt-based library, not the ROS 2 logger.
- The README warns that its dependency list may be incomplete. The Sophus dependency was changed from the template to the non-template version, so an existing Sophus install may not match.
- Apache-2.0 license. The README still names FYT Vision Group as maintainer. The repository was created 2026-01-11 and last changed 2026-01-17, so later season work may be missing.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
