# Ember: ROS-free C++ auto-aim and power rune code, PHOENIX (Hangzhou Dianzi), RM2026

<!-- source: https://github.com/HDU-PHOENIX/Sc_vision -->
<!-- section: vision/auto-aim -->
<!-- about: PHOENIX's 2026 C++ auto-aim and power rune code for infantry, without ROS, with IMM spin tracking, calibration tools and video tests; setup guide unfinished. -->

Vision code by team PHOENIX of Hangzhou Dianzi University for the 2026 season. It covers auto-aim, power rune shooting, calibration and tests. The main branch is mostly used on infantry; other robots have their own branches. It runs on real robots, but the setup guide is unfinished and refactoring is planned.

[Repository](https://github.com/HDU-PHOENIX/Sc_vision) · C++ · PHOENIX (Hangzhou Dianzi University) · 2026 · license: MIT · last change 2026-09-17 · **[Code tour](../code-tours/hdu-phoenix-sc-vision.md)**

## What you need

- Industrial camera; the team's tests used a 6 mm lens (camera model not stated)
- C board as embedded controller, linked to the vision program
- DM (Damiao) IMU: a test program exists; whether it is required is not stated
- USB cameras: test programs exist for single and multiple cameras
- CMake and a C++ compiler (versions not stated)
- ROS only for the sentry version, which shares a virtual serial port with navigation

## Build and run

1. Pick the branch for your robot type; `main` is mainly for infantry.
2. Read `Quickstart.md` for setup. The README marks it as unfinished and gives no build commands itself.
3. Set up the YAML file for your robot in `configs/`. `Config_Adjustion_Tutor.md` appears, by its name, to be the tuning guide.
4. In `calibration/`, collect data with `capture.cpp`, then run `calibrate_camera.cpp` and `calibrate_handeye.cpp`. `calibrate_robotworld_handeye.cpp` does hand-eye and also solves the board position.
5. Check detection and tracking on recorded video with `tests/auto_aim_test.cpp`, `tests/auto_buff_test.cpp` and `tests/detector_video_test.cpp`.
6. Check hardware with `tests/camera_test.cpp`, `tests/cboard_test.cpp`, `tests/gimbal_test.cpp` and `tests/fire_test.cpp`.
7. Test the planner offline with `tests/planner_test_offline.cpp`, then on the robot with `tests/planner_test.cpp`.

## Where things are

| Path | What is there |
|---|---|
| [`Quickstart.md`](https://github.com/HDU-PHOENIX/Sc_vision/blob/main/Quickstart.md) | Setup guide, marked unfinished |
| [`configs/`](https://github.com/HDU-PHOENIX/Sc_vision/tree/main/configs) | One YAML configuration file per robot |
| [`src/`](https://github.com/HDU-PHOENIX/Sc_vision/tree/main/src) | Application layer |
| `tasks/auto_aim` | Auto-aim algorithms |
| `tasks/auto_buff` | Power rune algorithms |
| `tasks/omniperception` | All-around perception algorithms |
| [`io/`](https://github.com/HDU-PHOENIX/Sc_vision/tree/main/io) | Hardware abstraction layer |
| [`calibration/`](https://github.com/HDU-PHOENIX/Sc_vision/tree/main/calibration) | Image capture, camera intrinsics and hand-eye calibration programs |
| [`tests/`](https://github.com/HDU-PHOENIX/Sc_vision/tree/main/tests) | Test programs for video, cameras, C board, IMU, gimbal, firing and planner |
| [`tools/`](https://github.com/HDU-PHOENIX/Sc_vision/tree/main/tools) | Extended Kalman filter, trajectory solver, plotter, recorder, logger, YAML parser |
| [`assets/`](https://github.com/HDU-PHOENIX/Sc_vision/tree/main/assets) | Demo material and network weights |
| [`imm.md`](https://github.com/HDU-PHOENIX/Sc_vision/blob/main/imm.md) | By its name, notes on the IMM spin model |

## Good to know

- A three-model IMM (interacting multiple model) filter models spin separately, to follow spinning robots that change speed.
- The team reports at least 40% hits at about 2 rev/s, which it calls a conservative estimate, and good tracking and hitting within 4 m using a 6 mm lens. Test conditions are not described further.
- A finite state machine controls fire and picks the target plate by spin speed. The updates list a new outpost model with its own firing window and a working power rune pipeline.
- Known conflict: the planner overwrites the aimer's output to the C board. The team plans to split decisions, gimbal control and fire control, and send a single message.
- Other open work: rework the firing decision, retrain the large and small power rune models, and possibly add a tracker dimension for spinning targets that change height and speed.
- Corner reprojection ESEKF, factor graph optimization and a simulation setup are listed as experimental and not yet added. The simulation notes say the outpost model there still needs changing.
- The sentry branch depends on ROS and needs adaptation; see that branch's README.
- The README gives no build commands, dependency list, operating system or onboard computer model.
- MIT license. The README credits WUST `awakening`, Tongji `sp_vision_25`, Shenzhen University `RobotDetectionModel`, `rm_vision` and Jilin `jlu_vision_26` as references.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
