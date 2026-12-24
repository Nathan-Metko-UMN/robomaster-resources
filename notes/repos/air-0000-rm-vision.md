# RM-Vision: sp_vision_25 fork with YOLO11-Pose, adaptive EKF and Jetson Orin deployment

<!-- source: https://github.com/Air-0000/rm-vision -->
<!-- section: vision/auto-aim -->
<!-- about: C++17 auto-aim fork of Tongji's sp_vision_25 that adds YOLO11-Pose on TensorRT, a quintic planner, adaptive EKF, RK4 drag ballistics and Jetson Orin scripts. -->

C++17 auto-aim software for infantry, with sentry and drone entry points, built on Tongji University SuperPower's sp_vision_25. It adds a pose network, a new trajectory planner, drag ballistics and Jetson scripts. The README shows no match results for the modified version.

[Repository](https://github.com/Air-0000/rm-vision) · C · license: MIT · last change 2026-12-10

## What you need

- Jetson Orin NX or Nano on the robot; a PC or NUC for development builds
- STM32 C-board that sends IMU quaternion and muzzle speed over USB virtual serial or CAN
- Industrial camera from Hikrobot or MindVision; a V4L2 USB camera is also supported
- TensorRT for YOLO11-Pose inference (FP16 or INT8)
- Linux with apt; OS and JetPack versions are not given in the README
- g++, CMake, OpenCV, fmt, Eigen3, spdlog, yaml-cpp, libusb-1.0, nlohmann-json
- ROS 2 for the sentry program
- Optional: PlotJuggler for live curves; a driver for the DM (Damiao) IMU is included

## Build and run

1. Jetson: `git clone https://github.com/Air-0000/rm-vision.git ~/rm-vision`, then `cd ~/rm-vision`.
2. Jetson: run `./scripts/deploy.sh`. It checks dependencies, builds the TensorRT engine, compiles the code and sets permissions. Read `DEPLOY.md` for wiring, baud rate and troubleshooting.
3. PC or NUC: `sudo apt install -y git g++ cmake libopencv-dev libfmt-dev libeigen3-dev libspdlog-dev libyaml-cpp-dev libusb-1.0-0-dev nlohmann-json3-dev`
4. PC or NUC: `cmake -B build -DUSE_SERIAL=ON -DCMAKE_BUILD_TYPE=Release`, then `cmake --build build -j$(nproc)`.
5. Test without a robot: `./build/explicit_planner_benchmark` for the planner, `./build/auto_aim_test configs/demo.yaml` for offline video detection.
6. Calibrate the camera with `python3 scripts/calib_camera.py` and the camera-to-gimbal transform with `python3 scripts/calib_handeye.py`. Put the camera matrix and distortion values in your YAML file.
7. Have embedded control match the frames and checksums in `docs/serial_protocol.md`.
8. Start on an infantry robot: `./build/standard_jetson configs/jetson_standard.yaml`

## Where things are

| Path | What is there |
|---|---|
| [`DEPLOY.md`](https://github.com/Air-0000/rm-vision/blob/main/DEPLOY.md) | Jetson deployment manual: wiring, baud rate, troubleshooting |
| [`TUNING.md`](https://github.com/Air-0000/rm-vision/blob/main/TUNING.md) | Tuning guide for trajectory, EKF and gimbal overshoot |
| `docs/serial_protocol.md` | Binary serial protocol between the Jetson and the STM32 |
| [`configs/`](https://github.com/Air-0000/rm-vision/tree/main/configs) | YAML files per robot; `jetson_standard.yaml` is the recommended main one for Orin |
| [`src/`](https://github.com/Air-0000/rm-vision/tree/main/src) | Entry points: `main.cpp` (infantry on Jetson), `standard.cpp` (infantry, CAN or serial), `sentry.cpp`, `uav_debug.cpp` |
| `tasks/auto_aim/` | Detection, PnP solver, tracker, adaptive EKF target model, aiming and fire decision |
| `tasks/auto_aim/planner/` | Quintic planner (`explicit_planner.hpp`) and the TinyMPC planner |
| `tools/trajectory.cpp` | Gravity-only and RK4 drag trajectory solvers |
| [`io/`](https://github.com/Air-0000/rm-vision/tree/main/io) | Camera, C-board and IMU drivers; Hikrobot SDK libraries for x86_64 and arm64 |
| [`scripts/`](https://github.com/Air-0000/rm-vision/tree/main/scripts) | Deployment, Jetson setup, engine build, calibration, dataset conversion and `train_pose.py` |
| [`assets/`](https://github.com/Air-0000/rm-vision/tree/main/assets) | Model weights `armor_pose_best.onnx` and `.pt`, plus test material |
| `docs/UPSTREAM_README.md` | Original README of Tongji's sp_vision_25 |

## Good to know

- The match data is Tongji's, from the 2025 national finals with the original code: up to 39.6% hit rate on infantry 3 and 4, and about 8 s to destroy a 300 HP target at 2 m spinning at 7 rad/s. It says nothing about this fork's changes.
- One YOLO11-Pose network outputs box, 9 armor plate classes and 4 corner points. Corners are then refined inside the box, and red or blue is decided from light bar color. Stated inference time on Orin NX is 4 to 6 ms per frame.
- The quintic planner keeps position, angular velocity and angular acceleration continuous when the aim switches plates. It needs no QP solver. Stated benchmark over 0 to 14 rad/s: 0.038 ms average, 0.098 ms P99.
- The EKF checks normalized innovation over 50 frames. Above 40% failures it doubles process noise Q; below 5% it multiplies Q by 0.8. Changes are smoothed with alpha 0.7.
- Targets within 5 m use a gravity-only solution; beyond 5 m the RK4 drag model is used. Pitch is found by bisection to a 1 cm tolerance, stated as under 0.02 ms for a 15 m shot.
- For another robot, redo both camera calibrations, choose or write a YAML file in `configs/`, and match the serial or CAN protocol on your embedded controller.
- The README describes only armor plate auto-aim. It does not mention power rune support or say whether the original's other features still work.
- MIT license: Tongji SuperPower holds the copyright on the original code and the additions are also MIT. Keep the license notice when you reuse it.
- The author's team is not stated. The repository was created in July 2026, last changed in December 2026 and has 2 stars, so expect little outside testing. Compare it with sp_vision_25 before choosing.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
