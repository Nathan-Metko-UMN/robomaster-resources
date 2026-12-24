# SHtech Auto-Aim: AX650 vision auto-aim in C++, ShanghaiTech University, RM2026

<!-- source: https://github.com/Astra-Whale/SHtech_auto_aim -->
<!-- section: vision/auto-aim -->
<!-- about: ShanghaiTech's RM2026 C++ auto-aim reference for the AX650 board, from camera input and armor plate detection to tracking, gimbal planning and serial output, with models and a test video. -->

Reference auto-aim program: image capture, armor plate detection, light-bar corner refinement, PnP, target tracking and gimbal planning, from the ShanghaiTech RoboMaster team. The AX650 path is the main one; the authors say this is not a general framework. No MCU firmware. The README links a Chinese beginner guide on Feishu.

[Repository](https://github.com/Astra-Whale/SHtech_auto_aim) · C++ · Magician (ShanghaiTech University) · 2026 · license: MIT (code only; models and video excluded) · last change 2026-09-07 · **[Code tour](../code-tours/astra-whale-shtech-auto-aim.md)**

## What you need

- AX650 onboard computer running ShanghaiTech's customized system image (AXCL runtime under `/soc`)
- AXCL SDK for the main backend
- Hikvision camera with the MVS runtime and `MVS_PATH` set
- OpenCV and Eigen3
- RMCVSerial, the team's public serial library on its GitLab
- CMake and a C++ compiler
- Embedded controller that sends attitude and robot status over serial
- Alternative backends: CUDA with TensorRT, or ROCm with MIGraphX

## Build and run

1. Get the setup scripts: `git clone --branch for_2026_open_source https://github.com/Astra-Whale/SHtech_auto_aim_AX650-EnvCfg.git`
2. In that folder run `bash AutoInstall.sh`. It is interactive, installs dependencies, AXCL headers, MVS and RMCVSerial, and compiles auto-aim. Do not skip MVS.
3. Reload the environment with `source ~/.bashrc`.
4. To build by hand, in the auto-aim root run `cmake -S . -B build -DINFERENCE_BACKEND=AXCL`, then `cmake --build build -j4`.
5. For a real robot, edit `launch.cfg`: `source` = `0` (Hikvision camera), `port` = the serial device path, and set `model`, `camera_para` and `planner_para`.
6. For an offline demo, set `source` to `test.avi` and `port` to `None` (uses `MockDriver`), with a model that matches the built backend.
7. Start from the repository root with `./build/auto-aim`.
8. Optional service: with the repository at `/root/auto-aim`, run `sudo python3 install_service.py`, `source ~/.bashrc`, `autoaim-enable` (start at boot), `autoaim-start` (start now).

## Where things are

| Path | What is there |
|---|---|
| [`main.cpp`](https://github.com/Astra-Whale/SHtech_auto_aim/blob/public-release-2026/main.cpp) | Object creation and thread setup; read this first |
| [`launch.cfg`](https://github.com/Astra-Whale/SHtech_auto_aim/blob/public-release-2026/launch.cfg) | Run settings: input source, serial port, model, camera and planner files, image flip |
| [`common/`](https://github.com/Astra-Whale/SHtech_auto_aim/tree/public-release-2026/common) | Pipeline and task life cycle (`pipeline.hpp`), data types (`datatype.hpp`), config parser |
| [`sensor/`](https://github.com/Astra-Whale/SHtech_auto_aim/tree/public-release-2026/sensor) | Hikvision camera and video file input |
| [`detect/`](https://github.com/Astra-Whale/SHtech_auto_aim/tree/public-release-2026/detect) | Image preprocessing and armor plate detection |
| [`predict/`](https://github.com/Astra-Whale/SHtech_auto_aim/tree/public-release-2026/predict) | Target selection and tracking |
| [`planner/`](https://github.com/Astra-Whale/SHtech_auto_aim/tree/public-release-2026/planner) | Trajectory compensation and gimbal planning |
| [`timedserial/`](https://github.com/Astra-Whale/SHtech_auto_aim/tree/public-release-2026/timedserial) | Fixed-period command sending and serial drivers |
| [`mathutils/`](https://github.com/Astra-Whale/SHtech_auto_aim/tree/public-release-2026/mathutils) | Coordinate transforms and filters |
| [`asset/`](https://github.com/Astra-Whale/SHtech_auto_aim/tree/public-release-2026/asset) | Models, camera parameters (`camParam/`) and planner parameters (`plannerParam/`) |
| `docs/dependencies-and-assets.md` | Record of dependencies, models and helper tools |
| [`NOTICE`](https://github.com/Astra-Whale/SHtech_auto_aim/blob/public-release-2026/NOTICE) | License limits for third-party code, SDKs, models and video |

## Good to know

- Muzzle speed is not live: the serial path reads `shoot_speed` but then sets a fixed 24.5 m/s, which the planner uses for trajectory and delay. `MockDriver` starts at 28.0 m/s. Change this before relying on it on a robot.
- Camera intrinsics, camera-to-IMU extrinsics and planner parameters depend on the camera, lens and mounting. They must be redone for each robot, and the serial protocol must be checked against your embedded controller.
- Serial field order: yaw, pitch, yaw_speed, pitch_speed, yaw_acc, pitch_acc, distance, shoot, target_id. Angles are in degrees; speeds and accelerations are in rad/s and rad/s^2.
- TensorRT (`TRT`) and MIGraphX (`ONNX`) backends are poorly maintained and tested. Each backend has its own model, and input size, color format, outputs and class numbering must all match, so changing the CMake option alone is not enough.
- PnP treats class numbers 0, 1 and 8 as large armor plates and all others as small. The README says the mapping between training labels and match targets still needs confirming.
- Known bug: `armor_jump_interval` is an `int` initialized with 0.1f, so it becomes 0. This affects the check that blocks firing when the tracked armor plate jumps in whole-robot model mode.
- Other listed open issues: possible thread-safety problem in serial debug logging, video input is not released on close, and `tools/data_plotter.py` does not work with the current output.
- The README gives no unconditional performance or hit rate figures. The index entry's 300 fps and 12 ms latency do not appear in it, so measure on your own hardware.
- Original code is MIT. The models and `test.avi` are not covered by it, and the README says no extra redistribution right is granted; see `NOTICE`. The service script uses high privileges and is meant for internal tests.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
