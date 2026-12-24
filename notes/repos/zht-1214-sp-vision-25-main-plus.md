# Honglong auto-aim: reworked Tongji sp_vision_25 with TinyMPC planner (season 2027)

<!-- source: https://github.com/ZHT-1214/sp_vision_25-main-plus -->
<!-- section: vision/auto-aim -->
<!-- about: C++ auto-aim from team Honglong, based on Tongji's sp_vision_25, with a TinyMPC gimbal planner, offline replay, calibration tools and a tuning guide. -->

C++ auto-aim by team Honglong (Southwest Petroleum University), built on Tongji SuperPower's 2025 vision code. It covers camera input, armor plate detection, whole-robot tracking, trajectory prediction, gimbal planning and fire commands. It has been tested on a real robot; the authors list open limits.

[Repository](https://github.com/ZHT-1214/sp_vision_25-main-plus) · C++ · Honglong (Southwest Petroleum University) · 2027 · license: MIT · last change 2026-11-16

## What you need

- Ubuntu 22.04 (the environment the original project was verified on)
- CMake and a C++17 compiler
- OpenVINO 2024 (CMake path points to 2024.6.0)
- Industrial camera with MindVision SDK or HikRobot MVS SDK
- OpenCV, Eigen3, yaml-cpp, fmt, spdlog, nlohmann-json
- Ceres Solver (calibration tools)
- TinyMPC (source included in the build)
- Serial or CAN link to an embedded controller that reports gimbal attitude and muzzle speed
- Chessboard with 11 x 8 inner corners for calibration

## Build and run

1. Install the apt packages listed in `readme.md` section 4, then install the camera SDK and OpenVINO separately. If OpenVINO is not in `/opt/intel/openvino_2024.6.0`, change `OpenVINO_DIR` in `CMakeLists.txt`.
2. Build: `cmake -B build`, then ``make -C build/ -j`nproc` ``.
3. In your robot's YAML file in `configs/`, set `camera_name`, `com_port`, `can_interface`, `enemy_color` and the model path.
4. Capture 30 to 40 chessboard images: `./build/capture --config-path=configs/calibration.yaml --output-folder=assets/img_with_q` (`s` saves, `q` quits).
5. Get the intrinsics: `./build/calibrate_camera --config-path=configs/calibration.yaml assets/img_with_q`. Copy the result into the YAML files by hand.
6. Get the camera-to-gimbal transform with `./build/calibrate_handeye` (board fixed, gimbal moving). Check the translation with a ruler, then refine on a recording with `./build/reprojection_calibrator` and copy the result by hand.
7. Replay a recording offline: `./build/auto_aim_mpc_test <base path> --config-path=configs/demo_mpc.yaml --view=0`. It needs an `.avi` and a `.txt` with the same name.
8. Run on the robot: `./build/auto_aim_debug_mpc configs/standard3.yaml`; add `--record=true` to record. Edit the absolute paths in `vision.sh` before using it for autostart.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/ZHT-1214/sp_vision_25-main-plus/blob/main/readme.md) | Main guide: changes, build, calibration, tuning order, parameters, known limits |
| [`readme_changes.md`](https://github.com/ZHT-1214/sp_vision_25-main-plus/blob/main/readme_changes.md) | Second readme; by its name a change log, content not checked |
| [`configs/`](https://github.com/ZHT-1214/sp_vision_25-main-plus/tree/main/configs) | YAML files per robot and test case, including standard3, calibration and demo_mpc |
| [`src/`](https://github.com/ZHT-1214/sp_vision_25-main-plus/tree/main/src) | Program entry points for each robot type and for debugging |
| `tasks/auto_aim/` | Detection, pose solving, tracking, aiming and MPC planning |
| `tasks/auto_buff/` | Power rune functions |
| [`calibration/`](https://github.com/ZHT-1214/sp_vision_25-main-plus/tree/main/calibration) | Camera, hand-eye and reprojection calibration tools |
| [`io/`](https://github.com/ZHT-1214/sp_vision_25-main-plus/tree/main/io) | Interfaces for cameras, gimbal, serial and CAN |
| [`tests/`](https://github.com/ZHT-1214/sp_vision_25-main-plus/tree/main/tests) | Single-module tests and offline replay programs |
| [`tools/`](https://github.com/ZHT-1214/sp_vision_25-main-plus/tree/main/tools) | EKF, trajectory, recording, logging and plotting utilities |
| [`assets/`](https://github.com/ZHT-1214/sp_vision_25-main-plus/tree/main/assets) | Models and demo data |
| [`vision.sh`](https://github.com/ZHT-1214/sp_vision_25-main-plus/blob/main/vision.sh) | Autostart script; contains absolute paths from the authors' computer |

## Good to know

- Claimed hit rates: over 95% within 3 m on still or translating targets; over 70% at 2 m on a target spinning at 0.67 rev/s; over 60% at 2 to 3 m on one spinning at 1 rev/s while translating. The authors expect lower rates in matches.
- Main changes from the base code: Mahalanobis distance gating for plate matching, corrected EKF consistency statistics, IPPE pose candidates chosen by reprojection error, and smooth weights for choosing the target plate.
- At high spin speed the aim point moves from the plate toward the robot's center to limit gimbal swing. Firing also requires the plate to be within an angle limit.
- The planner uses separate second-order models for yaw and pitch, with a 0.01 s step and 100 samples.
- Delay compensation is still empirical (`high_speed_delay_time`, `low_speed_delay_time`). Images are stamped near arrival at the computer, not at exposure.
- The robot's own motion is not fully compensated, so shooting while driving is future work. The planning thread can also reuse an old target when no new vision data arrives.
- Fire checks do not yet fully cover stale targets, solver status or gimbal feedback validity. Start live tests with single shots or a low fire rate.
- For another robot, redo the calibration and use a separate YAML file. Turn off `stationary_target` for matches; it is meant for tuning delay on a target that spins in place.
- MIT license; third-party models, SDKs and libraries keep their own terms. The repository also holds the team's 2026 season version in a separate folder. The serial and CAN protocol is not described in the README.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
