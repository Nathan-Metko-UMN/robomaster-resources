<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Forestry Wolves (Beijing Forestry University)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 18 links · China

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RM2022 all-electric engineer robot overview (Beijing Forestry University)](https://bbs.robomaster.com/article/9168) | video | Engineer robot with no pneumatics, driven by eleven 3508 motors and one servo. Its lift trades reach for extra height, and ore is held by a water-cooled centrifugal suction fan. Photos and a video only, no CAD. | Forestry Wolves (Beijing Forestry University) · 2022 | [Bilibili video](https://www.bilibili.com/video/BV1QV4y1u7Y8/?spm_id_from=333.999.0.0&vd_source=887acdef0f32cee9729647ed33eac99f) |

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Forestry Wolves first-generation supercapacitor board V1.1](https://github.com/BJFU-Forestry-Wolves/SuperCap) | electronics | EasyEDA Pro project (.epro) and a Word document for the team's first supercap board. Untested design: as of March 2026 the README says the board is not soldered, the control code is not written and the documentation is still in progress. | Forestry Wolves (Beijing Forestry University) · 2026 | [EasyEDA Pro project V1.1 (EPRO)](https://github.com/BJFU-Forestry-Wolves/SuperCap/blob/main/%E6%A3%AE%E6%9E%97%E7%8B%BC%E8%B6%85%E7%94%B5V1.1_2026-03-19.epro) · [Design document V1.1 (Word) (DOCX)](https://github.com/BJFU-Forestry-Wolves/SuperCap/blob/main/%E8%B6%85%E7%BA%A7%E7%94%B5%E5%AE%B9V1.1.docx) · [Design notes (Word) (DOCX)](https://raw.githubusercontent.com/BJFU-Forestry-Wolves/SuperCap/main/%E8%B6%85%E7%BA%A7%E7%94%B5%E5%AE%B9V1.1.docx) |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Forestry Wolves RM2026 sentry firmware for a swerve-drive chassis](https://github.com/BJFU-Forestry-Wolves/AGVSentinel) | code | STM32 HAL firmware in C with CubeMX and Keil project files. Notes document a 16-byte UART6 packet from the vision computer, with CRC8 and a user-defined payload. That link takes over the UART6 port the referee system used. | Forestry Wolves (Beijing Forestry University) · 2026 | [PC link protocol notes](https://github.com/BJFU-Forestry-Wolves/AGVSentinel/blob/HEAD/PC_COMM_README.md) |
| [BJFU Forestry Wolves 2025 hero robot firmware](https://github.com/BJFU-Forestry-Wolves/Hero-code) | code | Hero robot firmware for STM32F407 using STM32 HAL and FreeRTOS, with a CubeMX file and Keil MDK project. README covers building, flashing, folder layout and a FreeRTOS compatibility warning for the Keil V6 compiler. | Forestry Wolves (Beijing Forestry University) · 2025 | [Repo notes](../../notes/repos/bjfu-forestry-wolves-hero-code.md) |
| [BJFU hero robot competition firmware (Keil, FreeRTOS)](https://github.com/BJFU-Forestry-Wolves/Hero_Code_CV5) | code | C firmware the team runs on its hero in matches, with a CubeMX .ioc and Keil MDK project. Repo is labeled Compiler V5, but the readme says V6 and warns that V6 conflicts with FreeRTOS. Last push April 2026. | Forestry Wolves (Beijing Forestry University) |  |
| [BJFU omni-wheel infantry firmware with gimbal tuning notes](https://github.com/BJFU-Forestry-Wolves/DJ-Omni_Infantry) | code | C firmware (Keil, CubeMX, FreeRTOS) for an omni-wheel infantry on an STM32F407. Notes cover architecture, yaw and pitch tuning, live variable capture over SWD and serial, and known pitfalls. The handover guide is written for AI tools. | Forestry Wolves (Beijing Forestry University) | [Handover guide for AI coding assistants](https://github.com/BJFU-Forestry-Wolves/DJ-Omni_Infantry/blob/main/AI%E6%8E%A5%E6%89%8B%E6%8C%87%E5%8D%97.md) · [Code architecture](https://github.com/BJFU-Forestry-Wolves/DJ-Omni_Infantry/blob/main/%E4%BB%A3%E7%A0%81%E6%9E%B6%E6%9E%84%E8%AF%B4%E6%98%8E.md) · [Yaw tuning summary](https://github.com/BJFU-Forestry-Wolves/DJ-Omni_Infantry/blob/main/Yaw%E8%B0%83%E5%8F%82%E6%80%BB%E7%BB%93.md) · [Pitch tuning summary](https://github.com/BJFU-Forestry-Wolves/DJ-Omni_Infantry/blob/main/Pitch%E8%B0%83%E5%8F%82%E6%80%BB%E7%BB%93.md) |
| [Beijing Forestry University 2025 hero robot firmware (STM32F407)](https://github.com/Jees996/BJFU-Robomaster-Hero-2025) | code | Competition firmware for a hero robot on STM32F407 with HAL and FreeRTOS. Includes the Keil MDK project and CubeMX file. README covers building, flashing and common faults, and warns of FreeRTOS issues with Keil compiler 6. | Forestry Wolves (Beijing Forestry University) · 2025 | [Repo notes](../../notes/repos/jees996-bjfu-robomaster-hero-2025.md) |
| [BJFU embedded training examples: remote, encoder, PID, chassis, shooter](https://github.com/BJFU-Forestry-Wolves/Example) | code | Seven numbered C examples used for in-team teaching: remote, encoder, driver, PID, chassis, remote plus PID, and shooter PID. The readme has no explanation. | Forestry Wolves (Beijing Forestry University) |  |
| [BJFU mecanum infantry firmware (STM32, Keil, FreeRTOS)](https://github.com/BJFU-Forestry-Wolves/DJ-Mailun_Infantry) | code | C firmware for a mecanum-wheel infantry robot on FreeRTOS, with a CubeMX .ioc and Keil MDK project. Also has a Docs folder and Python scripts for calculating CRCs and verifying frames. Readme is one line. | Forestry Wolves (Beijing Forestry University) |  |
| [BJFU target car firmware (STM32, FreeRTOS)](https://github.com/BJFU-Forestry-Wolves/Target-car) | code | C firmware for a target car, with a CubeMX chassis .ioc, Keil MDK project and FreeRTOS. Code is layered into Algorithm, Application, Bsp, Driver and Modules folders. Almost no documentation. | Forestry Wolves (Beijing Forestry University) |  |
| [BJFU three-omni-wheel chassis template (STM32F407, VS Code, CMake)](https://github.com/BJFU-Forestry-Wolves/DJ-ThreeOni-Template) | code | STM32F407 three-omni-wheel code on VS Code, CMake and OpenOCD. Readme mentions wireless DAPLink flashing and VOFA plots but gives no steps. First used in an engineering innovation contest. Renaming the folder causes errors. | Forestry Wolves (Beijing Forestry University) |  |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [EX_MiracleVision: Beijing Forestry University 2027 vision system](https://github.com/prototype956/rm_vision_2027) | code | C++20 vision code, mid-redesign. Runs Shenzhen University's 0526 YOLO armor model on OpenVINO or TensorRT, with MindVision camera and calibration tools, rule-based fire control and Foxglove debug output. Weights are not in the repo. | Forestry Wolves (Beijing Forestry University) · 2027 · Apache-2.0 | [Repo notes](../../notes/repos/prototype956-rm-vision-2027.md) |
| [Vision handbook: Ubuntu, CUDA, ROS, cameras and LiDAR (Beijing Forestry University)](https://github.com/BJFU-Forestry-Wolves/BJFU-Vision-Group-from-Beginner-to-Master) | wiki | Long handbook: Ubuntu, WSL2 and SSH setup, OpenCV, ROS, CUDA, PyTorch and ONNX Runtime installs, mini PCs, industrial cameras, LiDAR, power wiring, and running a referee system server. ROS 2 lessons are still on the to-do list. | Forestry Wolves (Beijing Forestry University) · CC0-1.0 | [Online version](https://rmdoc.vaporr4s.eu.org/#/) |
| [EX_MiracleVision: BJFU 2026 vision system](https://github.com/prototype956/EX_MiracleVision) | code | C++ vision code with modules for armor, power rune (buff), angle solving, prediction, filtering, cameras and Foxglove output. README is one line; the docs folder has four notes on a deadlock fix, Foxglove parameters and gimbal yaw. | Forestry Wolves (Beijing Forestry University) · 2026 · Apache-2.0 | [Docs folder](https://github.com/prototype956/EX_MiracleVision/tree/main/docs) · [Reprojection quick test guide](https://github.com/prototype956/EX_MiracleVision/blob/main/QUICK_TEST_REPROJECTION.md) |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RM Vision RL: reinforcement learning for armor plate choice and fire timing](https://github.com/prototype956/rm_vision_rl) | code | Gym environments with static and spinning targets, plus MaskablePPO training that picks the plate and when to fire. Reuses the PnP, prediction, ballistics and TinyMPC code of rm_vision_2027. No model export or real-robot inference yet. | Forestry Wolves (Beijing Forestry University) · 2027 | [Repo notes](../../notes/repos/prototype956-rm-vision-rl.md) · [Repo notes: rm_vision_2027](../../notes/repos/prototype956-rm-vision-2027.md) · [Vision code it builds on (rm_vision_2027)](https://github.com/prototype956/rm_vision_2027) |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Beginner Git and GitHub guide from Beijing Forestry University's team](https://github.com/BJFU-Forestry-Wolves/easy-git-cn) | article | Command-line Git and GitHub tutorial written for the team's own member training. Provided as Markdown and PDF; the author suggests the PDF or a local copy because GitHub does not show the table of contents. | Forestry Wolves (Beijing Forestry University) |  |

## Videos

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Beijing Forestry University 2025 vision training: OpenCV to YOLO deployment](https://www.bilibili.com/video/BV12a6FYpE1w) | course | Eight recorded sessions: C++ review, Ubuntu and OpenCV setup, image processing, OpenCV, neural networks, YOLO architecture and deployment (90 min), hardware notes, and ROS control with TensorFlow setup. The YOLO talk has a gap. | Forestry Wolves (Beijing Forestry University) · 2025 | [Introduction to neural networks](https://www.bilibili.com/video/BV1eaBtYuESL) · [Introduction to OpenCV](https://www.bilibili.com/video/BV1JTU6Y3EPx) · [Image processing basics](https://www.bilibili.com/video/BV1gRmzYxEqz) |

## Community

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [BJFU Forestry Wolves team on GitHub](https://github.com/BJFU-Forestry-Wolves) | code | 14 repos, several for new members: a beginner-to-advanced vision group guide, a plain Git and GitHub guide, and C code for mecanum and omni infantry and a swerve sentry. A newer three-omni template uses VS Code and CMake. | Forestry Wolves (Beijing Forestry University) | [Vision group guide](https://github.com/BJFU-Forestry-Wolves/BJFU-Vision-Group-from-Beginner-to-Master) · [Git guide](https://github.com/BJFU-Forestry-Wolves/easy-git-cn) · [Omni infantry](https://github.com/BJFU-Forestry-Wolves/DJ-Omni_Infantry) · [Mecanum infantry](https://github.com/BJFU-Forestry-Wolves/DJ-Mailun_Infantry) · [Three-omni CMake template](https://github.com/BJFU-Forestry-Wolves/DJ-ThreeOni-Template) · [Swerve sentry](https://github.com/BJFU-Forestry-Wolves/AGVSentinel) |
