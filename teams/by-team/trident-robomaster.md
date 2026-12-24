<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Trident RoboMaster

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 9 links · Unknown

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [CAN bus bench: live bus load and packet loss tester for RoboMaster motors](https://github.com/trident-rm/can-bus-bench) `EN` | tool | Rust GUI plus Embassy firmware for the DAMIAO DM-MC-02 (STM32H723). Shows live bus load, packet loss and motor speed, with CSV logs. One classic CAN bus takes DJI, DAMIAO and LingKong motors; two CAN FD buses take DAMIAO only. | Trident RoboMaster · Apache-2.0 / MIT | [Motor protocol notes](https://github.com/trident-rm/can-bus-bench/blob/main/docs/protocols.md) · [Custom CAN protocol guide](https://github.com/trident-rm/can-bus-bench/blob/main/docs/custom-protocol.md) · [DM-MC-02 firmware](https://github.com/trident-rm/can-bus-bench/tree/main/firmware) · [Nine-motor arm test firmware](https://github.com/trident-rm/can-bus-bench/tree/main/robot-arm-test-firmware) |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Linux receiver for the DJI VT13 USB video link, with a TV-box display kiosk](https://github.com/trident-rm/rm_mobile_vt) `EN` | code | Reads HEVC video from the VT13 receiver over USB and gives OpenCV frames through a Python API. A native C worker on a CM311-1S TV box held 59 FPS at 1080p for 30 minutes, but needs a custom kernel module. Has BOM and replay tool. | Trident RoboMaster | [Latency and development notes](https://github.com/trident-rm/rm_mobile_vt/blob/main/archive/DEVELOPMENT_FLOW_AND_LATENCY.md) · [CM311 build and deployment guide](https://github.com/trident-rm/rm_mobile_vt/blob/main/docs/REMOTE_MACHINE_USAGE.md) |
| [Starter firmware project for STM32F407 with CMake and OpenOCD](https://github.com/trident-rm/Demo-RM-C) | template | C11 teaching project for the STM32F407IGH6 that blinks the RGB LED and reads the key. Shows a Keil-free setup with CubeMX, CMake/Ninja, VS Code Cortex-Debug, and OpenOCD configs for CMSIS-DAP, ST-Link and J-Link. | Trident RoboMaster | [Repo notes](../../notes/repos/trident-rm-demo-rm-c.md) |
| [STM32F407 sample project for the EIDE extension in VS Code](https://github.com/trident-rm/Demo-RM-C-EIDE) | code | Small STM32F407 CubeMX project set up for EIDE in VS Code. Shows how to install the GNU Arm toolchain and OpenOCD on Windows, then build and test the flash setup without a board. Notes cover switching from Microsoft C/C++ to clangd. | Trident RoboMaster | [Toolchain setup notes](https://github.com/trident-rm/Demo-RM-C-EIDE/blob/main/docs/toolchains.md) |
| [Trident engineer arm planning with MoveIt and PyRoki (ROS 2)](https://github.com/trident-rm/engineer-algorithm) `EN` | code | ROS 2 Jazzy workspace for an engineer arm: URDF and MoveIt config, PyRoki inverse kinematics, keyboard jogging, serial link to the real arm, and a light-marker vision node for picking up energy units. README keeps a dated debug log. | Trident RoboMaster | [Repo notes](../../notes/repos/trident-rm-engineer-algorithm.md) |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [rm-simulator: RMUC and RMUL 2027 field simulator in Rust](https://github.com/trident-rm/rm-simulator) `EN` | code | First-person simulator built with Bevy from field CAD. Has combat, territory control, rune and assembly rules, local or network play, 3v3 and 1v1 league modes, and an optional ROS 2 adapter that publishes simulated Livox data. | Trident RoboMaster · 2027 · MIT OR Apache-2.0 | [Project website](https://trident-rm.github.io/rm-simulator/) · [Trident organization](https://github.com/trident-rm) · [The Book of EC (embedded guide, Chinese)](https://github.com/trident-rm/The-Book-of-EC) · [RM2026 radar algorithm](https://github.com/trident-rm/RM2026_Radar_Algorithm) |

## Learning paths

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Trident navigation training assignment: local obstacle map in ROS 2 and Gazebo](https://github.com/DEANX-max/control-navigation-assignment) | course | Trainees write point cloud projection and grid inflation so a robot avoids 120 pillars, 60 of them missing from the prior map. Uses ROS 2 Humble and Gazebo Fortress in Docker. D* Lite planner, PID controller and self-check scripts supplied. | Trident RoboMaster | [Repo notes](../../notes/repos/deanx-max-control-navigation-assignment.md) · README says the repo is for in-team teaching only |

## Software tools

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [LarkAI: self-hosted team task board synced with Feishu (Lark)](https://github.com/trident-rm/LarkAI) `EN` | tool | Rust/Axum and React web app that pulls Feishu tasks, tables and calendar events into personal lists, a team board, a dependency graph and an overdue/blocked overview. Docker and SQLite; a demo mode runs without Feishu. | Trident RoboMaster | [Feishu setup](https://github.com/trident-rm/LarkAI/blob/main/docs/FEISHU_SETUP.md) · [Deployment guide](https://github.com/trident-rm/LarkAI/blob/main/docs/DEPLOYMENT.md) · [Architecture](https://github.com/trident-rm/LarkAI/blob/main/docs/ARCHITECTURE.md) · Live sync needs a Feishu app and credentials |
| [Engineer arm reach calculator that runs in a browser](https://github.com/trident-rm/Mathmatic-Robotic-Arm-Fast-Iterators) | tool | Offline HTML tool that models an arm as joints and links, plots the reachable space within joint limits, and checks it against the rulebook's three assembly levels. Link-length search runs only in Node.js, not the page. No collision or dynamics checks. | Trident RoboMaster | [Repo notes](../../notes/repos/trident-rm-mathmatic-robotic-arm-fast-iterators.md) · [Built HTML tool folder](https://github.com/trident-rm/Mathmatic-Robotic-Arm-Fast-Iterators/tree/main/build) · [MATLAB code](https://github.com/trident-rm/Mathmatic-Robotic-Arm-Fast-Iterators/tree/main/matlab) |
