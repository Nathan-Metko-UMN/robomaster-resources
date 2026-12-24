<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Foray (Zhaoqing University)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 7 links · China

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Foray multi-robot, multi-board MCU firmware in C++17](https://github.com/ZQU-Foray/foray_mcu) | code | Layered firmware for DM-MC02 (STM32H723) and DM-MC01 (STM32C593) boards. Apps such as chassis, gimbal and IMU talk only through topics; the OS layer is FreeRTOS or bare metal. CMake presets, OpenOCD flashing and host unit tests. | Foray (Zhaoqing University) · 2027 | [Repo notes](../../notes/repos/zqu-foray-foray-mcu.md) |
| [Foray Diesel platform: C++ hardware layer for Livox LiDAR and Hikvision cameras](https://github.com/ZQU-Foray/diesel_platform) | code | C++17 base for an onboard computer: clocks, hot-reload YAML parameters, frame pools. Livox Mid-360s and Hikvision MV-CS004-10GC drivers tested on hardware. ROS 2 Humble output covers images only; the USB link to the MCU is untested. | Foray (Zhaoqing University) · Apache-2.0 | [Repo notes](../../notes/repos/zqu-foray-diesel-platform.md) · [Livox driver notes](https://github.com/ZQU-Foray/diesel_platform/blob/main/docs/driver_livox.md) · [Hikvision driver notes](https://github.com/ZQU-Foray/diesel_platform/blob/main/docs/driver_hikvision.md) · [Driver deployment (SDK, network, PPS/PTP)](https://github.com/ZQU-Foray/diesel_platform/blob/main/docs/driver_deployment.md) · [Survey: how RM teams package camera SDKs](https://github.com/ZQU-Foray/diesel_platform/blob/main/docs/sdk_packaging_survey.md) · [Three-layer architecture](https://github.com/ZQU-Foray/diesel_platform/blob/main/docs/architecture_layers.md) · [Hardware layer design](https://github.com/ZQU-Foray/diesel_platform/blob/main/docs/hal_architecture.md) |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Foray 2027 software architecture and interface documents](https://github.com/ZQU-Foray/foray_docs) | article | Design docs for a ROS 2 stack aimed at 3v3 RMUL: layers, world model, decision interface, planned match simulator, RL-trained opponents and match logging. Also interface rules and an armor light detection study. Much is not built yet. | Foray (Zhaoqing University) · 2027 | [Repo notes](../../notes/repos/zqu-foray-foray-docs.md) · [Algorithm architecture](https://github.com/ZQU-Foray/foray_docs/blob/main/algorithm_structure.md) · [Interface contract rules](https://github.com/ZQU-Foray/foray_docs/blob/main/interface_contract.md) · [Armor light color and pattern study](https://github.com/ZQU-Foray/foray_docs/blob/main/dual_stream_disentanglement.md) · [Repository structure](https://github.com/ZQU-Foray/foray_docs/blob/main/repository_structure.md) · [Decision repo (docs only, no code yet)](https://github.com/ZQU-Foray/diesel_decision) · [Robot bringup repo (docs only, no code yet)](https://github.com/ZQU-Foray/diesel_robots) |
| [Foray prior-map LiDAR localization for sentry and infantry](https://github.com/ZQU-Foray/diesel_localization) | code | ROS 2 Humble packages that match MID360 scans to a prebuilt point cloud map with 5 Hz GICP, using Point-LIO only for odometry. Points that do not fit the map are clustered as moving objects. Map-building tools are not included. | Foray (Zhaoqing University) · 2027 | [Repo notes](../../notes/repos/zqu-foray-diesel-localization.md) |
| [RMUL 2027 3v3 field simulation for Gazebo Fortress and ROS 2 Humble](https://github.com/ZQU-Foray/diesel_simulation) | code | Two ROS 2 Humble packages: the RMUL 2027 field (DAE meshes, SDF world, PGM/PCD maps) and launch scripts. Feeds simulated 32-line LiDAR and IMU data to Point-LIO, localization and Nav2. Localization code is in a separate repo. | Foray (Zhaoqing University) · 2027 | [Repo notes](../../notes/repos/zqu-foray-diesel-simulation.md) · [Repo notes: foray_docs](../../notes/repos/zqu-foray-foray-docs.md) · [Navigation repo (README says no source yet)](https://github.com/ZQU-Foray/diesel_navigation) · [Team architecture and naming docs](https://github.com/ZQU-Foray/foray_docs) |

## Teams

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Foray team GitHub: Diesel ROS 2 autonomy stack, early stage (Zhaoqing University)](https://github.com/ZQU-Foray) | code | 19 public repos. Diesel, the robot computer software, covers LiDAR localization, navigation (ROS 2, Nav2), auto-aim and decision. Of its repos shown, only localization lists a code language (C++). Also C firmware and a docs repo. | Foray (Zhaoqing University) · 2027 | [Repo notes: diesel_localization](../../notes/repos/zqu-foray-diesel-localization.md) · [Repo notes: foray_mcu](../../notes/repos/zqu-foray-foray-mcu.md) · [Repo notes: foray_docs](../../notes/repos/zqu-foray-foray-docs.md) · [diesel_localization (working code)](https://github.com/ZQU-Foray/diesel_localization) · [foray_mcu (firmware)](https://github.com/ZQU-Foray/foray_mcu) · [foray_docs (architecture)](https://github.com/ZQU-Foray/foray_docs) · [diesel_navigation (plan only on main)](https://github.com/ZQU-Foray/diesel_navigation) · [diesel_decision (plan only)](https://github.com/ZQU-Foray/diesel_decision) · [diesel_ws (placeholder workspace)](https://github.com/ZQU-Foray/diesel_ws) |

## Software tools

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Foray team portal with web-based STM32 flashing and serial debugging](https://github.com/ZQU-Foray/foray_web) | code | Self-hosted Python and Vue 3 portal that syncs tasks, schedules, roster and purchasing with Feishu tables. Also flashes ELF, HEX or BIN files through Vllink Basic2, DAPLink or J-Link on the server, with wireless serial in the browser. | Foray (Zhaoqing University) · MIT | [Repo notes](../../notes/repos/zqu-foray-foray-web.md) |
