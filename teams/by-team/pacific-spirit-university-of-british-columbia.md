<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Pacific Spirit (University of British Columbia)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 16 links · Canada

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [RM2024 two-phase supercapacitor controller with firmware and design report](https://github.com/wele0612/PSP_supercapacitor) `EN` | electronics | STM32G474 firmware and a Chinese design and test report; the PCB project is on OSHWHUB. Multiphase four-switch buck-boost with CAN, tested on a robot, claimed 1200 W max (20 V, 60 A). Match the ADC reference in dcdc.h to the fitted REF3030 or REF3033. | Pacific Spirit (University of British Columbia) · 2024 · GPL-3.0; documents CC BY-SA | [**English PDF**](../../translations/electrical/supercapacitors/pacific-spirit-supercapacitor-2024/pacific-spirit-supercapacitor-2024.pdf) · [Repo notes](../../notes/repos/wele0612-psp-supercapacitor.md) · [Code tour](../../notes/code-tours/wele0612-psp-supercapacitor.md) · [Technical report, 21 pages, Chinese (PDF)](https://github.com/wele0612/PSP_supercapacitor/blob/master/%E3%80%90RM2024%E3%80%91%E8%B6%85%E7%BA%A7%E7%94%B5%E5%AE%B9%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%E3%80%90Pacific_Spirit%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A%E3%80%91.pdf) · [Schematic and PCB project (OSHWHUB)](https://oshwhub.com/ltyxh/psp-zhan-dui-duo-xiang-chao-dian) · [Forum post by the author](https://bbs.robomaster.com/article/21138) · [English thread on ARC Forums, author replies there](https://forums.arc-robotics.org/t/open-source-ubc-supercapacitor-system-hardware-software/285) · [Demo video (Bilibili)](https://www.bilibili.com/video/BV1VtHreHE9r) · [CAN message format (header file)](https://github.com/wele0612/PSP_supercapacitor/blob/master/USER/Inc/cap_canmsg_protocal.h) |
| ⭐ [Pacific Spirit STM32H723 control board and power distribution board](https://oshwhub.com/ltyxh/project_tvhsotln) | electronics | EasyEDA project for a quick-swap H723 core board on a carrier you adapt per robot, plus a passive power board. ICM42688P IMU, 3 CAN FD, RS485 (untested), DR16 port. About 220 RMB per core board. | Pacific Spirit (University of British Columbia) · 2026 · CC BY-SA 4.0 | [Code tour: RM25_firmware](../../notes/code-tours/wele0612-rm25-firmware.md) · [Robot firmware (GitHub, no README)](https://github.com/wele0612/RM25_firmware) · [Forum post on the board](https://forums.arc-robotics.org/t/open-source-pacific-spirit-control-board-pcb-design/283) · [Forum post on the firmware](https://forums.arc-robotics.org/t/open-source-ubc-embedded-system-code-repository/284) · [UBC embedded code thread](https://forums.arc-robotics.org/t/open-source-ubc-embedded-system-code-repository/284/5) · [Forum post](https://bbs.robomaster.com/article/1942192) · [LCEDA project backup (epro2)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/fe8e6410d9384bd3859523aa5cce6d6f1787499485327/ProPrj_【RM26】易维护H7主控解决方案%20-%20五大湖_UBC_2026-08-23.epro2) |
| [Low-code supercapacitor board Model Ling with SC8802](https://oshwhub.com/ltyxh/rm-chao-ji-dian-rong-zhu-kong-model-ling-psp-zhan-dui) | electronics | Bidirectional four-switch buck-boost, 38x50 mm, under 25 RMB in parts. An SC8802 runs the power loop and a PWM signal sets the current limit, so little code is needed. The author marks it as flawed and points to the RM2024 board. | Pacific Spirit (University of British Columbia) · 2024 · GPL 3.0 | [Newer RM2024 version](https://oshwhub.com/ltyxh/psp-zhan-dui-duo-xiang-chao-dian) |
| [Split-board supercapacitor converter Model Yi with STM32G431](https://oshwhub.com/ltyxh/chao-dian-zhu-kong-model-yi) | electronics | Pacific Spirit's first four-switch buck-boost, 68x58 mm, with separate power and STM32G431 control boards. Two layers, 0603 parts and TO-252 MOSFETs make it easy to solder. The author marks it as flawed and superseded. | Pacific Spirit (University of British Columbia) · 2024 · GPL 3.0 | [Newer RM2024 version](https://oshwhub.com/ltyxh/psp-zhan-dui-duo-xiang-chao-dian) |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [UBC robot firmware for STM32H7: hero, balancing infantry, omni infantry, sentry](https://github.com/wele0612/RM25_firmware) `EN` | code | C firmware for STM32H723/733 with an ICM42688P IMU, covering four robot types from the team that won ARCC 2026. Includes wheel-legged LQR parameter sheets. The README is empty; see the forum post for an introduction. | Pacific Spirit (University of British Columbia) · 2026 | [Code tour](../../notes/code-tours/wele0612-rm25-firmware.md) · [Forum introduction](https://forums.arc-robotics.org/t/open-source-ubc-embedded-system-code-repository/284) · [Matching control board thread](https://forums.arc-robotics.org/t/open-source-pacific-spirit-control-board-pcb-design/283) |
| [UBC robot firmware for hero, balancing infantry, omni infantry and sentry](https://forums.arc-robotics.org/t/open-source-ubc-embedded-system-code-repository/284) `EN` | code | Forum post linking UBC's GitHub firmware for four robot types. Runs on STM32H723/733 with an ICM42688P IMU, on UBC's own control board, which is also open source. The post has no build or setup guide. | Pacific Spirit (University of British Columbia) · 2025 | [Code tour: RM25_firmware](../../notes/code-tours/wele0612-rm25-firmware.md) · [GitHub: RM25_firmware](https://github.com/wele0612/RM25_firmware) · [Control board PCB thread](https://forums.arc-robotics.org/t/open-source-pacific-spirit-control-board-pcb-design/283) |
| [UBC 2020 infantry firmware for STM32](https://github.com/ubcrm/embed) `EN` | code | C code for a 2020 standard robot with separate FreeRTOS tasks for inertial navigation, chassis, gimbal, shooter and vision. A separate 2019 archive also holds power rune vision code in Python. Little documentation. | Pacific Spirit (University of British Columbia) · 2020 | [Repo notes](../../notes/repos/ubcrm-embed.md) · [2019 code archive](https://github.com/Rainerino/robomaster-core) · [Team GitHub](https://github.com/ubcrm) |
| [UBC RoboMaster standard infantry code, summer 2019 archive](https://github.com/Rainerino/robomaster-core) `EN` | code | Keil C firmware modified from DJI's official standard robot code, with gimbal position control and USART vision tracking. Also has a Python OpenCV power rune folder and an embedded test suite. Changelog runs to July 2019. | Pacific Spirit (University of British Columbia) · 2019 | [Infantry firmware with readme and changelog](https://github.com/Rainerino/robomaster-core/tree/master/archive/standard-infantry-20190114) · [Getting started guide (Google Docs)](https://docs.google.com/document/d/19cvIZilfux3r4_W7IBOViRhD_JSUb53r_CtSJ3eYy1E/edit?usp=sharing) · [Firmware documentation (Google Docs)](https://docs.google.com/document/d/125cNgk1NbFqwFEMUcOG53Q9k7h3AweMsF87ulM5lq9g/edit?usp=sharing) · [Embedded folder with test suite](https://github.com/Rainerino/robomaster-core/tree/master/embedded) · [Vision folder (power rune, Python)](https://github.com/Rainerino/robomaster-core/tree/master/vision) |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [UBC auto-aim pipeline in Python, 2020](https://github.com/ubcrm/autoaim) `EN` | code | Step-by-step pipeline in small modules: crop, mask, find light bars, pair them into armor panels, pick a target, predict and send coordinates. The README points to Slite guides on the panel classifier and Raspberry Pi setup. | Pacific Spirit (University of British Columbia) · 2020 | [Blender simulation scripts](https://github.com/ubcrm/sim) · login may be needed |
| [UBC classical OpenCV armor plate detector in Python](https://github.com/JoshMarangoni/RoboMasters-Armour-Detection) `EN` | code | Finds the armor center in still images by blur or saliency map, threshold, light-bar shape detection and pairing by slope and distance. README lists its limits: tilted or blocked light bars, bright backgrounds and long range. | Pacific Spirit (University of British Columbia) |  |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [2D simulator for the 2021 RoboMaster AI Challenge](https://github.com/ubcrm/sim-2d) `EN` | tool | Python and pygame model of the 2v2 match with barriers, bullets, HP, and buff and penalty zones that reshuffle every minute. Drive robots by keyboard or call step() from your own agent. The bundled AI agent is unfinished. | Pacific Spirit (University of British Columbia) · 2021 | [Earlier version with demo GIF](https://github.com/ubcrm/sim-2d-old) · [Game step code](https://github.com/ubcrm/sim-2d/blob/main/source/game.py) |
| [Blender scripts that render a simulated arena](https://github.com/ubcrm/sim) `EN` | code | Python scripts that build a Blender scene of the arena with randomized point or spot lights and render frames from the command line. README covers VS Code setup and the lighting functions. Last updated December 2020. | Pacific Spirit (University of British Columbia) |  |

## Teams

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Pacific Spirit (UBC RoboMaster) LinkedIn page](https://www.linkedin.com/company/pacific-spirit-ubc-robomaster) `EN` | community | New student-led team from Vancouver that designs, builds and programs robots for the ARC (RoboMaster) competition. A second LinkedIn page named UBC RoboMaster also exists. | Pacific Spirit (University of British Columbia) | [Second LinkedIn page (UBC RoboMaster)](https://ca.linkedin.com/company/ubcrobomaster) · login may be needed |

## Videos

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Bilibili channel of a former UBC Pacific Spirit captain](https://space.bilibili.com/24058407) | video | 46 videos, including RoboMaster robots, chassis and mechanisms, from a past captain of the University of British Columbia team. | Pacific Spirit (University of British Columbia) |  |

## Software tools

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [UBC live power, current and voltage plot in the browser](https://github.com/ubcrm/power-monitor) `EN` | tool | Web page plots power over a rolling 10 s window and shows current, voltage and peak power. A Node/Express server takes JSON samples by HTTP POST. The page calls a hard-coded Heroku URL, so edit it to run locally. No README. | Pacific Spirit (University of British Columbia) | [Node server source](https://github.com/ubcrm/power-monitor/blob/master/server.js) · [Web page source](https://github.com/ubcrm/power-monitor/blob/master/index.html) |

## Community

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [UBC RoboMaster GitHub organization](https://github.com/ubcrm) `EN` | code | Older repos from 2020 to 2022: a 2D simulator for the 2021 RoboMaster AI Challenge, a Python auto-aim with a panel classifier for Raspberry Pi, infantry firmware in C and a power monitor. Not active since December 2022. | Pacific Spirit (University of British Columbia) | [Repo notes: embed](../../notes/repos/ubcrm-embed.md) · [sim-2d (AI Challenge simulator)](https://github.com/ubcrm/sim-2d) · [autoaim](https://github.com/ubcrm/autoaim) · [embed (2020 infantry)](https://github.com/ubcrm/embed) · [power-monitor](https://github.com/ubcrm/power-monitor) |
