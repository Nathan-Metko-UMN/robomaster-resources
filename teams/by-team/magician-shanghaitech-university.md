<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Magician (ShanghaiTech University)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 24 links · China

Auto-aim material from the 2026 season includes a step-by-step guide and C++ code for the AX650 board. Mechanical files cover a 2025 six-friction-wheel hero and a 2026 folding drone, and training courses cover embedded, vision and deep learning basics. Most material is in Chinese, and most items state no license.

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [RM2025 six-friction-wheel hero for long-range lob shots](https://bbs.robomaster.com/article/716301) | CAD | SolidWorks 2024 and STEP files for a 25 kg hero, with shooter settings: two 3-wheel stages, 38 mm inscribed circle, 45A wheels. Claims 70% hits on a small plate at 21 m. Lists known faults and says not to copy the ammo feed. | Magician (ShanghaiTech University) · 2025 | [Baidu Pan (code SHTU)](https://pan.baidu.com/s/1Yoaz-1VPENTF2Daq2tIEbA?pwd=SHTU) · [Video: 21 m lob shot test](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/0d310345a86341139f1668f932b5aef81751822199395/lv_0_20250531182536.mp4) |
| [RM2026 folding drone with three-axis gimbal, 13 kg](https://bbs.robomaster.com/article/1883636) | CAD | Mechanical files for a drone with a lay-flat fold, under 1400 x 1400 x 1100 mm. Prop guards adapt Shenzhen University's 2024 design. A 3-screw mount fits Shenzhen or Liaoning (USTL) gimbals; the USTL one has printed parts below yaw. | Magician (ShanghaiTech University) · 2026 · CC BY-NC-SA 4.0 | [Baidu Pan (code RMUC)](https://pan.baidu.com/s/1xd9wgHO67skujHLxVGxBjA?pwd=RMUC) |
| [RM2024 balancing infantry mechanics and chassis code (ShanghaiTech)](https://bbs.robomaster.com/article/9618) | CAD | Mechanical files on Baidu Pan plus a code ZIP for the Damiao MC01 board, covering chassis control and Unitree motor control. The post credits the RM2021 ARX balancing robot from the SPARK team and gives no specs. | Magician (ShanghaiTech University) · 2024 | [Baidu Pan (code hynb)](https://pan.baidu.com/s/18_KftgSjctiS31Ecr8zRWQ) · [Balance chassis code (ZIP)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202404/06/230906dlkmuuowkxqpwxop.zip/magician__balance.zip) |

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RMCVSerial: serial link library between vision PC and MCU](https://gitlab.magician.team/computer-vision/tools/rmcv_serial) `EN` | code | C++ library with a Boost.Asio port layer and a frame layer using 0xA5 start byte, CRC8 header and CRC16 tail. README documents the byte layout, check values for firmware authors, threading rules and usage. Protocol tests are included. | Magician (ShanghaiTech University) |  |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [FreeRTOS starter framework for the RoboMaster C board (RM2022CBF)](https://gitlab.magician.team/teaching-project/rm2022cbf_empty_code) `EN` | code | Keil and CubeMX project with ready components for the C board: FreeRTOS thread wrapper, LED, PWM, PID, DJI CAN motors, USB serial, BMI088 IMU attitude, laser and battery monitoring. English README. An F103 board version is linked. | Magician (ShanghaiTech University) | [2026 demo version](https://gitlab.magician.team/teaching-project/2026rmcbf_demo) · [STM32F103C8T6 version (RM2023MBF)](https://gitlab.magician.team/teaching-project/rm2023mbf) |
| [RM2027 swerve chassis firmware on the C board](https://gitlab.magician.team/ZihanZhong/rm2027cb-swerve) | code | Training project for a four-module swerve chassis with M3508 drive and GM6020 steering. Docs cover kinematics, the 90-degree flip rule, starting PID gains, wheel layout and a lab checklist. Built and simulated, not yet proven on a robot. | Magician (ShanghaiTech University) · 2027 | [Swerve tuning notes](https://gitlab.magician.team/ZihanZhong/rm2027cb-swerve/-/blob/develop/docs/remote-chassis.md) · [Lab checklist](https://gitlab.magician.team/ZihanZhong/rm2027cb-swerve/-/blob/develop/docs/lab-checklist.md) |
| [ShanghaiTech 2018 hero robot firmware and supply station code](https://github.com/ZiwenZhuang/ShanghaiTech_Robomaster_Hero) `EN` | code | C firmware for a 2018 hero robot with a code walkthrough of motor PID, CAN, chassis, remote and gimbal control. Also has PC link and calibration programs and two projects that each run one supply station. Tools are on Baidu Pan. | Magician (ShanghaiTech University) · 2018 | [Code walkthrough (tutorial.md)](https://github.com/ZiwenZhuang/ShanghaiTech_Robomaster_Hero/blob/master/Tutorial/tutorial.md) |
| [Magician embedded training handbook in 13 PDFs](https://gitlab.magician.team/teaching-project/tutorial) | course | Second-stage course for control recruits: Keil setup, advanced C, code structure, hardware, a first task, remote controller, motors, CubeMonitor, PID, mecanum kinematics and Git. Readers need basic C. Source folders are included. | Magician (ShanghaiTech University) |  |
| [ShanghaiTech dart launcher firmware for the RoboMaster Type A board](https://github.com/SaLTed114/SaLTRMF4A-Dart) | code | C++20 and FreeRTOS firmware for STM32F427. Docs cover 1 kHz dart data recording, a rubber-band test bench, servo endpoint calibration, a BRT38 draw-wire sensor and an RS485 load cell. Includes build scripts and Python trace tools. | Magician (ShanghaiTech University) | [Repo notes](../../notes/repos/salted114-saltrmf4a-dart.md) |
| [ShanghaiTech 2019 bare-metal motor test project](https://github.com/ZiwenZhuang/ShanghaiTech_RoboMaster2019_MotorTest) `EN` | code | Keil and CubeMX project for basic mechanism tests on an older RoboMaster STM32 board. Users fill in two Arduino-style functions in UserTest.h and need not touch the RTOS. Includes a J-Flash project named for M2006 and C610. | Magician (ShanghaiTech University) · 2019 |  |
| [ShanghaiTech 2018 hero firmware with lead screw and 42 mm friction wheels](https://github.com/ZiwenZhuang/Robomaster_new_Hero) | code | C firmware that adds lead screw motor and 42 mm friction wheel control for a hero robot, plus a PC communication folder. No README; archived and read-only since July 2018. | Magician (ShanghaiTech University) · 2018 |  |
| [ShanghaiTech 2018 robot firmware and PC communication code](https://github.com/sujunyan/ShanghaiTech_Robomasters2018) | code | C firmware from the 2018 season plus two PC communication folders; the Python one holds the calibration program. Has a Tutorial folder. A Baidu Pan folder has the required software and install notes. | Magician (ShanghaiTech University) · 2018 |  |
| [Akari-ROS: ROS code for a wheel-legged balancing infantry](https://gitlab.magician.team/zhengzy/akari-ros) `EN` | code | ROS packages for motion control, control board communication, Unitree motors and Livox LiDAR point cloud correction. Knee motor serial must run at 4.8 Mbaud. README is only a few lines. The team's 2023 balance firmware is linked. | Magician (ShanghaiTech University) | [2023 balance chassis firmware](https://gitlab.magician.team/yangzm/2023_balance) · [2023 balance gimbal firmware](https://gitlab.magician.team/yangzm/2023_balance_gimbal) |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Auto-aim guide from zero to 80% hits on a spinning, translating target](https://fcn47qghdcqf.feishu.cn/wiki/Hcw1wxTMZicx0xkinuQcKHetn5d) | wiki | Builds an auto-aim system one real-world limit at a time: YOLO-Pose keypoints, yaw-only fit, 11-state whole-robot EKF, MPC gimbal planning and feedforward. Links to the team's open-source AX650 project. V0.1; exercises are mostly unusable so far. | Magician (ShanghaiTech University) · 2026 | [Repo notes: SHtech_auto_aim](../../notes/repos/astra-whale-shtech-auto-aim.md) · [Code tour: SHtech_auto_aim](../../notes/code-tours/astra-whale-shtech-auto-aim.md) · [SHtech_auto_aim code (GitHub, MIT)](https://github.com/Astra-Whale/SHtech_auto_aim) · [Forum post](https://bbs.robomaster.com/article/1883871) · [Demo video](https://www.bilibili.com/video/BV1mZRiBDEQt/) |
| ⭐ [ShanghaiTech RM2026 auto-aim code for the AX650 board](https://github.com/Astra-Whale/SHtech_auto_aim) | code | C++ aiming chain for the AX650 board: detection, light-bar corners, PnP, tracking and gimbal planning. Has models, a test video, little-tested TensorRT and MIGraphX backends, and a list of known unfixed bugs. README gives no speed or hit-rate figures. | Magician (ShanghaiTech University) · 2026 | [Repo notes](../../notes/repos/astra-whale-shtech-auto-aim.md) · [Code tour](../../notes/code-tours/astra-whale-shtech-auto-aim.md) · [AX650 setup scripts](https://github.com/Astra-Whale/SHtech_auto_aim_AX650-EnvCfg) · [Auto-aim guide, zero to 80% hits on moving spinning...](https://fcn47qghdcqf.feishu.cn/wiki/Hcw1wxTMZicx0xkinuQcKHetn5d) · [Project demo post (RoboMaster forum)](https://bbs.robomaster.com/article/1883871?source=8) · [Forum post](https://bbs.robomaster.com/article/1883871) · [Auto-aim guide (Feishu, preprint)](https://fcn47qghdcqf.feishu.cn/wiki/Hcw1wxTMZicx0xkinuQcKHetn5d?from=from_copylink) · [Hero moving-target video](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/4593158174cb4b2b85074af2cdc0f1261778061426042/26英雄移动靶-精简2.mp4) · login may be needed |
| [Gimbal hand-eye calibration tool for camera and IMU](https://gitlab.magician.team/computer-vision/tools/handeye_calibration) | tool | C++ and OpenCV tool that solves the camera-to-IMU transform on a gimbal. Show a chessboard, press P to save about 20 image and IMU pairs, then Q to solve. Supports Hikvision cameras and depends on the team's RMCVSerial library. | Magician (ShanghaiTech University) | [RMCVSerial dependency](https://gitlab.magician.team/computer-vision/tools/rmcv_serial) |
| [Magician computer vision basics course with slides and simulator](https://gitlab.magician.team/teaching-project/cv100) | course | Two-week intro course: PDF slides on intensity transforms, filtering, color spaces, morphology, segmentation, coordinates and PnP. Comes with notebooks, a conda environment and Python playground scripts with a 3D scene file. | Magician (ShanghaiTech University) |  |
| [Magician 2021-22 auto-aim code for Jetson NX](https://gitlab.magician.team/gushq/auto-aim) | code | C++ multi-threaded pipeline with TensorRT armor corner detection based on a Jiaotong University open-source method, Hikvision input, IMU reading, ballistic compensation and linear target prediction. Has a power rune folder. | Magician (ShanghaiTech University) · 2022 |  |
| [Iterated error-state Kalman filter (IESEKF) for armor plate tracking in Python](https://gitlab.magician.team/computer-vision/iesekf) | code | Offline filter test bench. Reads armor plate positions from JSON, writes the target state vector and plots the results. Sample inputs include a version with an added sine offset on x and y. README is a few lines long. | Magician (ShanghaiTech University) |  |

## Strategy and gameplay

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Printable tabletop model of the RMUC 2025 field (1:50) with robot pieces (1:25)](https://bbs.robomaster.com/article/55640) | CAD | 3D model for planning matches on a table. Field sections have grooves for multicolor printing in Bambu Studio. Follows the October 2024 V1.0 field. Only platform, step and curb heights and ramp slopes are to scale. | Magician (ShanghaiTech University) · 2025 | [Baidu Pan (code SHTU)](https://pan.baidu.com/s/1k9w_VYftSjmiBB_T4yTx_Q?pwd=SHTU) |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [MAGICIAN (ShanghaiTech) 2026 season recruiting talk, 40 min](https://www.bilibili.com/video/BV1QiHhzyE6o) | video | Recruiting presentation for the 2026 season, recorded separately because the in-person talk was not filmed. Aimed at new students who missed that session. | Magician (ShanghaiTech University) · 2026 |  |

## Learning paths

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Magician deep learning basics course with notebooks](https://gitlab.magician.team/teaching-project/deepl) | course | Three lessons with PowerPoint slides and Jupyter notebooks. Lesson one covers gradient descent, MLPs, overfitting, classification and image recognition. The later two add data loaders and training scripts. Setup scripts for GPU and CPU. | Magician (ShanghaiTech University) |  |

## Parts and suppliers

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Compact AX650 computer for auto-aim (carrier board design)](https://bbs.robomaster.com/article/1883967) | electronics | Carrier board meant to replace a Jetson NX: 18 TOPS INT8 NPU, 300+ FPS claimed, about 60 g, 9-48 V, USB 3.2, MIPI CSI, M.2. About 1600 RMB before memory prices rose. 20 boards built; fixed revision untested. Project files need a password, requested by QQ. | Magician (ShanghaiTech University) · 2026 · CC BY-NC-SA 4.0 | [Carrier board project (epro2)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/f8bb7b82ec9949409a1a27ea44af472d1778200391601/量产版.epro2) · [Design and usage docs (Feishu)](https://fcn47qghdcqf.feishu.cn/wiki/K6OWwgKPxiy1CBklLCzcy9S2n3b?table=tblaEQLli7CWFIXi&view=vewNhBX7cO) · [Companion AX650 auto-aim software post](https://bbs.robomaster.com/article/1883871?source=8) |

## Community

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Magician team public GitLab: training, vision and firmware repos](https://gitlab.magician.team/explore/projects) | website | The team's own GitLab lists over 50 projects to guests: training courses, C board frameworks, auto-aim, calibration tools, balance and dart firmware. Some repos are member homework or have template READMEs. | Magician (ShanghaiTech University) |  |
