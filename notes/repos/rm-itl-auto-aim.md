# ITL_Vision (RM-ITL): ROS 2 auto-aim, power rune and dart vision framework

<!-- source: https://github.com/RM-ITL/Auto_aim -->
<!-- section: vision/auto-aim -->
<!-- about: ROS 2 Humble and C++ vision framework for armor plate auto-aim, power rune and dart guide-light detection, based on Tongji SuperPower's 2025 code. -->

C++ vision framework from RM-ITL meant to serve all robot types: armor plate auto-aim, power rune aiming, and base guide-light detection for the dart. It builds on the auto-aim code Tongji University's SuperPower team released for 2025. Deployment nodes are listed for infantry, hero and sentry.

[Repository](https://github.com/RM-ITL/Auto_aim) · C++ · license: not stated · last change 2026-12-24

## What you need

- ROS 2 Humble
- OpenVINO 2024.06 for model inference
- Hikrobot camera with the MVS SDK, or MindVision camera with its linux_sdk
- OpenCV and Eigen3
- fmt and yaml-cpp
- libserial and libusb-1.0
- Embedded controller connected by serial port
- DM_IMU (a wrapper for it is in the io layer)
- PlotJuggler for viewing debug curves

## Build and run

1. Install the listed dependencies, including the camera SDK. The README gives no install commands for them.
2. Build: `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=release`
3. Load the environment: `source install/setup.bash`
4. Fix the serial port name. In `scripts`, run `sudo chmod +x setup_gimbal_udev.sh`, then `sudo bash ./setup_gimbal_udev.sh`. The embedded controller then always appears as `/dev/gimbal`.
5. Review the YAML file for your robot in `src/config`, for example `standard3.yaml`, `hero.yaml` or `sentry.yaml`.
6. Start a node: `ros2 run [package] [node]`. The README does not give the actual package and node names.
7. Debug: add the topic data you want to publish to a node in `src/test_node`, run it, then start `ros2 run plotjuggler plotjuggler` and subscribe to the curves.
8. Autostart: set `WORKSPACE_DIR` in `start_node.sh` and `ExecStart` in `auto_aim.service`, then follow the autostart text file in `scripts`.

## Where things are

| Path | What is there |
|---|---|
| `src/core/auto_aim/` | Armor plate auto-aim: detection, solver, tracker, EKF whole-robot state estimator, planner, aimer and fire decision |
| `src/core/auto_buff/` | Power rune: detector, solver, EKF state and aimer |
| `src/core/auto_base/` | Base guide-light detection for the dart: detector, tracker, EKF state, and an aimer that outputs pixel offset |
| `src/io/` | Hardware wrappers: cameras, gimbal, DM_IMU, dart and sentry embedded controllers, serial package |
| `src/config/` | YAML settings for dart, hero, sentry, infantry 3 and 4, and drone, plus a general test file |
| `src/model/` | Weights: `yolov5.xml` (main armor model), `yolo11.xml`, `yolo11_buff_int8.xml`, `Katrin.xml` (guide light), `tiny_resnet.onnx` (digits) |
| `src/node/include/` | Nodes for real robots: `sentry.hpp`, `standard3.hpp`, `hero.hpp` |
| `src/test_node/include/` | Debug nodes: classical vision, YOLO, aimer, image capture, video, and dart guide light |
| `src/Messages/msg/` | Custom ROS 2 message definitions |
| [`scripts/`](https://github.com/RM-ITL/Auto_aim/tree/main/scripts) | udev rule and setup script, systemd service, node start script, and setup guides as text files |

## Good to know

- Algorithms are separate C++ modules, and ROS 2 nodes combine them into pipelines. Test nodes differ from deployment nodes by adding visualization and debug topics.
- The README names `yolov5.xml` as the main armor plate model. The YOLOv11 armor model does not cover the hero.
- The udev setup script reads the embedded controller's USB vendor ID (VID) and maps that device to `/dev/gimbal`. The README does not say which VID or board it expects, so check `99-gimbal.rules` against your own.
- The fixed port name solves a match problem: resetting the embedded controller changed the port number and cut communication. With a fixed name, the code can reconnect without manual work.
- Config files exist for the drone and dart, but the README's file tree lists no deployment node for either. The dart has only a guide-light test node, `base_hit_node.hpp`.
- The README gives no accuracy, frame rate, latency or hit rate, and names no onboard computer or camera model.
- Camera calibration, the serial protocol and the meaning of the YAML parameters are not explained in the README. Expect to read the code to adapt it to another robot.
- No license is stated. Ask the authors before reusing the code, and check the terms of the Tongji SuperPower project it builds on.
- The README and the setup guides in `scripts` are in Chinese. The README does not state the team's full name or season.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
