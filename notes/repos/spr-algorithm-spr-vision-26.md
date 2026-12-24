# spr_vision_26: auto-aim and power rune vision code, SPR (CUP Beijing), season 2026

<!-- source: https://github.com/SPR-Algorithm/spr_vision_26 -->
<!-- section: vision/auto-aim -->
<!-- about: SPR's 2026 C++17 vision code for infantry and sentry, based on sp_vision_25: full auto-aim pipeline, plus a rewritten power rune module that cannot aim or fire yet. -->

C++17 vision stack for infantry and sentry robots by team SPR, China University of Petroleum (Beijing), built on Tongji's sp_vision_25 and the team's earlier SPR-Vision-2026. Auto-aim covers detection through fire decision. The rewritten power rune module detects the rune and estimates its motion but cannot follow or fire yet.

[Repository](https://github.com/SPR-Algorithm/spr_vision_26) · C++ · SPR (China University of Petroleum, Beijing) · 2026 · license: MIT · last change 2026-12-18

## What you need

- RoboMaster C board (embedded controller) linked over CAN (SocketCAN)
- Industrial camera from Hikrobot or MindVision, or a plug-and-play USB camera
- DAMIAO IMU: driver included
- Onboard computer: Intel NUC is named for GPU inference, which needs the Intel GPU driver
- C++17 compiler and CMake
- OpenVINO (models as .xml + .bin)
- spdlog for logging; PlotJuggler for live plots over UDP
- ROS2: optional, for sentry multi-machine cooperation
- Docker: optional, `Dockerfile` and `docker-compose.yml` included

## Build and run

1. Set up the environment from the GitHub Wiki (Chinese); the README has no install or build commands. `Dockerfile` and `docker-compose.yml` are the other starting point.
2. Copy `configs/example.yaml` as the base for your robot's YAML file. Field meanings are in the Wiki.
3. Put model files in `assets/` and set the `yolo*_model_path` fields in the robot's YAML file.
4. Calibrate with the programs in `calibration/`: `capture.cpp` collects data, `calibrate_camera.cpp` gives intrinsics, `calibrate_handeye.cpp` or `calibrate_robotworld_handeye.cpp` gives hand-eye.
5. Check parts separately with the programs in `tests/`: `camera_test.cpp`, `cboard_test.cpp`, `gimbal_test.cpp`, `fire_test.cpp`; `auto_aim_test.cpp` runs auto-aim on video.
6. Run the main program for your robot from `src/`, for example `standard.cpp` or `standard_mpc.cpp` for infantry, `sentry.cpp` for sentry. The config file path is a command line argument.
7. `autostart.sh` is the automatic start script.

## Where things are

| Path | What is there |
|---|---|
| [`src/`](https://github.com/SPR-Algorithm/spr_vision_26/tree/main/src) | Main programs: infantry (`standard*.cpp`, `mt_standard.cpp`), sentry (`sentry*.cpp`), and auto-aim and power rune debug builds |
| `tasks/auto_aim/` | Detector, digit classifier, PnP solver, EKF target, tracker, aimer, shooter, YOLO wrappers |
| `tasks/auto_aim/planner/tinympc/` | MPC trajectory planner |
| `tasks/auto_aim/multithread/` | Threaded detector (`mt_detector`), the reference for multithreaded builds |
| `tasks/auto_buff/` | Rewritten power rune module, stages S1 to S6; S6 (decision) is a stub |
| `tasks/omniperception/` | Sentry only: merges detections from several cameras and picks a target |
| [`io/`](https://github.com/SPR-Algorithm/spr_vision_26/tree/main/io) | Drivers and protocols: C board, SocketCAN, cameras, gimbal, DAMIAO IMU, serial, ROS2 |
| [`configs/`](https://github.com/SPR-Algorithm/spr_vision_26/tree/main/configs) | One YAML file per robot or function; start from `example.yaml` |
| [`calibration/`](https://github.com/SPR-Algorithm/spr_vision_26/tree/main/calibration) | Camera intrinsic and hand-eye calibration, data capture, video splitting |
| [`tests/`](https://github.com/SPR-Algorithm/spr_vision_26/tree/main/tests) | Test programs for cameras, C board, gimbal, firing, planner, and detection on video |
| [`tools/`](https://github.com/SPR-Algorithm/spr_vision_26/tree/main/tools) | EKF, PID, trajectory model, math, image, logging, plotting and recording helpers |
| [`debug/`](https://github.com/SPR-Algorithm/spr_vision_26/tree/main/debug) | Web debugging tool |

## Good to know

- Power rune: `decide()` in stage S6 currently returns a no-control command. Interception prediction, trajectory solving and the fire state machine are not written, so the module cannot follow a blade or shoot.
- Auto-aim pipeline: YOLO v5/v8/v11 detection with fallback to classical vision, `tiny_resnet.onnx` digit classification (9 classes, 0 to 8), PnP, EKF tracking, then aimer or MPC planner with trajectory compensation.
- CAN protocol: C board sends the IMU quaternion on 0x01 and muzzle speed on 0x101, plus a mode (idle, auto_aim, small_buff, big_buff). Vision replies on 0xFF with yaw, pitch and a shoot flag. Your firmware must match.
- Known limit: `planner.cpp` computes projectile flight time only once. The team plans 3 to 5 iterations and expects better hits beyond 8 m and on targets with high lateral speed.
- Known limits: no auto exposure, so image quality changes with lighting. On fast spinning targets, aim switches between armor plates and tracking jitters; a 4-level aiming state machine is planned.
- The EKF has 11 states and models target yaw only, not pitch or roll. An error-state EKF is planned for targets on uneven ground. Camera and IMU time sync testing is still on the to-do list.
- New robot: add a YAML file in `configs/`, a main program in `src/` modeled on `standard.cpp`, a target in the top-level `CMakeLists.txt`, and a driver in `io/` if the hardware is new.
- The README gives no build commands, dependency versions, OS version, or measured accuracy, frame rate or hit rate. Setup, YAML fields and calibration steps are left to the Wiki, which was not read for this note.
- MIT license. Compare it with TongjiSuperPower/sp_vision_25 before choosing: the README says SPR followed that project's overall framework, with changes, and rebuilt the power rune module.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
