<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Sixuan (Institute of Disaster Prevention)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 6 links · China

## Rules and official documents

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Referee system setup notes for a 2025 league practice server](https://kekkj123.github.io/posts/referee-system-using-tutorial/) | article | Walkthrough of the minimum robot wiring, referee server setup with two network adapters and no router, and activation of the VT02 and VT12 video link modules in RoboMaster Tool 2. Notes the errors met along the way. | Sixuan (Institute of Disaster Prevention) · 2025 | [Forum post](https://bbs.robomaster.com/article/555706) |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Software-only chassis power limiter based on referee buffer energy](https://bbs.robomaster.com/article/9068) | code | Code that scales wheel motor currents by referee buffer energy, so no power board is needed. Run the limiter at 100 Hz after the chassis task. With a 1380 J supercapacitor, a level 1 infantry ran 50 s at an 80 W software limit. Lists QQ group 656956614. | Sixuan (Institute of Disaster Prevention) · 2022 | [chassis_control (RAR)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202209/02/172129lsiiahjszozjfxhv.rar/chassis_control.rar) |
| [Referee system custom UI code from the 2021 season](https://bbs.robomaster.com/wiki/4574/9334) | code | Operator UI drawing code on the STM32 Standard Peripheral Library; you must add DMA sending yourself. The author said in 2023 that the protocol was mostly unchanged, but a robot can now send UI only to its own operator. | Sixuan (Institute of Disaster Prevention) · 2021 | [2021 season UI code (7z)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202305/20/164131fwaz8agzggefbezi.attach/21赛季UI.7z) |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Auto-start and auto-restart for a vision program on Ubuntu 20.04](https://kekkj123.github.io/posts/terminal-auto-start/) | article | Shell scripts and gnome-session settings that launch the aiming program at boot in a terminal and restart it if it stops. The FAQ covers missing OpenCV libraries and serial port permission errors on an Intel NUC. | Sixuan (Institute of Disaster Prevention) · 2025 | [Building OpenVINO 2021.4 and older versions](https://kekkj123.github.io/posts/OpenVINO-installation-guide/) |
| [SiXuan team RM2022 armor auto-aim code](https://github.com/Derkai52/RM2022-Vision) | code | C++ armor auto-aim with neural-network detection, motion prediction, pitch compensation and a custom serial protocol. Tested on an Intel NUC 11 i7 with a Hikvision camera; about 10 ms inference. Setup guide in Chinese. | Sixuan (Institute of Disaster Prevention) · 2022 |  |

## Strategy and gameplay

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [User manual for the SimulatorX practice simulator (2024 league)](https://kekkj123.github.io/posts/SimulatorX-user-manual/) | manual | Beginner manual for SimulatorX 2024UL 2.0.4.0, the match simulator from South China University of Technology. Covers download, unpacking, the start screen, solo practice mode and creating or joining online rooms. | Sixuan (Institute of Disaster Prevention) · 2024 |  |
