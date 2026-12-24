<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# PFA (Xiamen University of Technology)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 14 links · China

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RM2024 five-axis custom controller for the engineer robot](https://bbs.robomaster.com/article/437773) | CAD | Operator-side controller with X-Y sliding plus yaw, roll and pitch. M2006 motors on belts report stage position, the grip carries a gyro and four buttons, and an LCD shows live values. Package has design notes, CAD and software. | PFA (Xiamen University of Technology) · 2024 | [Baidu Pan (code nzuu)](https://pan.baidu.com/s/17QHzYtHcA6hxNhYvy0DkZw?pwd=nzuu) · Baidu account needed |
| [Practice power rune controller firmware for DJI A and C boards](https://gitee.com/XMUT-PFA/energy-machine-controller) | code | Four STM32 projects for a practice rune: large and small rune lights on the DJI A board, motor control on the C board, and a light test program. Code only, no README; the repo summary says which folder is which. | PFA (Xiamen University of Technology) |  |

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [PFA 2021 supercapacitor board: hardware, shell and firmware](https://gitee.com/XMUT-PFA/capacitance) | electronics | Final 2021 version of a relay-switched supercap board. The fun_fix branch holds STM32F1 firmware and a code walkthrough; the master branch holds the PCB project folder and a SolidWorks/STEP shell. An older design. | PFA (Xiamen University of Technology) · 2021 | [Hardware and shell branch](https://gitee.com/XMUT-PFA/capacitance/tree/master) |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [PFA wheel-legged robot course: derivation, Webots and STM32](https://gitee.com/XMUT-PFA/wheel_leg_-x) | course | Six-step path from a balance car to a two-legged robot, with linked code repos: inverted pendulum, linkage leg, six-state model, single leg, both legs, then STM32. Uses MATLAB, Webots 2025a, Keil and DM8009P joint motors. | PFA (Xiamen University of Technology) · 2025 | [Step 1 balance car (Webots)](https://gitee.com/zhang-yuexuan/balance_car) · [Step 2 LQR wheel-leg simulation](https://gitee.com/zhang-yuexuan/wheel_leg_-lqr) · [Step 3 six-state balance car](https://gitee.com/zhang-yuexuan/balance2_car) · [Steps 4-5 single and double leg](https://gitee.com/zhang-yuexuan/wheel_leg_v2) · [Step 6 STM32 code](https://gitee.com/zhang-yuexuan/wheel_leg_-lqr_mcu) |
| [PFA 2026 parallel-leg balancing infantry chassis firmware](https://gitee.com/XMUT-PFA/balance_chassis) | code | STM32F407 code for a parallel-leg balancing infantry, built on Hunan University's basic_framework. The repo also holds a MATLAB zip and an Ozone data log. README covers only the framework, not this robot. | PFA (Xiamen University of Technology) · 2026 · MIT |  |
| [RM2026 hero lob-shot camera link and native viewer client](https://bbs.robomaster.com/article/1884164) | code | Ubuntu client plus robot-side code that sends a camera view over the video link for hero lob shots. Images are packed into 300-byte blocks, based on the Great Lakes code. Has markable aiming lines, exposure and gain sliders, and IP setup steps. | PFA (Xiamen University of Technology) · 2026 · CC BY-NC-SA 4.0 | [Custom client (GitHub)](https://github.com/dkjsiogu/rm-native-viewer.git) · [Robot-side camera code (GitHub)](https://github.com/dkjsiogu/minimal_hik_gimbal_bridge.git) |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [PFA RM2026 radar station: robot detection and laser drone countermeasure code](https://bbs.robomaster.com/article/1884254) | code | Two repos: robot recognition, and a drone countermeasure tracker with simulation. The tracker uses a telephoto camera, spiral-scan reacquisition and laser boresight calibration. Once tuned, it countered drones one to two times per game. | PFA (Xiamen University of Technology) · 2026 · CC BY-NC-SA 4.0 | [Recognition code (GitHub)](https://github.com/zZ-strawberry/PFA_radar-2026.git) · [GitHub](https://github.com/zZ-strawberry/radar-sim.git) |
| ⭐ [PFA 2025 single-camera radar station with trained models](https://github.com/Y-Tomorrow/PFA_radar-2025) | code | Python radar station using one Hikrobot or USB camera. Includes car and armor models (ONNX, PT), 2025 map, blind-spot prediction, optional Kalman filter, referee serial link and two PDFs on the design. RTX 3060 or better advised. | PFA (Xiamen University of Technology) · 2025 · GPL-2.0 | [Code tour](../../notes/code-tours/y-tomorrow-pfa-radar-2025.md) · [Radar design talk (Bilibili)](https://www.bilibili.com/video/BV1jD421g7ab/) · [Bilibili](https://www.bilibili.com/video/BV1uJ4m137uh/) · [Forum post](https://bbs.robomaster.com/article/715022) · [PDF](https://github.com/Y-Tomorrow/PFA_radar-2025/blob/main/%E5%8E%A6%E9%97%A8%E7%90%86%E5%B7%A5%E5%AD%A6%E9%99%A2-%E5%BC%A0%E5%87%AF%E7%91%9C-%E9%9B%B7%E8%BE%BE%E7%AE%97%E6%B3%95%E8%AF%A6%E8%A7%A3.pdf) · [PDF 2](https://github.com/Y-Tomorrow/PFA_radar-2025/blob/main/%E5%8E%A6%E9%97%A8%E7%90%86%E5%B7%A5%E5%AD%A6%E9%99%A2%E9%9B%B7%E8%BE%BE%E3%80%81%E5%B7%A5%E7%A8%8B%E8%A7%86%E8%A7%89%E9%9D%92%E5%B7%A5%E4%BC%9A%E5%88%86%E4%BA%AB.pdf) |
| [PFA 2024 single-camera radar station: code, models and talk](https://bbs.robomaster.com/article/43538) | code | Locates robots with one USB or Hikvision camera and YOLOv5, no LiDAR. Has robot and armor models, blind-spot prediction, double-vulnerability trigger, referee link, PDF notes and a 12-minute talk. RTX 3060 advised. | PFA (Xiamen University of Technology) · 2024 · GPL-2.0 | [**English PDF**](../../translations/vision/radar/xmut-pfa-radar-engineer-vision-talk/xmut-pfa-radar-engineer-vision-talk.pdf) · [**English PDF** 2](../../translations/vision/radar/xmut-pfa-single-camera-radar/xmut-pfa-single-camera-radar.pdf) · [GitHub: pfa_vision_radar](https://github.com/CarryzhangZKY/pfa_vision_radar) · [Gitee: pfa_vision_radar](https://gitee.com/Carryzhangzky/pfa_vision_radar) · [PDF](https://github.com/CarryzhangZKY/pfa_vision_radar/blob/master/%E5%8E%A6%E9%97%A8%E7%90%86%E5%B7%A5%E5%AD%A6%E9%99%A2-%E5%BC%A0%E5%87%AF%E7%91%9C-%E9%9B%B7%E8%BE%BE%E7%AE%97%E6%B3%95%E8%AF%A6%E8%A7%A3.pdf) · [Video: radar development overview](https://www.bilibili.com/video/BV1jD421g7ab/) · [Bilibili](https://www.bilibili.com/video/BV1uJ4m137uh/) |
| [PFA single-camera radar station with robot and armor models](https://github.com/CarryzhangZKY/pfa_vision_radar) | code | Python radar station needing one camera and no LiDAR. Includes YOLOv5-based robot and armor ONNX models, manual calibration tool, blind-spot prediction, referee serial link and an algorithm PDF. Supports Hikrobot and USB cameras. | PFA (Xiamen University of Technology) · 2024 · GPL-2.0 | [**English PDF**](../../translations/vision/radar/xmut-pfa-radar-engineer-vision-talk/xmut-pfa-radar-engineer-vision-talk.pdf) · [**English PDF** 2](../../translations/vision/radar/xmut-pfa-single-camera-radar/xmut-pfa-single-camera-radar.pdf) · [PDF](https://github.com/CarryzhangZKY/pfa_vision_radar/blob/master/%E5%8E%A6%E9%97%A8%E7%90%86%E5%B7%A5%E5%AD%A6%E9%99%A2-%E5%BC%A0%E5%87%AF%E7%91%9C-%E9%9B%B7%E8%BE%BE%E7%AE%97%E6%B3%95%E8%AF%A6%E8%A7%A3.pdf) · [PDF 2](https://github.com/CarryzhangZKY/pfa_vision_radar/blob/master/%E5%8E%A6%E9%97%A8%E7%90%86%E5%B7%A5%E5%AD%A6%E9%99%A2%E9%9B%B7%E8%BE%BE%E3%80%81%E5%B7%A5%E7%A8%8B%E8%A7%86%E8%A7%89%E9%9D%92%E5%B7%A5%E4%BC%9A%E5%88%86%E4%BA%AB.pdf) · [Radar development overview (video)](https://www.bilibili.com/video/BV1jD421g7ab/) · [Bilibili](https://www.bilibili.com/video/BV1uJ4m137uh/) |

## Learning paths

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [PFA embedded control training, episode 1: basic concepts](https://www.bilibili.com/video/BV1BEtozyENM) | video | 10 min first episode from the team's embedded control group, covering general background knowledge. Published August 2025. No topic list or files are given. | PFA (Xiamen University of Technology) |  |

## Teams

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [XMUT PFA Gitee: 2026 balancing infantry, sentry and hero firmware](https://gitee.com/XMUT-PFA) | code | 32 public repos from the control group, mostly C. Featured: 2026 parallel-leg balancing infantry, swerve infantry, sentry and hero code, a target vehicle, and McuLiveWatch, a debugging aid for Arm MCUs. | PFA (Xiamen University of Technology) |  |
| [XMUT PFA channel: radar station demo, engineer auto-aim and C lessons](https://space.bilibili.com/1206555737) | community | Official channel. Shows the open-source single-camera radar station (Gitee link in the video), a custom controller, engineer auto-aim and a rotating armor target. A 2025 summer playlist of four videos teaches control basics and C. | PFA (Xiamen University of Technology) | [Radar station demo](https://www.bilibili.com/video/BV1uJ4m137uh) · [Radar code (Gitee)](https://gitee.com/Carryzhangzky/pfa_vision_radar/) · [Control lesson 1](https://www.bilibili.com/video/BV1BEtozyENM) · [Control lesson playlist](https://space.bilibili.com/1206555737/channel/collectiondetail?sid=6081603) · [Rotating armor target](https://www.bilibili.com/video/BV14Q4y1A7Ms) · [2024 custom controller](https://www.bilibili.com/video/BV1J8411r717) |

## Software tools

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [MCU Live Watch Studio: live variable viewer for Cortex-M](https://gitee.com/XMUT-PFA/mcu-live-watch) | tool | PyQt6 app that finds variables from the ELF file and plots or edits them while the MCU runs, with no firmware changes. Works through J-Link, ST-Link or DAPLink, flashes firmware, exports CSV and restores the workspace. | PFA (Xiamen University of Technology) |  |
