# ITL_Vision: shared ROS2 auto-aim framework for all robot types, team ITL, season 2026

<!-- source: https://github.com/qwq9966qwq/ITL_Auto_aim_2026 -->
<!-- section: vision/auto-aim -->
<!-- about: ROS2 Humble auto-aim framework in C++ from team ITL (2026) for armor plates, power rune and dart guide light, based on Tongji SuperPower's 2025 code. -->

C++ vision framework from team ITL that aims at armor plates, the power rune and the base guide light (for darts). It has configs for infantry, hero, sentry, dart and drone. Modules build on the 2025 open-source auto-aim of Tongji University's SuperPower team. Deployment nodes are listed only for infantry, hero and sentry.

[Repository](https://github.com/qwq9966qwq/ITL_Auto_aim_2026) · C++ · ITL (Civil Aviation University of China) · 2026 · license: not stated · last change 2026-12-23

## What you need

- ROS2 Humble
- OpenVINO 2024.06 for model inference
- Hikvision camera with the MVS SDK
- MindVision camera with linux_sdk
- OpenCV, Eigen3, fmt, yaml-cpp
- libserial and libusb-1.0
- Embedded controller on a USB serial port, mapped to `/dev/gimbal`
- DM_IMU (a driver wrapper is included)
- PlotJuggler for debug curves

## Build and run

1. Install the listed dependencies. The README lists both camera SDKs (MVS and linux_sdk), does not say either is optional, and gives no install commands.
2. Build: `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=release`
3. Load the environment: `source install/setup.bash`
4. Pick the YAML file for your robot in `src/config/`, for example `standard3.yaml` or `hero.yaml`. `config.yaml` is the general file for testing.
5. Fix the serial port name: in `scripts/`, run `sudo chmod +x setup_gimbal_udev.sh`, then `sudo bash ./setup_gimbal_udev.sh`. It maps the embedded controller to `/dev/gimbal` by its USB vendor ID.
6. Start a node: `ros2 run [package] [node]`. The README does not give the actual package and node names.
7. To debug, run a node from `src/test_node/`, add the topic data you want to publish, then plot it with `ros2 run plotjuggler plotjuggler`.
8. For start at boot, set `WORKSPACE_DIR` in the shell script and `ExecStart` in the service file, both in `scripts/`, then follow the autostart text file there (Chinese file name).

## Where things are

| Path | What is there |
|---|---|
| `src/node/` | Deployment nodes for real robots: `sentry.hpp`, `standard3.hpp` (infantry), `hero.hpp` |
| `src/test_node/` | Debug nodes: classic aimer, classic vision, YOLO vision, image capture, video, dart guide light |
| `src/config/` | YAML files for infantry 3 and 4, hero, sentry, dart, drone, plus a general test config |
| `src/core/auto_aim/` | Armor plate auto-aim: detection, solver, tracker, EKF whole-robot state estimator, planner, aimer, fire decision |
| `src/core/auto_buff/` | Power rune aiming: detector, solver, EKF target state, aimer |
| `src/core/auto_base/` | Base guide light detection for darts: detector, tracker, EKF state, pixel-offset aimer |
| `src/io/device/` | Wrappers for cameras, gimbal, IMU, and the dart and sentry embedded controllers (sentry includes navigation data) |
| `src/io/serial/` | Serial communication package |
| `src/model/` | Weights: `yolov5.xml`, `yolo11.xml`, `yolo11_buff_int8.xml`, `Katrin.xml`, `tiny_resnet.onnx` |
| `src/Messages/msg/` | Custom ROS2 message definitions |
| `src/utils/` | Shared utility package |
| [`scripts/`](https://github.com/qwq9966qwq/ITL_Auto_aim_2026/tree/main/scripts) | udev rule, serial mapping script, systemd service, start script and two Chinese text guides |

## Good to know

- Design: each algorithm and driver is a standalone C++ module, and ROS2 nodes combine them into a pipeline. This also gives access to ROS2 debugging tools.
- `yolov5.xml` is the main armor plate model. The YOLOv11 armor model does not include the hero class.
- `Katrin.xml` detects the base guide light, `yolo11_buff_int8.xml` the power rune, and `tiny_resnet.onnx` is the classic number classifier.
- The fixed `/dev/gimbal` name solves a match problem: when the embedded controller resets, its serial port number changes and communication drops. With the fixed name, code can simply reconnect.
- The `cboard` wrapper (C board) is marked as abandoned, and the light bar endpoint module `pointer` is marked as rarely used.
- Dart and drone have config files, but the README lists no deployment node for them. The dart guide light has a test node, `base_hit_node.hpp`.
- The README does not cover the serial protocol, camera calibration, parameter tuning, camera models or the onboard computer. Expect to read the code to connect your own gimbal.
- No measured results are given: no frame rate, latency or hit rate.
- No license is stated. The repository was created and last changed on 2026-12-23.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
