# Yandy-Arm: automatic ore-handling controller for a 2026 engineer, CONE (Dalian Maritime)

<!-- source: https://github.com/RoboMaster-DLMU-CONE/yandy-arm -->
<!-- section: embedded/engineer-control -->
<!-- about: C++23 onboard-computer controller for CONE's 2026 engineer: a 6-DOF arm that detects, picks up and stores ore, with a 250 Hz control loop and a simulation mode. -->

C++23 program for the onboard computer of CONE's 2026 engineer robot. It drives a 6-DOF arm that finds ore with a camera, picks it up and stores it. The README describes the full pipeline as implemented but shows no match or success-rate results.

[Repository](https://github.com/RoboMaster-DLMU-CONE/yandy-arm) · C++ · C ONE (Dalian Minzu University) · 2026 · license: ISC · last change 2026-04-02

## What you need

- Linux, Ubuntu 22.04 or later
- GCC 13+ (C++23) and CMake 3.31+
- Hikrobot industrial camera with the MVS SDK
- Arm joint motors on a CAN bus, driven through the OneMotor library
- HySerial for serial input from the remote control
- Pinocchio, Ruckig, OMPL, Eigen3
- Boost (MSM state machine)
- OpenCV and OpenVINO
- spdlog, tomlplusplus, TL-expected

## Build and run

1. Install the listed libraries. CMake locates them with the find scripts in `cmake/Modules/`.
2. Configure a release build: `cmake -B cmake-build-release -DCMAKE_BUILD_TYPE=Release`
3. Compile: `cmake --build cmake-build-release`
4. To test without hardware, set `simulate = true` in `config/robot.toml`.
5. Start the controller: `./cmake-build-release/yandy_arm`
6. Keys: G enables or disables the arm, F enters or exits fetching, R enters or exits storage, C opens or closes the gripper, Z clears errors and resets the origin, B is emergency stop.
7. Optional examples: `cmake -B build -DYANDY_BUILD_EXAMPLES=ON`, `cmake --build build`, then `./build/example/yandy_arm_example`. The teleoperation client is also off by default: `YANDY_BUILD_TELEOP_CLIENT`.
8. For more log detail, set `level = "debug"` in `config/log.toml`.

## Where things are

| Path | What is there |
|---|---|
| `config/robot.toml` | Main robot settings, including the simulation switch |
| `config/joint.toml` | Joint parameters |
| `config/effector.toml` | Gripper PID values |
| `config/vision.toml` | Vision parameters |
| `config/urdf/` | URDF model of the arm |
| `config/yolo/` | YOLO detection model |
| `config/fsm.puml` | State machine definition in PlantUML |
| `doc/fsm.md` | State machine logic and key bindings |
| `include/yandy/modules/` | Module interfaces |
| `src/Robot.cpp` | Main control class that ties the modules together |
| `src/modules/` | Module implementations, including FSM.cpp |
| [`example/`](https://github.com/RoboMaster-DLMU-CONE/yandy-arm/tree/main/example) | Example programs, off by default in the build |

## Good to know

- Control and vision run in separate threads and exchange data through a lock-free buffer, so slow image processing does not stall the 250 Hz (4 ms) control loop.
- Ruckig generates the real-time trajectories, Pinocchio supplies dynamics feedforward for gravity and inertia, and OMPL RRTConnect plans collision-free paths.
- README figures: vision about 30 FPS, Ruckig under 0.1 ms, OMPL path planning under 1 s, state machine response under 100 microseconds. No test conditions or computer model are given.
- Five states: disabled, manual, fetching, storage and error. To add one, edit `config/fsm.puml`, the enum in `include/yandy/common/Types.hpp` and `src/modules/FSM.cpp`.
- The program tracks whether the gripper holds ore and how many are stored. If vision gets this wrong, Ctrl+F flips the holding state and Ctrl+E or Ctrl+Q changes the count by +1 or -1.
- Another arm would likely need its own URDF, joint and gripper settings, vision parameters and possibly a new detection model. The README has no porting or calibration guide.
- The README gives no install commands or versions for the libraries, and no motor models, camera model, wiring or mechanical files.
- GitHub lists the license as ISC, a short permissive license that requires keeping the copyright notice. The README's own license section is empty.
- Small, recent project: 1 star, created 2026-02-05, last changed 2026-04-02. This note is based on the README and top-level file list, not on the source code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
