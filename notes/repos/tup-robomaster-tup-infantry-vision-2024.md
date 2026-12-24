# TUP-Vision-2024: ROS 2 auto-aim and power rune code, Shenyang Aerospace University, 2024

<!-- source: https://github.com/tup-robomaster/tup-infantry-vision-2024 -->
<!-- section: vision/auto-aim -->
<!-- about: ROS 2 auto-aim and power rune code for infantry, hero and sentry by TUP (Shenyang Aerospace University), 2024 season, using OpenVINO 2022.1 and Ceres. -->

One ROS 2 vision codebase shared by infantry, hero and sentry, from team TUP of Shenyang Aerospace University. It detects armor plates and the power rune, predicts their motion, handles spinning targets, and talks to the embedded controller. The README labels it V 1.7 Beta.

[Repository](https://github.com/tup-robomaster/tup-infantry-vision-2024) · C · TUP (Shenyang Aerospace University) · 2024 · license: not stated · last change 2024-10-10

## What you need

- ROS 2 Humble or Galactic
- OpenVINO 2022.1 (offline installer)
- OpenCV (README links 4.2.0) with opencv_contrib (README links the 4.x branch)
- Ceres Solver, latest stable release
- Eigen (README links 3.4.0)
- glog (README links v0.5.0)
- Daheng MER-139 camera (tested with an 8 mm lens) plus the Daheng SDK
- Hikvision MV-016 camera plus the Hikrobot SDK
- USB-CDC virtual serial link to the embedded controller

## Build and run

1. Install ROS 2, OpenVINO 2022.1, glog and the camera SDKs. The README notes that the OpenVINO and camera SDK installers need permissions granted first.
2. Build Ceres before Eigen, as the README instructs. Build OpenCV together with opencv_contrib; extra build arguments are required, but the README does not list them.
3. Measure your robot: camera intrinsics and distortion, camera-to-IMU transforms, gyro-to-gimbal-axis translation, and camera-to-barrel yaw, pitch, x, y and z offsets.
4. Put the calibration data, such as camera intrinsics and the camera-to-IMU matrix, in `info_config.yaml` in the `config` folder.
5. Tune the parameters that depend on the robot and the environment in `init_config.yaml`, in the same folder.
6. For debugging, use the launch file stored under the `armor_processor` package. It starts all nodes for auto-aim or for the power rune.
7. For matches, edit the paths inside `WatchDog.sh`, then run it to monitor the nodes and restart them after a fault.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/tup-robomaster/tup-infantry-vision-2024/blob/main/README.md) | Package table, dependency list, quantities to measure, and config file overview (Chinese) |
| [`src/`](https://github.com/tup-robomaster/tup-infantry-vision-2024/tree/main/src) | Source folder; the listing provided does not show its contents. The README names the packages but not their exact paths |
| [`WatchDog.sh`](https://github.com/tup-robomaster/tup-infantry-vision-2024/blob/main/WatchDog.sh) | Match-day script that monitors and restarts the nodes; its paths must be edited |
| [`.vscode/`](https://github.com/tup-robomaster/tup-infantry-vision-2024/tree/main/.vscode) | VS Code editor settings |

## Good to know

- Packages named in the README: `vision_interfaces` (messages), `rm_serial_port` (serial protocol), `camera_driver`, `armor_detector`, `armor_processor` (prediction), `buff_detector` and `buff_processor` (power rune).
- The only stated result is fairly accurate recognition at 0-7 m with the Daheng camera and an 8 mm lens. No hit rate, frame rate or latency is given.
- The README gives no build command, no launch command and no launch file name. It also does not name the onboard computer or the Ubuntu version.
- The code is a rewrite of the team's earlier program, begun in November 2023. The author credits Chen Jun's RV code as the inspiration and connected this code to the RV prediction model.
- `camera_driver` covers Daheng, Hikvision, MindVision and USB cameras, plus video files as input.
- The protocol to the embedded controller is defined in `rm_serial_port`. A team with different firmware should expect to match or change it.
- Each package is said to have its own README with details. Those files were not read for this note, and folder layouts differ between packages.
- No license is stated, so reuse terms are unclear. Ask the authors before reusing the code; the README lists a QQ contact.
- The author planned to keep updating through the 2025 season, but the last recorded change is 2024-10-10.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
