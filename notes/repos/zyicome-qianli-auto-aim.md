# qianli_auto_aim: ROS 2 armor plate auto-aim workspace, QianLi team, 2024-2025

<!-- source: https://github.com/zyicome/qianli_auto_aim -->
<!-- section: vision/auto-aim -->
<!-- about: QianLi team ROS 2 auto-aim that finds four light bar corners with a 640x640 OpenVINO network, corrects PnP yaw by projection and predicts motion with two models. -->

ROS 2 auto-aim workspace by one developer of the QianLi team. A 640x640 neural network run with OpenVINO finds the four light bar corners of an armor plate, then a two-model method predicts target motion. The README does not name a target robot. Trajectory correction and fire control tuning are still open.

[Repository](https://github.com/zyicome/qianli_auto_aim) · C · MechaX (Chongqing University) · license: not stated · last change 2025-04-20

## What you need

- ROS 2 (distribution not stated)
- OpenCV 4.5.4
- CMake
- OpenVINO (version not stated)
- C and C++ toolchain
- Industrial camera: Hikvision and MindVision are named in the plan; final support is not confirmed
- Integrated GPU: the plan pairs it with OpenVINO acceleration

## Build and run

1. Install ROS 2, OpenCV 4.5.4, CMake and OpenVINO. The README gives no install commands.
2. Build from the repository root, which holds `src/`: `colcon build`
3. Load the workspace: `. install/setup.bash`
4. Start it: `ros2 launch rm_startup rm_launch.py`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/zyicome/qianli_auto_aim/blob/main/README.md) | Goals, first design plan, the method actually used, to-do list, requirements and build commands (Chinese) |
| [`src/`](https://github.com/zyicome/qianli_auto_aim/tree/main/src) | ROS 2 source; the launch command uses a package named `rm_startup`. Contents were not listed for this note |
| [`MYLOG.md`](https://github.com/zyicome/qianli_auto_aim/blob/main/MYLOG.md) | By its name, a development log; not read for this note |

## Good to know

- The README separates an early plan from the method actually used. Power rune detection, anti-dart defense and automatic calibration appear only in the plan, so do not assume they exist.
- The author reports that PnP gave inaccurate yaw for the armor plate and marks this as solved with a projection-based method. An earlier problem was that jitter in the detected light bar corners made the PnP result jump.
- Still open in the to-do list: trajectory correction and estimation, better motion equations and fine fire control, a fast-converging model for sideways motion, and parameter updates.
- The plan lists the coordinate frames as camera_optical_frame, camera_link, gimbal_joint, odom, shoot. Another robot will need its own transforms between them.
- The plan counts image capture, processing, serial transfer, gimbal movement, feeding and flight time as aiming delay. It calls gimbal movement time hard to control.
- The README gives no frame rate, latency, hit rate or detection accuracy figures.
- The README does not cover camera calibration, the serial protocol to the embedded controller, parameter files or where the network weights are.
- No license is stated, so ask the authors before reusing the code.
- The first version was scheduled for 2024-08-22 to 2024-09-12. The last repository change was 2025-04-20.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
