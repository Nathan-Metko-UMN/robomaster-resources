# Restar sentry auto-aim V1 (restar-25), derived from Tongji SuperPower's vision code

<!-- source: https://github.com/Ze-CHEN1/restar-25 -->
<!-- section: vision/auto-aim -->
<!-- about: C++17 sentry auto-aim from team Restar, based on Tongji SuperPower's code, with YOLO detection, EKF tracking, MPC gimbal planning and USB serial or CAN communication. -->

C++17 auto-aim software for the onboard computer of team Restar's sentry. It covers camera input, armor plate detection, tracking, trajectory compensation, gimbal planning and communication with the embedded controller. The `main` branch is a basic runnable V1; the README gives no accuracy or speed results.

[Repository](https://github.com/Ze-CHEN1/restar-25) · C · 2027 · license: MIT · last change 2026-11-17

## What you need

- Team's computer: Intel Core i7-13620H, Intel UHD Graphics, 16 GB RAM
- Ubuntu 22.04.5 LTS
- GCC 11.4, CMake 3.22, C++17
- OpenCV 4.5.4
- OpenVINO 2024.6.0
- HikRobot industrial camera with the MVS SDK (main camera); MindVision SDK for MindVision cameras
- Ceres Solver, for some solvers and the power rune module
- apt packages: fmt, Eigen3, spdlog, yaml-cpp, libusb-1.0, nlohmann-json, can-utils, screen
- Embedded controller on USB virtual serial, or a SocketCAN interface for older devices

## Build and run

1. Clone V1: `git clone -b main https://github.com/Ze-CHEN1/restar-25.git`, then `cd restar-25`.
2. Install the apt packages listed in `readme.md`, then the camera SDK, OpenVINO and Ceres Solver from their own sites.
3. If OpenVINO is not in `/opt/intel/openvino_2024.6.0/`, change `OpenVINO_DIR` in `CMakeLists.txt`.
4. Build: `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release`, then `cmake --build build -j"$(nproc)"`.
5. Edit `configs/sentry.yaml`: model, inference device, camera exposure and gain, yaw/pitch offsets, tracking, MPC and communication. Check the camera calibration data too.
6. Set the serial link in the config. The example uses `comm_backend: "serial"`, `com_port: "/dev/ttyACM0"` and `baudrate: 921600`.
7. Allow serial access with `sudo usermod -aG dialout "$USER"`, log in again, then check `ls -l /dev/ttyACM*`. For CAN: `sudo ip link set can0 up type can bitrate 1000000`.
8. Run the basic test `./build/auto_aim_test` or the debug program `./build/auto_aim_debug_mpc`. Some test programs need a real camera or embedded controller.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/Ze-CHEN1/restar-25/blob/main/readme.md) | Setup, architecture, list of changes and branch overview, in Chinese |
| [`configs/`](https://github.com/Ze-CHEN1/restar-25/tree/main/configs) | Robot and algorithm parameters; `sentry.yaml` is the main file |
| [`src/`](https://github.com/Ze-CHEN1/restar-25/tree/main/src) | Program entry points |
| `tasks/auto_aim/` | Armor plate auto-aim |
| `tasks/auto_buff/` | Power rune code, V1 |
| `tasks/omniperception/` | All-around perception code, V1 |
| [`io/`](https://github.com/Ze-CHEN1/restar-25/tree/main/io) | Camera and communication interfaces |
| [`calibration/`](https://github.com/Ze-CHEN1/restar-25/tree/main/calibration) | Camera and hand-eye calibration |
| [`tests/`](https://github.com/Ze-CHEN1/restar-25/tree/main/tests) | Standalone test programs |
| [`tools/`](https://github.com/Ze-CHEN1/restar-25/tree/main/tools) | Math, logging and general utilities |
| [`assets/`](https://github.com/Ze-CHEN1/restar-25/tree/main/assets) | Models and related resources |
| [`gimbal_response_test_migration.md`](https://github.com/Ze-CHEN1/restar-25/blob/main/gimbal_response_test_migration.md) | Record of moving the gimbal response test from CAN to USB serial |

## Good to know

- The README credits the base code to Tongji SuperPower's `sp_vision_25`, `sp_vision_24` and `sp_vision_23`. EKF, MPC and detector code includes inherited work; Restar's changes are mainly adaptation, refactoring and bounds fixes.
- Pipeline: YOLOv5, YOLOv8 or YOLO11 armor detection, PnP pose, EKF tracking of position, speed and rotation, then trajectory compensation and TinyMPC planning. A traditional vision detector is also kept. ROS2 is not required.
- A separate University League 3v3 version uses one camera and drops power rune, base, outpost and secondary-camera code. CAN diagnostics, the DAMIAO IMU and ROS2 become optional builds.
- The README describes a bounds fix for two-plate targets and thread-safe debug data under the 3v3 version. It does not say these fixes are in `main`, so check the code before relying on V1.
- Testing of the 3v3 version covers source checks and C++ tests. The README says full performance on a real robot still needs hardware testing. FPS and latency measurements are listed as future work.
- The gimbal response test was moved from `io::CBoard` over CAN to `io::Gimbal` over USB serial. The team reports testing the connection, attitude reception and basic control commands.
- `autostart.sh` does not work as shipped: it has old project paths and depends on `watchdog.sh`. Correct both before using it.
- Setting `GPU` in the YAML does not prove inference runs on the GPU. Install the matching Intel driver and runtime, then confirm the device through an OpenVINO query and the run logs.
- Another robot needs its own calibration, yaw/pitch offsets, planning parameters and matching serial protocol. MIT license; the README also asks users to keep original copyright notices and follow third-party licenses.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
