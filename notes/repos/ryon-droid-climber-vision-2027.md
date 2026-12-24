# Climber Vision 2027: infantry auto-aim and power rune code based on sp_vision_25

<!-- source: https://github.com/Ryon-droid/Climber_Vision_2027 -->
<!-- section: vision/auto-aim -->
<!-- about: C++ auto-aim and power rune code for 2027 infantry, sentry and drone, based on Tongji sp_vision_25, with a new outpost EKF, YOLO pose rune model and air-drag trajectory. -->

C++ vision code for the 2027 season, written for small-projectile infantry, with sentry and drone programs too. It is a modified version of Tongji SuperPower's sp_vision_25 and covers auto-aim, power rune and omnidirectional perception. The README does not name the team or state match results.

[Repository](https://github.com/Ryon-droid/Climber_Vision_2027) · C++ · 2027 · license: not stated · last change 2026-11-14

## What you need

- Ubuntu 22.04 or 24.04 (README says both were tested)
- Lenovo Baiying NUC13Plus: i7-13620H, 16 GB RAM, 1 TB storage
- Main camera: HikRobot MV-CA016-10UC
- Sentry perception: several Jierui Weitong USB cameras, 720p at 30 Hz
- RoboMaster Development Board Type C (STM32F407) with built-in BMI088 IMU
- Serial link: MicroUSB virtual port or CH343P USB-TTL module, 115200 or 921600 baud
- OpenVINO (labeled 2026.1), plus Intel GPU drivers for GPU inference
- OpenCV, Eigen3, Ceres, yaml-cpp, fmt, spdlog, glog, gflags, libusb, nlohmann-json
- g++ and CMake

## Build and run

1. Install the apt packages listed in README section 1.2, then install OpenVINO from the link in section 1.3.
2. If OpenVINO reports `no supported devices found`, install the Intel GPU packages in section 1.4, run `sudo usermod -a -G render,video $USER`, and log in again.
3. Allow serial access: `sudo usermod -a -G dialout $USER`.
4. Build: `cmake -B build`, then `make -C build/ -j`nproc``.
5. In the YAML file for your robot in `configs/`, set `camera_name`, `exposure_ms`, `gain`, `com_port` and `baudrate`.
6. Calibrate with `calibrate_camera` and `calibrate_handeye`, then adjust the camera offset with `python3 scripts/adjust_gimbal_offset.py`.
7. Test: `./build/auto_aim_test configs/test_aim.yaml` and `./build/auto_buff_test configs/test_buff.yaml`.
8. Run `./build/infantry_mpc_debug configs/leg_aim.yaml` or `./build/sentry_aim configs/sentry.yaml`. For auto-restart, use `./scripts/auto_start.sh start` after checking its binary path.

## Where things are

| Path | What is there |
|---|---|
| [`src/`](https://github.com/Ryon-droid/Climber_Vision_2027/tree/main/src) | Main programs for infantry, sentry and drone |
| `tasks/auto_aim/` | Auto-aim: YOLO detection, pose solving, tracking, aiming, firing and MPC planning |
| `tasks/auto_buff/` | Power rune: R mark detection, blade recognition, EKF prediction and MPC control |
| `tasks/omniperception/` | Sentry perception in several directions and armor plate selection |
| [`io/`](https://github.com/Ryon-droid/Climber_Vision_2027/tree/main/io) | HikRobot and USB camera drivers, gimbal serial link and Type C board protocol |
| [`configs/`](https://github.com/Ryon-droid/Climber_Vision_2027/tree/main/configs) | YAML settings for each robot |
| [`calibration/`](https://github.com/Ryon-droid/Climber_Vision_2027/tree/main/calibration) | Camera intrinsics, hand-eye calibration and serial delay test |
| [`tools/`](https://github.com/Ryon-droid/Climber_Vision_2027/tree/main/tools) | EKF, math, logging, image tools, trajectory solver and recorder |
| [`test/`](https://github.com/Ryon-droid/Climber_Vision_2027/tree/main/test) | Standalone test programs; the README counts 17 |
| `scripts/auto_start.sh` | Watchdog launcher that restarts the program after a crash |
| `scripts/adjust_gimbal_offset.py` | GUI for camera yaw, pitch, roll and translation offsets |
| `scripts/perception_camera_manager.py` | GUI and command-line tool that ties USB cameras to fixed names by physical port |

## Good to know

- Outpost tracking uses a 3-plate EKF that estimates the height differences between plates. It matches plates to slots with a DFS bipartite search, picks the target plate with 8 rules, and re-anchors quickly to recover.
- The power rune detector is a self-trained YOLO pose model with 8 target-face corner points and 1 R mark point. Large rune tracking keeps 5 blade slots and scores them by gimbal direction.
- The trajectory model uses linear air drag with a coefficient set in YAML. Setting k=0 gives the vacuum solution.
- The README gives no hit rate, frame rate, latency or other measured results.
- `auto_start.sh` defaults to `./build/standard` and `configs/infantry_5.yaml`, but the README's build target table lists `infantry`, not `standard`. Check the path before use.
- The watchdog's default `RUN_TIMEOUT_SEC` is 60, described as a limit on a single run that force-kills a hung program. Check how the script applies it before a match; 0 disables it.
- The OpenVINO link is labeled 2026.1 but points to the 2025 documentation. The Intel GPU package source shown is for Ubuntu 22.04 (jammy), with no separate 24.04 entry.
- For another robot, redo the camera and hand-eye calibration, including `R_gimbal2imubody` and `t_camera2gimbal`. The README warns that the translation result has some error.
- No license is stated. Created and last changed on 2026-11-14; 1 star. The README's file tree lists `patterns/` and `records/`, which are not in the top-level file list. A separate top-level Markdown file, titled in Chinese, is a flowchart of the vision design.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
