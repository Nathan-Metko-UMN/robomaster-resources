<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# MechNittany (Pennsylvania State University)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 11 links · USA

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [DJI Development Board Type C manuals in English, schematics and STEP model](https://github.com/PennState-RoboX/DJI-Development-Board-C-Examples-) `EN` | manual | DJI's 21-page English user manual, a three-language quick start guide, schematics and a STEP mounting model, plus the 296-page Chinese software tutorial. The Code Examples folder is a dead link, so take the code from DJI's own repo. | MechNittany (Pennsylvania State University) | [English notes: DJI RoboMaster Development Board Type C: Embedded Software...](../../notes/pdfs/embedded/dji-robomaster-development-board-type-c-embedded-software-tutorial-v1-2.md) · [Repo notes: Development-Board-C-Examples](../../notes/repos/robomaster-development-board-c-examples.md) · [Code tour: Development-Board-C-Examples](../../notes/code-tours/robomaster-development-board-c-examples.md) · [C board user manual (English PDF)](https://github.com/PennState-RoboX/DJI-Development-Board-C-Examples-/blob/main/DB-C%20doc_eng/RoboMaster%20Development%20Board%20Type%20C%20User%20Manual.pdf) · [Quick start guide (English, Chinese, Japanese PDF)](https://github.com/PennState-RoboX/DJI-Development-Board-C-Examples-/blob/main/DB-C%20doc_eng/RoboMaster%20Development%20Board%20Type%20C%20User%20Guide.pdf) · [C board schematic (PDF)](https://github.com/PennState-RoboX/DJI-Development-Board-C-Examples-/blob/main/DB-C%20doc_eng/RoboMaster%20Development%20Board%20Type%20C%20Schematic%20Diagram%20%26%20Symbol%20Diagram/RoBoMaster%20Development%20Board%20Type%20C%20Schematic%20Diagram.pdf) · [Mounting model (STEP) (STP)](https://github.com/PennState-RoboX/DJI-Development-Board-C-Examples-/blob/main/DB-C%20doc_eng/mounting_the_board_type_c_asm%28202001072134%29.stp) · [C board software tutorial (Chinese PDF)](https://github.com/PennState-RoboX/DJI-Development-Board-C-Examples-/blob/main/DB-C%20doc_cn/tutorial_cn.pdf) · [DJI's example code for the C board](https://github.com/RoboMaster/Development-Board-C-Examples) |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Penn State RoboX Standard (infantry) robot firmware, 2026](https://github.com/greenaandblue/Robox-Standard-2026) `EN` | code | Keil project for DJI Board C (STM32F407, FreeRTOS), based on DJI's standard_robot. Runs mecanum chassis, gimbal and shooter, with a serial link to the vision PC. Bug list says referee data is not read, so no power or heat limits. | MechNittany (Pennsylvania State University) · 2026 | [STM32 to mini-PC serial protocol](https://github.com/greenaandblue/Robox-Standard-2026/blob/main/comm/PROTOCOL.md) · [Build and flash guide](https://github.com/greenaandblue/Robox-Standard-2026/blob/main/docs/build.md) · [Known issues](https://github.com/greenaandblue/Robox-Standard-2026/blob/main/docs/known-issues.md) · [Original team repo](https://github.com/PennState-RoboX/Standard-Robot) |
| [Penn State RoboX Standard robot firmware (2023-24)](https://github.com/PennState-RoboX/Standard-Robot) `EN` | code | C firmware for a Standard (infantry) robot, with an STM32CubeMX project file and a Keil MDK project. Last pushed June 2024; the team's 2026 repo imported its history from here. No README and no stated license. | MechNittany (Pennsylvania State University) · 2024 | [Application code](https://github.com/PennState-RoboX/Standard-Robot/tree/main/application) · [CubeMX project file](https://github.com/PennState-RoboX/Standard-Robot/blob/main/standard_robot.ioc) |
| [Penn State RoboX primer on embedded control basics](https://github.com/PennState-RoboX/RobomasterControlHandbook) | article | Short Chinese notes for new members on the STM32F427 A board, PID, PWM, brushless motors, GPIO, DMA, interrupts and RTOS, UART, CAN and parity checks. Left unfinished in 2022: the I2C and code style sections are empty. | MechNittany (Pennsylvania State University) |  |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Penn State RoboX auto-aim in Python and OpenCV](https://github.com/PennState-RoboX/standard-cv) `EN` | code | Detects armor plates with OpenCV, predicts target motion and sends gimbal commands to a DJI C board over UART. Supports RealSense D435i, Hikvision MV-CS016-10UC and USB cameras, with debug and recording modes. | MechNittany (Pennsylvania State University) · MIT | [Code tour](../../notes/code-tours/pennstate-robox-standard-cv.md) · [Robox2025 version](https://github.com/PennState-RoboX/Robox2025) |
| [Penn State RoboX 2025 armor auto-aim in Python](https://github.com/PennState-RoboX/Robomaster2025-CV) `EN` | code | OpenCV armor plate detection, tracking and kinematic prediction with a Hikvision camera driver. Sends gimbal commands over UART to a DJI Type C board. Has debug, recording and video playback modes; README is unfinished. | MechNittany (Pennsylvania State University) · 2025 · MIT |  |
| [Penn State RoboX 2022 auto-aim in Python](https://github.com/PennState-RoboX/Robomaster2022-CV) `EN` | code | OpenCV armor plate detection, tracking and motion prediction that sends gimbal commands to an STM32 board over UART. Uses a Hikvision camera on Arm64 Ubuntu 20.04. Has debug, recording and video replay modes. Repo is archived. | MechNittany (Pennsylvania State University) · 2022 · MIT | [Repo notes](../../notes/repos/pennstate-robox-robomaster2022-cv.md) |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Penn State embedded training pack with DJI board and motor manuals](https://github.com/PennState-RoboX/Embedded_System_Training) `EN` | course | Fall 2022 week-by-week plan (GPIO, remote data, IMU, attitude, CAN motors) with training PDFs, plus a folder of manuals and schematics for DJI A, B and C boards, GM6020, M3508/C620 and STM32 chips. C board manuals are in Chinese. | MechNittany (Pennsylvania State University) · 2023 |  |
| ⭐ [Publicity advice for a new overseas team, using Penn State as the example](https://bbs.robomaster.com/article/5294) | article | How a new US club can get known on campus: regular Facebook posts, the involvement fair, student center tables, robot demos, and emails to professors and groups such as IEEE. Suggests splitting media work among small groups. | MechNittany (Pennsylvania State University) · 2019 |  |

## Teams

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Penn State RoboX (now MechNittany) team site](https://sites.psu.edu/robox/) `EN` | website | Older site of the Penn State team, set up in fall 2017. The About page tells how ten students found an advisor, built robots and placed sixth among 14 international teams in Shenzhen in 2018. ARC links to it for MechNittany. | MechNittany (Pennsylvania State University) | [About us: how the team started](https://sites.psu.edu/robox/about-us-2/) · [Results 2018-2019](https://sites.psu.edu/robox/calendar_event/dji-robomaster-competition-2019/) |

## Community

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Penn State RoboX GitHub organization](https://github.com/PennState-RoboX) `EN` | code | Python armor auto-aim that talks to an STM32 over UART (2022 version with later updates, MIT), C firmware for standard and hero robots, embedded training material, and a control group handbook. | MechNittany (Pennsylvania State University) | [Repo notes: Robomaster2022-CV](../../notes/repos/pennstate-robox-robomaster2022-cv.md) · [Robomaster2022-CV](https://github.com/PennState-RoboX/Robomaster2022-CV) · [Robomaster2025-CV](https://github.com/PennState-RoboX/Robomaster2025-CV) · [Standard-Robot](https://github.com/PennState-RoboX/Standard-Robot) · [Hero-Robot](https://github.com/PennState-RoboX/Hero-Robot) · [Embedded training](https://github.com/PennState-RoboX/Embedded_System_Training) · [Older organization](https://github.com/PSU-Robo-X) |
