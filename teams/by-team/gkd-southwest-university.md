<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# GKD (Southwest University)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 12 links · China

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RM2021 dart and rubber-band launcher: technical report, CAD and firmware](https://bbs.robomaster.com/article/8355) | report | Report PDF plus two Gitee repos. Dart: FreeRTOS firmware on an STM32F103C8T6, tuned wirelessly from a PC. Launcher: SolidWorks assembly with slide rails and a linear motor, plus STM32F427 code. | GKD (Southwest University) · 2021 | [English notes](../../notes/pdfs/mechanical/southwest-university-gkd-dart-system-technical-report-rm2021.md) · [PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202106/30/184543vgggnzlyi5p6bxp5.attach/西南大学-GKD-技术报告.pdf) · [Dart repo (Gitee)](https://gitee.com/rogue_shadowdancer/gkdfeibiao.git) · [Launcher repo (Gitee)](https://gitee.com/gong-yuzhi/rmfashejia.git) · [Gitee](https://gitee.com/gong-yuzhi/rmfashejia) · [Launcher CAD folder](https://gitee.com/gong-yuzhi/rmfashejia/tree/master/%E5%8F%91%E5%B0%84%E6%9E%B64) |
| [RM2021 dart mechanical design, 3D models and notes](https://bbs.robomaster.com/article/8376) | CAD | Dart 3D models and documentation, tested over hundreds of launches. Reported accuracy is a 50 cm radius without vision and 20 cm with vision and trajectory tuning, which the team says is not enough to hit the outpost armor plate. | GKD (Southwest University) · 2021 | [Baidu Pan (code e78r)](https://pan.baidu.com/s/1uJcXIZW2HZYPpYpMR7R8xA) |

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RM2021 dart main control board (PCB)](https://bbs.robomaster.com/article/8360) | electronics | PCB files and notes for an in-dart controller. The board has a vision serial port, three servo ports, a brushless ESC port, gyro, radio and buzzer. Designed in 2020 and first used in 2021; the team says it still has some flaws. | GKD (Southwest University) · 2021 | [Baidu Pan (code lvzr)](https://pan.baidu.com/s/1ikvrvOZ0DhWgQoyNFP2viw) |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [GKD engineer robot and custom controller firmware](https://github.com/GKD-RM-Lab/GKD_Engineer) | code | Main control code adapted from the team's GKD_Control, plus STM32G431 FreeRTOS firmware for a potentiometer-based custom controller and a mini PC to arm bridge. README warns the video link path failed in matches. | GKD (Southwest University) |  |
| [GKD robot control code for sentry, infantry and hero](https://github.com/GKD-RM-Lab/GKD_Control) | code | C++ control half of a combined control-and-vision codebase, generalized from the team's sentry code. One xmake option selects sentry, infantry or hero. Includes a Docker dev container and hardware manager notes; the main doc file is empty. | GKD (Southwest University) | [Repo notes](../../notes/repos/gkd-rm-lab-gkd-control.md) · [Hardware manager notes](https://github.com/GKD-RM-Lab/GKD_Control/blob/main/doc/hardware_manager.md) |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [GKD 2026 RMUL vision code for hero, infantry and sentry](https://github.com/GKD-RM-Lab/gkd_vision_26) | code | C++17 auto-aim stack adapted from Tongji University's open-source framework: YOLO detector, solver, tracker, aimer/planner and fire logic. Uses OpenVINO 2024.6 and Hikrobot cameras, has an infantry MPC build, and ships a Docker dev setup. | GKD (Southwest University) · 2026 · MIT | [Repo notes](../../notes/repos/gkd-rm-lab-gkd-vision-26.md) |
| [GKD 2023 armor dataset for YOLOv5-face (6,104 images)](https://github.com/HaoqinHong/GKD-RoboMaster-Five-Point-Dataset) `EN` | dataset | 5,497 training and 607 test images with label files, taken from Sichuan University camera recordings and match video and labeled with the SJTU tool. Scripts convert labels to YOLOv5-face keypoints so light-bar positions can be recovered. | GKD (Southwest University) · 2023 | [YOLOv5-face training code](https://github.com/HaoqinHong/RoboMasterUnionGKD2023) · [Forum post](https://bbs.robomaster.com/article/9381) · [Baidu Pan (code z3gc)](https://pan.baidu.com/s/1oMtdgmBN5xQZTbv2bSLtog?pwd=z3gc) · [GitHub](https://github.com/StudyingLover/robomaster-dataset-face) |
| [Southwest University GKD vision dataset](https://bbs.robomaster.com/article/9381) | dataset | Baidu Pan copy of a vision dataset the team first uploaded to the RMCV data site in summer 2022, reposted while that site was under maintenance. The post does not state image count, classes or label format. | GKD (Southwest University) · 2022 | [Baidu Pan (code z3gc)](https://pan.baidu.com/s/1oMtdgmBN5xQZTbv2bSLtog?pwd=z3gc) |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Sentry navigation with Point-LIO and Livox Mid-360 on a NUC](https://github.com/HaoqinHong/RoboMaster-SLAM) | code | ROS Noetic workspace and setup log for an RMUL 2024 sentry, run in Docker on Ubuntu 22.04 without a GPU. Covers Livox drivers, the FAST-LIO build, move_base, TEB and DWA packages, C board serial setup and fixes for a few build errors. | GKD (Southwest University) · 2024 | [Repo notes](../../notes/repos/haoqinhong-robomaster-slam.md) |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Southwest University GKD RMUC 2022 season plan](https://bbs.robomaster.com/article/8735) | PDF | Planning PDF from a team preparing for its first year in RMUC. Use is limited to exchange between RoboMaster teams, with attribution. | GKD (Southwest University) · 2022 | [English notes](../../notes/pdfs/team-admin/southwest-university-gkd-team-rmuc-2022-season-plan.md) · [PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/14/184300oi646jo4ig3okbjb.attach/西南大学%2BGKD战队%2B规划文档.pdf) |

## Learning paths

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [GKD software group learning path for new members](https://github.com/GKD-RM-Lab/GKD_SoftwareLearning) | course | Onboarding guide for control and algorithm recruits: Linux and C++ setup, short notes on CAN, wiring topology and PID, then reading lists for auto-aim and ROS-free C++ navigation. Ends with the team's entry test. | GKD (Southwest University) | [Repo notes](../../notes/repos/gkd-rm-lab-gkd-softwarelearning.md) · [C++ practice exercises](https://github.com/GKD-RM-Lab/rmNewBee) · [Motor driver library](https://github.com/GKD-RM-Lab/ControlLib) · [Robot control code](https://github.com/GKD-RM-Lab/GKD_Control) · [Auto-aim code](https://github.com/GKD-RM-Lab/gkd_vision_26.git) · [Sentry navigation code](https://github.com/GKD-RM-Lab/AutoSentry) · [Team videos (Bilibili)](https://space.bilibili.com/316407854?spm_id_from=333.337.0.0) |

## Teams

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [GKD team GitHub organization (Southwest University)](https://github.com/GKD-RM-Lab) | code | 25 public repos for control, vision, navigation and hardware. Pinned: GKD_Control (C++), 2026 vision and navigation code, an RM2025 supercapacitor controller, and separate learning guides for software and hardware members. | GKD (Southwest University) | [Repo notes](../../notes/repos/gkd-rm-lab-gkd-control.md) · [GKD_Control](https://github.com/GKD-RM-Lab/GKD_Control) · [2026 vision code](https://github.com/GKD-RM-Lab/gkd_vision_26) · [2026 navigation code](https://github.com/GKD-RM-Lab/GKD_Nav_2026) · [RM2025 supercapacitor controller](https://github.com/GKD-RM-Lab/SuperCap_GKD) · [Software learning guide](https://github.com/GKD-RM-Lab/GKD_SoftwareLearning) · [Hardware learning guide](https://github.com/GKD-RM-Lab/GKD_HardwareLearning) |
