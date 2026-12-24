<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Transistor (Beihang University)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 11 links · China

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [RM2027 custom client protocol backend with MQTT broker and video link](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend) | code | C++17 server and client for all 32 commands in protocol V1.0.0. Has a built-in MQTT broker, HEVC video over UDP with fault injection, C and Python APIs, PyQt5 panels and tests. Not compatible with the RM2026 protocol. | Transistor (Beihang University) · 2027 · MIT | [Repo notes](../../notes/repos/buaa-transistor-alg-rm2027-customterminal-communicationbackend.md) · [Code tour](../../notes/code-tours/buaa-transistor-alg-rm2027-customterminal-communicationbackend.md) · [Forum post](https://bbs.robomaster.com/article/1972652) · [GUI demo video](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/2bf3f31508cd484491d507249612c2261793285872481/2026-10-29%2022-33-45.mp4) |
| ⭐ [Transistor MPC torque controller for a dual-yaw gimbal with locked roll](https://github.com/BUAA-Transistor-alg/TorqueControllerForRollGimbal) | code | C++17 MPC at 200 Hz for big yaw, small yaw and pitch; roll is mechanically locked. Has chassis motion filter, offline simulation, Python bindings and tests. README calls it a bird photography gimbal; start() drives hardware without safety checks. | Transistor (Beihang University) | [Repo notes](../../notes/repos/buaa-transistor-alg-torquecontrollerforrollgimbal.md) · [MPC controller example and API notes](https://github.com/BUAA-Transistor-alg/TorqueControllerForRollGimbal/blob/HEAD/examples/mpc_controller/README.md) · [Bring-up and protection conditions](https://github.com/BUAA-Transistor-alg/TorqueControllerForRollGimbal/blob/HEAD/ROLL_LOCKED_BRINGUP.md) |
| [MPC torque controller for the gimbal yaw axis](https://github.com/BUAA-Transistor-alg/TorqueController) | code | Onboard Linux computer fuses a fast IMU with slower MCU data over USB serial and solves yaw torque by MPC at 100 Hz in the example. C++17 with Ceres, plus PyTorch parameter identification and MCU demo code. Yaw lags target 0.2 s by design. | Transistor (Beihang University) | [Repo notes](../../notes/repos/buaa-transistor-alg-torquecontroller.md) |
| [BUAA torque controller for dual-yaw (big and small yaw) gimbals](https://github.com/BUAA-Transistor-alg/TorqueControllerForBigSmallYaw_v2) `EN` | code | Torque controller for a gimbal with a big and a small yaw axis. C++ source built with CMake, including an mpc folder, plus Python code, a dynamic model, identified parameters and a sentry velocity-check plot. No readme. | Transistor (Beihang University) |  |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [ArmorDatasetConverter: turn old armor plate photos into a YOLO-Pose set with new plate art](https://github.com/BUAA-Transistor-alg/ArmorDatasetConverter) | tool | Python tool that finds armor plates in photos with an ONNX model, erases them and pastes new target images using a homography, then writes YOLO-Pose labels. Optional LED dot-matrix rendering adds moire. Includes a dataset viewer. | Transistor (Beihang University) · 2027 | [Repo notes](../../notes/repos/buaa-transistor-alg-armordatasetconverter.md) · [Code tour](../../notes/code-tours/buaa-transistor-alg-armordatasetconverter.md) · [Source of the bundled 0726.onnx detector (Shenzhen...](https://bbs.robomaster.com/article/1942761?source=4) · [Forum post](https://bbs.robomaster.com/article/1985797) |
| ⭐ [Transistor 2027 infantry auto-aim in plain C++17 with a separate visualizer](https://github.com/Shawn061003/transistor_rm2027_algorithm_visual_ws) | code | Four-stage async pipeline without ROS 2: YOLO on OpenVINO, 3D solve, EKF prediction with fire control, then shared-memory debug views. Ships models and a test video, so it runs without hardware. Covers CPU core pinning. | Transistor (Beihang University) · 2027 | [Repo notes](../../notes/repos/shawn061003-transistor-rm2027-algorithm-visual-ws.md) |
| [C++ auto-aim pipeline from Beihang's Transistor team (no README)](https://github.com/BUAA-Transistor-alg/UnifiedAutoAimPipeline) | code | C++ auto-aim project with model, config, Python, test and auto-launch folders plus Git submodules. No README or setup guide, so expect to read the source. Active in December 2026. Forked from huhu23333's repo of the same name. | Transistor (Beihang University) | [Upstream repo](https://github.com/huhu23333/UnifiedAutoAimPipeline) |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [GUGANAV: RM2027 sentry navigation workspace on ROS 2 Humble](https://github.com/LemperorD/guganav) | code | Nav2 stack with Point-LIO odometry, small_gicp relocalization, JPS plus B-spline planning, and PID pure pursuit or acados MPC control. Includes Livox and serial drivers, a decision package and Gazebo sim; prior PCD maps are not included. | Transistor (Beihang University) · 2027 · Apache-2.0 | [Repo notes](../../notes/repos/lemperord-guganav.md) |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Beihang Transistor 2025 electrical and control recruit test (two weeks of tasks)](https://github.com/huanfei-cloud/2025-BeiHang-Robomaster-Electrical-Control-New-Recruit) | course | Reusable task set with control and hardware tracks. Control: Git, CubeMX, CAN, mecanum kinematics, FreeRTOS, a PID class, inverted pendulum. Hardware: AMS1117 board, STM32F407 minimum system board, TPS5430 24 V to 5 V buck. | Transistor (Beihang University) · 2025 | [Repo notes](../../notes/repos/huanfei-cloud-2025-beihang-robomaster-electrical-control-new-recruit.md) |
| [Beihang Transistor 2024 firmware and hardware recruiting test](https://gitee.com/Why7788/ElectronicControl) | code | Entry test planned over 3 weeks; the README shows week 1. Tasks: Git, transfer functions, sorting in C/C++, STM32H750 pin questions, Altium libraries, an object-oriented PID class, Simulink current-loop tuning and an AMS1117 3.3 V board. | Transistor (Beihang University) | [Week 1 test materials](https://gitee.com/Why7788/ElectronicControl/tree/master/%E7%AC%AC%E4%B8%80%E5%91%A8%E6%B5%8B%E8%AF%95%E8%B5%84%E6%96%99) · [README with tasks](https://gitee.com/Why7788/ElectronicControl/blob/master/README.md) |

## Learning paths

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Beihang Transistor training, week 4: navigation and ROS 2 basics](https://www.bilibili.com/video/BV1DjVk6BEaU/) | video | Recorded session from the algorithm group's member training, posted June 2026. Covers the main ideas of robot navigation, ROS 2 basics, and conventions for writing simple ROS 2 packages. | Transistor (Beihang University) |  |
