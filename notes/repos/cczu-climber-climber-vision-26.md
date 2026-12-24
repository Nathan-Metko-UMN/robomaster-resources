# Climber_Vision_26: 17 mm auto-aim for infantry, sentry and drone, Climber (CCZU), 2026

<!-- source: https://github.com/CCZU-Climber/Climber_Vision_26 -->
<!-- section: vision/auto-aim -->
<!-- about: C++ auto-aim for 17 mm infantry, sentry and drone from Climber (2026), based on sp_vision_25, with new outpost tracking, a 9-keypoint power rune model and air-drag trajectory. -->

C++ auto-aim code from team Climber (Changzhou University) for 17 mm robots: infantry, sentry and drone. It targets armor plates, the outpost and the power rune, and gives the sentry all-round perception with USB cameras. It is a reworked version of Tongji SuperPower's sp_vision_25.

[Repository](https://github.com/CCZU-Climber/Climber_Vision_26) · C++ · Climber (Changzhou University) · 2026 · license: MIT · last change 2026-07-31 · **[Code tour](../code-tours/cczu-climber-climber-vision-26.md)**

## What you need

- Ubuntu 22.04 or 24.04 LTS (both tested by the team)
- Onboard computer: Lenovo Baiying NUC13Plus, i7-13620H, 16 GB RAM, 1 TB disk
- Main camera: HikRobot MV-CA016-10UC
- Sentry only: several USB perception cameras, 720p at 30 Hz
- RoboMaster Development Board Type C (STM32F407) with its built-in BMI088 IMU
- Serial link: MicroUSB virtual port or CH343P USB-TTL module
- OpenVINO 2026.1 (the README's install link points to the 2025 docs)
- Intel GPU driver packages for GPU inference (the README's repository line is for Ubuntu 22.04, `jammy`)
- Libraries: OpenCV, Eigen3, Ceres, fmt, spdlog, yaml-cpp, glog, gflags, libusb, nlohmann-json

## Build and run

1. Install the apt packages listed in README section 1.2, then install OpenVINO from its Linux archive.
2. If OpenVINO reports `no supported devices found`, add Intel's GPU repository and drivers (README 1.4), run `sudo usermod -a -G render,video $USER`, then log in again. Check with `clinfo -l`.
3. Allow serial access: `sudo usermod -a -G dialout $USER`.
4. Build: `cmake -B build`, then ``make -C build/ -j`nproc` ``.
5. Calibrate with the built programs `calibrate_camera` (lens) and `calibrate_handeye` (camera to gimbal). Fine-tune the camera offset with `python3 scripts/adjust_gimbal_offset.py`.
6. Edit the robot's YAML file in `configs/`: `camera_name`, `exposure_ms`, `gain`, `com_port`, `baudrate` (115200 or 921600), `R_gimbal2imubody`, `t_camera2gimbal`.
7. Test: `./build/auto_aim_test configs/test_aim.yaml` for armor plates, `./build/auto_buff_test configs/test_buff.yaml` for the power rune. Sentry: `./build/sentry_aim configs/sentry.yaml`.
8. For matches, use the watchdog: `./scripts/auto_start.sh start` (also `stop`, `status`, `restart`). First set its binary and config; defaults are `./build/standard` and `configs/infantry_5.yaml`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/CCZU-Climber/Climber_Vision_26/blob/main/README.md) | Setup, build, coordinate frames, scripts and test commands (Chinese) |
| [`configs/`](https://github.com/CCZU-Climber/Climber_Vision_26/tree/main/configs) | YAML settings for each robot type |
| [`src/`](https://github.com/CCZU-Climber/Climber_Vision_26/tree/main/src) | Main programs for infantry, sentry and drone |
| `tasks/auto_aim/` | Armor plate detection, pose solving, tracking, aiming, firing and MPC planning |
| `tasks/auto_buff/` | Power rune detection, blade handling, EKF prediction and MPC control |
| `tasks/omniperception/` | Sentry perception in several directions and armor plate choice |
| [`io/`](https://github.com/CCZU-Climber/Climber_Vision_26/tree/main/io) | Camera drivers, gimbal serial link and Type C board protocol |
| [`calibration/`](https://github.com/CCZU-Climber/Climber_Vision_26/tree/main/calibration) | Camera and hand-eye calibration, serial delay test |
| [`scripts/`](https://github.com/CCZU-Climber/Climber_Vision_26/tree/main/scripts) | Watchdog start script, USB camera manager, camera offset GUI |
| [`tools/`](https://github.com/CCZU-Climber/Climber_Vision_26/tree/main/tools) | EKF, math, logging, trajectory solver and recorder |
| [`test/`](https://github.com/CCZU-Climber/Climber_Vision_26/tree/main/test) | 17 standalone test programs, according to the README |
| [`assets/`](https://github.com/CCZU-Climber/Climber_Vision_26/tree/main/assets) | Model weights and other resources |

## Good to know

- Outpost tracking uses a rebuilt three-plate EKF that estimates the height differences between plates. It matches detections to plate slots by graph search, picks the plate to shoot with 8 rules, and re-anchors quickly after losing track.
- The power rune detector is a YOLO pose model with 9 keypoints: 8 target-face corners and 1 on the R mark. For the large rune, 5 blade slots are tracked and the target is chosen by scoring against gimbal direction.
- Trajectory calculation includes linear air drag. The drag coefficient is set in YAML; a value of 0 gives the drag-free solution.
- Training code for the rune model is in a separate repository, https://github.com/Misaka21/ultralytics-climber, with five lightweight backbone configurations.
- The README gives no measured results: no frame rate, latency, detection accuracy or hit rate.
- The watchdog kills the program after 60 s per run by default (`RUN_TIMEOUT_SEC`). Raise it or set it to 0 before a match, or test that the restart is acceptable.
- The README is not fully consistent: the watchdog starts `./build/standard`, but the listed infantry program is `infantry` (check `CMakeLists.txt`). It also lists `patterns/` (R mark templates) and `records/`, which are not in the repository's top level.
- For another robot, redo the camera and hand-eye calibration and set the serial port. The embedded controller must use the same serial protocol; the README does not describe it, so read `io/`.
- MIT license: reuse and changes are allowed if the copyright and license notice are kept. The README credits sp_vision_25 as its code base, so check that project's license too.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
