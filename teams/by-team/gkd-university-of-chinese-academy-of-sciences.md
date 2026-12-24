<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# GKD (University of Chinese Academy of Sciences)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 16 links · China

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [RM2025 supercapacitor controller based on the HKUST design, with bring-up guide](https://github.com/GKD-RM-Lab/SuperCap_GKD) | electronics | STM32F334 firmware and calibration spreadsheet plus KiCad boards that keep HKUST's RM2024 file names. GKD's own part is the README: power-up order, calibration, power-loop tests, VS Code and Ozone setup, gate-driver waveforms. | GKD (University of Chinese Academy of Sciences) · 2025 · GPL-3.0 | [Repo notes](../../notes/repos/gkd-rm-lab-supercap-gkd.md) · [GKD RM2024 supercap version](https://github.com/GKD-RM-Lab/RM_supercap-control-module) · [GitHub](https://github.com/hkustenterprize/RM2024-SuperCapacitorController) · [GitHub 2](https://github.com/hkustenterprize/RM2023-SuperCapacitor) |
| [GKD RM2024 supercapacitor control module firmware and BOMs](https://github.com/GKD-RM-Lab/RM_supercap-control-module) | code | C firmware project with two parts lists and Word notes titled pitfalls and improvements. The repo has no README, schematic or PCB files, so the hardware cannot be rebuilt from it alone. | GKD (University of Chinese Academy of Sciences) · 2024 | [XLSX](https://github.com/GKD-RM-Lab/RM_supercap-control-module/blob/main/BOM.xlsx) · [XLSX 2](https://github.com/GKD-RM-Lab/RM_supercap-control-module/blob/main/%E6%8E%A7%E5%88%B6%E6%9D%BFBOM.xlsx) · [DOCX](https://github.com/GKD-RM-Lab/RM_supercap-control-module/blob/main/%E6%94%B9%E8%BF%9B.docx) · [DOCX 2](https://github.com/GKD-RM-Lab/RM_supercap-control-module/blob/main/%E8%B8%A9%E5%9D%91.docx) |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [GKD 2023 infantry firmware for the DJI C board](https://github.com/zzSunil/controller) | code | C firmware for the DJI C board (STM32F407) with FreeRTOS, modified from DJI's standard robot code. M3508 chassis, GM6020 gimbal, M2006 feeder. CMake and Makefile builds. README explains gimbal and chassis tasks and key bindings. | GKD (University of Chinese Academy of Sciences) · 2023 | [Repo notes](../../notes/repos/zzsunil-controller.md) · [GitHub](https://github.com/zzSunil/bubing) |
| [GKD.RoboCtrl: Linux robot control program in C++ with Asio coroutines](https://github.com/GKD-RM-Lab/GKD.RoboCtrl) | code | Single-threaded async control program, the successor to GKD's older multi-threaded code. One IO layer covers SocketCAN, serial, UDP and TCP, with packet parsers, a common motor base class and offline detection. README explains each part with code. | GKD (University of Chinese Academy of Sciences) | [Repo notes](../../notes/repos/gkd-rm-lab-gkd-roboctrl.md) · [API documentation](https://gkd-rm-lab.github.io/GKD.RoboCtrl/) · [Developer docs index](https://github.com/GKD-RM-Lab/GKD.RoboCtrl/blob/master/docs/README.md) · [Robot configs](https://github.com/GKD-RM-Lab/GKD.RoboCtrl/tree/master/configs) · [Migration status and known gaps](https://github.com/GKD-RM-Lab/GKD.RoboCtrl/blob/master/docs/migration-gkd-control.md) |
| [USB IMU module firmware with servo and laser outputs (STM32G431)](https://github.com/GKD-RM-Lab/ControlHardware-USBIMU) | code | Firmware only, no board files. An STM32G431CBU6 with LSM6DSO IMU and MMC5603 magnetometer runs a 9-axis EKF and sends Euler angles to a NUC over USB serial at 1 kHz by default. Also drives 4 PWM servos and a laser. Packet format given. | GKD (University of Chinese Academy of Sciences) | [Repo notes](../../notes/repos/gkd-rm-lab-controlhardware-usbimu.md) |
| [GKD 2022 infantry firmware for the DJI C board](https://github.com/guo625/rm2026-standard1-master) | code | STM32F407 and FreeRTOS code based on DJI's official infantry firmware. Adds auto-aim control over CAN, spin mode and CAN friction wheels. README has a dated change log and a walkthrough of the gimbal and chassis tasks. | GKD (University of Chinese Academy of Sciences) · 2022 | [Repo notes](../../notes/repos/guo625-rm2026-standard1-master.md) |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [GKD 2023 armor plate detector based on YOLOv5-face](https://github.com/HaoqinHong/RoboMasterUnionGKD2023) `EN` | code | Python code for a modified YOLOv5-face model that finds armor plates and also returns light bar positions, which helps pose solving. Includes convert.py, label.py and a runs folder. The five-point armor dataset is in a separate repo. | GKD (University of Chinese Academy of Sciences) · 2023 | [GKD five-point armor dataset](https://github.com/HaoqinHong/GKD-RoboMaster-Five-Point-Dataset) |
| [GKD GPU-accelerated armor plate detector (OpenCL and OpenVINO)](https://github.com/GKD-RM-Lab/RMvision_forward_gpu) | code | C++ YOLO keypoint detector on an Intel integrated GPU. Finds 4 armor corners, then solves PnP. About 23 ms per frame on an older NUC. Includes model files, camera calibration, and GPU driver, OpenCV and OpenVINO 2024.6 setup. | GKD (University of Chinese Academy of Sciences) | [Repo notes](../../notes/repos/gkd-rm-lab-rmvision-forward-gpu.md) |
| [GKD intrinsic calibration tool for Hikvision cameras](https://github.com/GKD-RM-Lab/GKD_Calibration) | tool | C++17 and OpenCV program that grabs live frames, finds checkerboard corners and writes the camera matrix and distortion to YAML. Board size, gain, exposure and image count are set in a config file. Needs the MVS SDK and OpenVINO. | GKD (University of Chinese Academy of Sciences) | [Repo notes](../../notes/repos/gkd-rm-lab-gkd-calibration.md) |
| [GKD robot vision program in C++ (gkd_vision_25)](https://github.com/GKD-RM-Lab/gkd_vision_25) | code | C++ program built with CMake. Source folders include attack, kalman, model, solver, send_control, threads and video, plus config, data and run scripts. README is a single character, so features and hardware are undocumented. | GKD (University of Chinese Academy of Sciences) |  |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [GKD AutoSentry: sentry navigation in C++ without ROS](https://github.com/GKD-RM-Lab/AutoSentry) | code | Matches Livox Mid-360 scans to a saved map with NDT, then plans with A* around live obstacles. Includes RMUL point cloud and grid map. Mapping runs in a separate Docker image that is not included. README paths are team-specific. | GKD (University of Chinese Academy of Sciences) |  |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [GKD software recruit test: build a handwritten digit inference framework in C++](https://github.com/GKD-RM-Lab/GKD-Software-2026-Test) | course | Six-part final assessment: matrix and model classes, binary file reading, templates, multithreading, sockets and an OpenCV drawing front end. Each part has a Markdown brief, and a demo video shows the result. The author's version is about 350 lines. | GKD (University of Chinese Academy of Sciences) · 2026 | [Repo notes](../../notes/repos/gkd-rm-lab-gkd-software-2026-test.md) · [Demo video](https://github.com/GKD-RM-Lab/GKD-Software-2026-Test/blob/main/show.mp4) · [PDF](https://github.com/GKD-RM-Lab/GKD-Software-2026-Test/blob/main/parts/%E5%89%8D%E7%BD%AE%E7%9F%A5%E8%AF%86.pdf) · [PDF 2](https://raw.githubusercontent.com/GKD-RM-Lab/GKD-Software-2026-Test/main/parts/%E5%89%8D%E7%BD%AE%E7%9F%A5%E8%AF%86.pdf) |
| [Crash-course embedded training outline for new teams (GKD)](https://bbs.robomaster.com/article/8599) | course | From-zero training plan by a team formed the season before: six C lessons, then STM32F103 HAL exercises with CubeMX and Keil. The repo adds an assessment plan and setup help. Unfinished; code not fully tested. | GKD (University of Chinese Academy of Sciences) · 2021 · zlib | [Gitee repo](https://gitee.com/rogue_shadowdancer/gkdtraining) · [PDF](https://gitee.com/rogue_shadowdancer/gkdtraining/blob/master/outline.pdf) · [PDF 2](https://gitee.com/rogue_shadowdancer/gkdtraining/blob/master/%E8%80%83%E6%A0%B8%E6%96%B9%E6%A1%88.pdf) · [Intro video](https://www.bilibili.com/video/BV1LQ4y1S7Qc) |

## Learning paths

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [GKD vision training assignments: aiming logic, then OpenCV target detection](https://github.com/GKD-RM-Lab/gkd_vision_learning_27) | course | Two Markdown assignments. Week 1: C++ crosshair control and nearest-armor target selection on typed-in boxes. Week 2: OpenCV HSV masks, contour filtering, a Detector class and video detection with FPS. No solutions. | GKD (University of Chinese Academy of Sciences) · 2027 | [Week 1 assignment](https://github.com/GKD-RM-Lab/gkd_vision_learning_27/blob/main/week1/1.md) · [Week 2 assignment](https://github.com/GKD-RM-Lab/gkd_vision_learning_27/blob/main/week2/week2.md) |
| [Hardware and embedded learning path for new RoboMaster members](https://github.com/GKD-RM-Lab/GKD_HardwareLearning) | course | Study path: STM32 basics with three Bilibili videos, practice projects, PCB design in JLCEDA Pro, soldering, building an STM32F103C8T6 board, PID and cascade control. Then only short pointers to digital power, FPGA, embedded Linux, LQR and MPC. | GKD (University of Chinese Academy of Sciences) | [Repo notes](../../notes/repos/gkd-rm-lab-gkd-hardwarelearning.md) |

## Software tools

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [GKD Monitor: Qt desktop viewer for live robot variables over TCP](https://github.com/GKD-RM-Lab/GKD_Monitor) | tool | C++/Qt app that receives named variables from the robot's NUC over TCP, shows them as a tree and plots chosen ones as line charts. README documents the binary packet format for values, logs and pop-ups. Builds with XMake. | GKD (University of Chinese Academy of Sciences) |  |
