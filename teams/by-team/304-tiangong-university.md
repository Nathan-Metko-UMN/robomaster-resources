<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# 304 (Tiangong University)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 17 links · China

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Armor plate firmware for STM32F103 that flashes when hit](https://github.com/TGURM304/Armor) | code | Firmware for an armor plate that flashes when struck. A button on the back changes its color and ID. Runs on STM32F103C6T6 or C8T6, with a CubeMX project and CMake build. No PCB or CAD files. | 304 (Tiangong University) |  |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [PowerManager: chassis power control module and motor power models](https://bbs.robomaster.com/article/1882902) | code | Portable two-file power limiter with fitted M3508 and GM6020 power models, a Python fitting script, power allocation for swerve, omni and mecanum chassis, and a supercap interface. The team reports no over-power events at RMUL 2026. | 304 (Tiangong University) · 2026 · CC BY-NC-SA 4.0 | [PowerManager repo (team GitHub)](https://github.com/TGURM304/PowerManager) · [PowerManager repo (author GitHub)](https://github.com/mc3545dada/PowerManager) · [Demo video (Bilibili)](https://www.bilibili.com/video/BV1u1QFBVELm) · [Model fitting script (Fitting.py)](https://github.com/TGURM304/PowerManager/blob/main/Fitting.py) · [GitHub](https://github.com/TGURM304/PowerManager/blob/main/power_manager.h) · [Older C-style version](https://github.com/TGURM304/PowerManager/tree/main/old_version) |
| [Tiangong University 2027 sentry firmware on the trobot framework](https://github.com/TGURM304/RM_Sentry_2027) | code | 2027 sentry firmware for STM32H723 on trobot, the successor to the team's H723 framework. CMake and Ninja build, OpenOCD flash target, board debugging guide (serial terminal, GDB, log export). Readme covers the framework, not sentry behavior. | 304 (Tiangong University) · 2027 | [trobot framework](https://github.com/lym12321/trobot) · [GitHub](https://github.com/lym12321/tr_comp_robomaster.git) |
| [RM2026 engineer robot firmware on RM_Framework_H723 (Tiangong University)](https://github.com/gyj0415/RM2026_Engineering_New) | code | STM32H723 firmware for a 2026 engineer robot on the DaMiao MC02 board, built on RM_Framework_H723 with FreeRTOS, a serial terminal and gyro calibration. Has a Matlab folder. The README covers only the base framework, not the robot's own code. | 304 (Tiangong University) · 2026 | [Repo notes](../../notes/repos/gyj0415-rm2026-engineering-new.md) · [GitHub](https://github.com/lym12321/trobot) |
| [Tiangong University 2026 sentry firmware (STM32H723)](https://github.com/TGURM304/RM_Sentry_2026_New) | code | 2026 sentry control firmware built on the team's RM_Framework_H723 (FreeRTOS, DM-MC02 board). The readme only covers the base framework, so sentry behavior has to be read from the APP folder. | 304 (Tiangong University) · 2026 | [Repo notes](../../notes/repos/tgurm304-rm-sentry-2026-new.md) |
| [Tiangong University 2025 engineer robot firmware (swerve, STM32H723)](https://github.com/TGURM304/RM2025_Robot_Engineering) | code | Firmware for a swerve-drive engineer on the Damiao MC02 board. C++ app layer over a C board layer with FreeRTOS, a CubeMX file, a serial terminal for gyro calibration, LED fault codes, and board and chip manuals in PDF. | 304 (Tiangong University) · 2025 | [English notes](../../notes/pdfs/electrical/damiao-dm-mc-board02-stm32h723-controller-board-manual-v1-0-2024.md) · [Repo notes](../../notes/repos/tgurm304-rm2025-robot-engineering.md) |
| [Tiangong University 2025 infantry firmware (DJI Type C board, STM32F407)](https://github.com/TGURM304/RM2025_Robot_Infantry) | code | Infantry firmware for the DJI Type C board, with separate gimbal and chassis builds, FreeRTOS, a CubeMX file and a serial terminal for gyro calibration. The readme warns that many features are untested. Repo is archived. | 304 (Tiangong University) · 2025 | [Repo notes](../../notes/repos/tgurm304-rm2025-robot-infantry.md) |
| [RM2026 Delta custom controller firmware (Tiangong University)](https://github.com/gyj0415/RM2026_Delta_Controller) | code | Firmware for a 2026 custom controller, built on the RM_Framework_H723 base (STM32H723, DaMiao MC02 board, FreeRTOS). Code and board manuals only, no CAD. The README describes the base framework, not the controller itself. | 304 (Tiangong University) · 2026 |  |
| [RM2026 wheel-legged robot firmware on STM32H723](https://github.com/TGURM304/RM26_WBR) | code | 2026 wheel-legged robot firmware built on the team's RM_Framework_H723 for the DM-MC02 board, plus a Matlab folder. The readme is the unchanged framework readme, so the leg control is not documented there. | 304 (Tiangong University) · 2026 |  |
| [STM32H723 robot firmware framework for the DM-MC02 board (2025 season)](https://github.com/TGURM304/RM_Framework_H723) | code | FreeRTOS framework split into C board support, device components and C++ app code; you fill in the gimbal and chassis apps. Has a serial terminal and IMU calibration. UART and CAN interfaces were reworked for 2026. Now superseded by trobot. | 304 (Tiangong University) · 2025 | [trobot (successor framework)](https://github.com/lym12321/trobot) |
| [TGURM304 firmware framework for the DJI Type C board (STM32F407)](https://github.com/TGURM304/RM_Framework_F407) | code | FreeRTOS framework with separate app, board support and component layers. Users mainly fill in app_gimbal and app_chassis. Has a serial terminal for gyro calibration and LED status codes. README warns many features are untested. | 304 (Tiangong University) · 2025 | [PDF](https://github.com/TGURM304/RM_Framework_F407/blob/HEAD/board_manual.pdf) · [PDF 2](https://github.com/TGURM304/RM_Framework_F407/blob/HEAD/chip_manual.pdf) |
| [2023 omni-wheel infantry gimbal firmware for the DJI C board](https://github.com/Alipay1/RM_304_2023_Standard_Gimbal) | code | Gimbal code in C with FreeRTOS that reuses the WangHongxi C-board INS example and DJI's C-board samples. Includes an AHRS PDF. Run CubeMX (6.8.1) code generation and a port-replacement script before building in Keil 5.38. | 304 (Tiangong University) · 2023 | [English notes](../../notes/pdfs/embedded/quaternion-ekf-attitude-estimation-on-the-c-board-harbin-engineering-u.md) · [English notes 2](../../notes/pdfs/embedded/dji-robomaster-development-board-type-c-embedded-software-tutorial-v1-2.md) · [Repo notes](../../notes/repos/wanghongxi2001-robomaster-c-board-ins-example.md) · [Code tour](../../notes/code-tours/wanghongxi2001-robomaster-c-board-ins-example.md) · [INS example it reuses](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example) · [DJI C board examples](https://github.com/RoboMaster/Development-Board-C-Examples) |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [TGU 304 auto-aim framework for RM2026 (based on Tongji sp_vision_25)](https://github.com/TGURM304/TGU_Vision_2026) | code | Builds on Tongji SuperPower's sp_vision_25 for RM2026 and later. Includes calibration, configs, IO, tasks, tests, start scripts and layout files for the power rune (buff) and MPC. The team's own README is only a few lines. | 304 (Tiangong University) · 2026 · MIT | [Upstream sp_vision_25](https://github.com/TongjiSuperPower/sp_vision_25) · [Upstream README copy](https://github.com/TGURM304/TGU_Vision_2026/blob/main/readme_spvision.md) |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Tiangong University 2027 sentry code: auto-aim, LiDAR odometry, motion control](https://github.com/TGURM304/TGU_Sentry_2027) | code | C++ workspace for the 2027 sentry's onboard computer, with folders for auto-aim, LiDAR-inertial odometry, a Mid-360 driver, motion control, robot state and host communication. Started December 2026; the readme has only a title. | 304 (Tiangong University) · 2027 |  |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Tiangong University team rules: lab safety, wiring standard, new-member schedule](https://bbs.robomaster.com/wiki/24969388/931709) | article | Working rules of the 304 team and the reasons for them: lab safety, cleaning rota, workstation and equipment use. Three PDFs attached: lab safety rules, hardware wiring standard and the plan for autumn recruits. | 304 (Tiangong University) · 2026 · CC BY-NC-ND 4.0 | [PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/403b3de8149b45c69c768cac27de15251764173264317/实验室安全与卫生条例.pdf) · [PDF 2](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/6bb6435aee53452fa707ebe890e14aa91764219740723/硬件布线规范文档.pdf) · [PDF 3](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/fda243f86c07446b85b5744d5cdf467d1764236815483/TGU304战队26赛季秋季招新后续安排.pdf) |

## Teams

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Tiangong University wins two events at the RMUL 2025 Shandong station](https://news.tiangong.edu.cn/2025/0410/c675a103396/page.htm) | article | Champions in both infantry 1V1 and the engineer challenge. Explains how the automation, electrical and aerospace students split up auto-aim, gimbal control, light body design and ballistic stability. | 304 (Tiangong University) · 2025 |  |

## Community

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Tiangong University 304 team on GitHub](https://github.com/TGURM304) | code | 30 repos, mostly firmware. Two 2025 frameworks target the H723 (DM-MC02 board, CLion, CubeMX, FreeRTOS) and the F407. Season code covers a 2026 wheel-legged robot, 2026 sentry and engineer, and a 2027 sentry. | 304 (Tiangong University) | [Framework for H723](https://github.com/TGURM304/RM_Framework_H723) · [Framework for F407](https://github.com/TGURM304/RM_Framework_F407) · [2026 wheel-legged robot](https://github.com/TGURM304/RM26_WBR) · [2027 sentry](https://github.com/TGURM304/RM_Sentry_2027) · [2026 engineer](https://github.com/TGURM304/RM2026_Engineering_New) |
