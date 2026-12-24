<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# SHARK (Jiangnan University, Xiake Bay Campus)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 15 links · China

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [SCALE: BOM and machining file exporter for SolidWorks assemblies](https://bbs.robomaster.com/article/2004432) | tool | Free Windows app that reads a SolidWorks assembly, counts parts, sorts STEP files by process, lists bought parts in Excel, splits multi-body parts and draws thread callouts. At v0.6.9; fully tested only on SolidWorks 2026. | SHARK (Jiangnan University, Xiake Bay Campus) · 2027 · CC BY-NC-SA 4.0 | [SCALE download page](https://www.jnu-shark.club/downloads/scale/) |
| [ESP firmware for the JNU-SHARK practice target stand](https://github.com/JNU-SHARK/target-rack-system-esp) | code | ESP firmware in C that gives a practice target stand a Wi-Fi hotspot, a simple web control page and a link to the host computer. Written only for this target system, so using it elsewhere means porting it. | SHARK (Jiangnan University, Xiake Bay Campus) | [Main target stand repo](https://github.com/TheNotoBarth/target-rack-system) |

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [SharkEncoder: 20 mm 14-bit CAN magnetic encoder for custom controllers](https://bbs.robomaster.com/article/1883346) | electronics | EasyEDA project and Makefile-built firmware for an STM32F042G6 plus MA732 encoder. Reports angle and speed over 1 Mbps CAN, can be daisy-chained, and has an RGB status LED. Firmware faults after 400 ms above about 240 RPM, so it suits slow joints. | SHARK (Jiangnan University, Xiake Bay Campus) · 2026 · CC BY-NC-SA 4.0 (post) | [Firmware on GitHub](https://github.com/JNU-SHARK/SHARK-Encoder) · [PCB project (epro2)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/a45971ac09a04bdaac824608d27f10921775624992668/SharkEncoder.epro2) · [Demo video](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/2213c05066794e67b2aca390d992b3581775625163879/Video_1775562785042_196_20260408_13122212.mp4) |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [SharkClient: custom operator client in Rust, Tauri 2 and Vue 3](https://github.com/JNU-SHARK/SharkClient) | code | Operator client v1.0.0 from SHARK (Jiangnan University) for Windows and Linux: UDP H.265 video, MQTT/protobuf referee data, editable XML HUD. Optional Python AI server detects armor and robots. | SHARK (Jiangnan University, Xiake Bay Campus) · 2026 · GPL-3.0 | [Repo notes](../../notes/repos/jnu-shark-sharkclient.md) · [AI detection server source and models (zip)](https://github.com/JNU-SHARK/SharkClient/blob/main/SharkVisionLiteServer-open-source-v1.0.0-20260519.zip) · [MQTT protocol definition (messages.proto)](https://github.com/JNU-SHARK/SharkClient/blob/main/UDP-MQTT%20Server/proto/messages.proto) · [HUD, map and robot config resources](https://github.com/JNU-SHARK/SharkClient/tree/main/resources) · [Design notes (UDP low latency)](https://github.com/JNU-SHARK/SharkClient/tree/main/docs) · [Forum post](https://bbs.robomaster.com/article/1882895) |
| [SharkClient: custom competition client in Electron and Vue 3](https://github.com/JNU-SHARK/SharkClientVue) | tool | Desktop client with live video, UDP and MQTT data, crosshair presets, barrel heat and a CAN load calculator. Overlays robots and armor found by a Python detection server kept in a separate project. The team also has a Rust rewrite. | SHARK (Jiangnan University, Xiake Bay Campus) · 2026 · MIT | [Repo notes](../../notes/repos/jnu-shark-sharkclientvue.md) · [Repo notes: SharkClient](../../notes/repos/jnu-shark-sharkclient.md) · [Repo notes: SharkDataSever](../../notes/repos/jnu-shark-sharkdatasever.md) · [SharkClient (Rust rewrite)](https://github.com/JNU-SHARK/SharkClient) · [SharkDataSever (MQTT and UDP test server)](https://github.com/JNU-SHARK/SharkDataSever) · [Detection quick start](https://github.com/JNU-SHARK/SharkClientVue/blob/vue/docs/QUICKSTART.md) · [Detection integration guide](https://github.com/JNU-SHARK/SharkClientVue/blob/vue/docs/DETECTION_INTEGRATION.md) |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [RM2026 radar station fusing radio decoding and camera vision](https://bbs.robomaster.com/article/1938353) | code | ROS 2 radar code using ANTSDR E310 radios and a Hikvision camera. Decodes the official enemy-info broadcast under jamming; falls back to vision if radio drops. Has web dashboard, lab transmitter and 56-page technical document. | SHARK (Jiangnan University, Xiake Bay Campus) · 2026 · MIT | [**English PDF**: Jiangnan University SHARK Radio Radar Technical Report...](../../translations/vision/radar/jnu-shark-radio-radar-2026/jnu-shark-radio-radar-2026.pdf) · [Repo notes: shark-radar-radio](../../notes/repos/jnu-shark-shark-radar-radio.md) · [Repo notes: shark-radar-vision](../../notes/repos/jnu-shark-shark-radar-vision.md) · [GitHub: full system](https://github.com/JNU-SHARK/shark-radar-system) · [GitHub: radio subsystem](https://github.com/JNU-SHARK/shark-radar-radio) · [GitHub: vision subsystem](https://github.com/JNU-SHARK/shark-radar-vision) |
| ⭐ [RM2026 radar station radio report: 2-GFSK receiver from RF front end to referee system](https://github.com/JNU-SHARK/shark-radar-system/blob/main/docs/tech-report/SHARK-RM2026-Radio-Radar-Report.pdf) | report | 57 pages on receiving the 2026 radar broadcast: 2-GFSK demodulation, coping with a 50 dB stronger jammer, why AGC must be off, key recovery from repeated frames, fusion with vision, and a web diagnostics panel. Logs mistakes too. | SHARK (Jiangnan University, Xiake Bay Campus) · 2026 · MIT | [**English PDF**: Jiangnan University SHARK Radio Radar Technical Report...](../../translations/vision/radar/jnu-shark-radio-radar-2026/jnu-shark-radio-radar-2026.pdf) · [Report PDF](https://raw.githubusercontent.com/JNU-SHARK/shark-radar-system/main/docs/tech-report/SHARK-RM2026-Radio-Radar-Report.pdf) |
| [SHARK radar station radio receiver for RM2026 (ROS 2 and GNU Radio)](https://github.com/JNU-SHARK/shark-radar-radio) | code | Demodulates the enemy base's broadcasts (position, HP, ammo, buffs, jamming key) with an AD9361 SDR, fuses them with vision radar and reports to the referee system. Has web dashboard, IQ replay, lab transmitter and antenna advice. | SHARK (Jiangnan University, Xiake Bay Campus) · 2026 · MIT | [**English PDF**: Jiangnan University SHARK Radio Radar Technical Report...](../../translations/vision/radar/jnu-shark-radio-radar-2026/jnu-shark-radio-radar-2026.pdf) · [Repo notes](../../notes/repos/jnu-shark-shark-radar-radio.md) · [Parent project: shark-radar-system](https://github.com/JNU-SHARK/shark-radar-system) |
| [SHARK RM2026 radar station vision with batched armor detection](https://github.com/JNU-SHARK/shark-radar-vision) | code | Python radar vision for one 4024x3036 Hikrobot camera. YOLOv5 car and armor models on TensorRT, two-height affine map projection, identity hold, blind-zone prediction, Qt launcher and recording. | SHARK (Jiangnan University, Xiake Bay Campus) · 2026 · MIT | [**English PDF**: Jiangnan University SHARK Radio Radar Technical Report...](../../translations/vision/radar/jnu-shark-radio-radar-2026/jnu-shark-radio-radar-2026.pdf) · [Repo notes](../../notes/repos/jnu-shark-shark-radar-vision.md) · [Full radar system (parent repo)](https://github.com/JNU-SHARK/shark-radar-system) |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Godot simulator for testing auto-aim code (JNU-SHARK version)](https://github.com/JNU-SHARK/simulate_aim) | tool | Runs an external auto-aim program against simulated armor, outpost and power rune targets over shared memory on Ubuntu. Includes build and launch scripts, a connection panel and shot plots. Based on rm_aim_sim; bring your own auto-aim. | SHARK (Jiangnan University, Xiake Bay Campus) | [Repo notes: rm_aim_sim](../../notes/repos/dengzhihang520-rm-aim-sim.md) · [Code tour: rm_aim_sim](../../notes/code-tours/dengzhihang520-rm-aim-sim.md) · [Upstream rm_aim_sim](https://github.com/dengzhihang520/rm_aim_sim) |

## Strategy and gameplay

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RMUC 2026 regional sign-up and qualification odds dashboard](https://github.com/JNU-SHARK/RMUC2026-Registration-Dashboard) | tool | Unofficial Python tools and web dashboard that assign 96 teams to three regions, score team strength and run Monte Carlo Swiss rounds on the 2025 format to estimate odds. Includes CSVs. Data stops at 13 April 2026. | SHARK (Jiangnan University, Xiake Bay Campus) · 2026 · CC BY-NC-SA 4.0 (post) | [Live dashboard](https://jnu-shark.github.io/RMUC2026-Registration-Dashboard/) · [Forum post](https://bbs.robomaster.com/article/1883407) |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [SHARK vision group rookie training and assessment tasks](https://github.com/sunrise-sky/shark-vision-rookie) | course | Four graded tasks for new vision members: CIFAR-10 CNN in PyTorch, ROS 2 nodes that track a blue circle, robot detection in video, and A* navigation. Adds a study path, Ubuntu 22.04 / ROS 2 Humble setup and submission rules. | SHARK (Jiangnan University, Xiake Bay Campus) | [Task overview](https://github.com/sunrise-sky/shark-vision-rookie/blob/main/task/README.md) · [Learning resources and study path](https://github.com/sunrise-sky/shark-vision-rookie/blob/main/LEARNING_RESOURCES.md) · [Environment setup](https://github.com/sunrise-sky/shark-vision-rookie/blob/main/ENV_SETUP.md) · [Auto-aim task](https://github.com/sunrise-sky/shark-vision-rookie/blob/main/task/Aiming/README.md) · [Navigation task](https://github.com/sunrise-sky/shark-vision-rookie/blob/main/task/Navigation/README.md) · [GitHub](https://github.com/Gu-Yingying/my-git-test) |

## Events and results

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RMUC 2026 qualification simulator and team strength dashboard](https://jnu-shark.github.io/RMUC2026-Registration-Dashboard/) | tool | Browser dashboard with Swiss-round simulation, regional strength, team rankings and region-choice advice for RMUC 2026, with CSV and JSON data files. Shows the last generated snapshot. | SHARK (Jiangnan University, Xiake Bay Campus) · 2026 |  |

## Software tools

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Serial telemetry monitor and recorder for auto-aim tuning (rm_serial_monitor)](https://github.com/JNU-SHARK/serial_vision) | tool | Python tool forwards raw serial frames (SP protocol) from a Jetson over UDP to a Windows plotting GUI. Records and decodes .bin logs, shows EKF data, and analyzes tracking error, step response and delay. Demo mode needs no robot. | SHARK (Jiangnan University, Xiake Bay Campus) | [Repo notes](../../notes/repos/jnu-shark-serial-vision.md) · [Protocol notes](https://github.com/JNU-SHARK/serial_vision/blob/main/docs/protocol.md) · [Installation guide](https://github.com/JNU-SHARK/serial_vision/blob/main/docs/installation.md) · [Usage guide](https://github.com/JNU-SHARK/serial_vision/blob/main/docs/usage.md) |

## Community

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Jiangnan University SHARK robotics club on GitHub](https://github.com/JNU-SHARK) | code | 15 repos. SharkDataSever simulates the MQTT and UDP data a custom client receives, and SharkClient is a custom client rewritten in Rust with a Vue front end. Three more repos cover radar deployment, radio and vision. | SHARK (Jiangnan University, Xiake Bay Campus) · 2026 | [**English PDF**: Jiangnan University SHARK Radio Radar Technical Report...](../../translations/vision/radar/jnu-shark-radio-radar-2026/jnu-shark-radio-radar-2026.pdf) · [Repo notes: SharkDataSever](../../notes/repos/jnu-shark-sharkdatasever.md) · [Repo notes: SharkClient](../../notes/repos/jnu-shark-sharkclient.md) · [Repo notes: shark-radar-radio](../../notes/repos/jnu-shark-shark-radar-radio.md) · [SharkDataSever test server](https://github.com/JNU-SHARK/SharkDataSever) · [SharkClient custom client](https://github.com/JNU-SHARK/SharkClient) · [Radar system](https://github.com/JNU-SHARK/shark-radar-system) · [Radar radio](https://github.com/JNU-SHARK/shark-radar-radio) · [Radar vision](https://github.com/JNU-SHARK/shark-radar-vision) |
