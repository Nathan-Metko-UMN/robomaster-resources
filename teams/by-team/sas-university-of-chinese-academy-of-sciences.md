<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# SAS (University of Chinese Academy of Sciences)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 22 links · China

Shares wheel-legged infantry reinforcement learning code with STM32 export, a 2027 ROS 2 sentry navigation stack, and auto-aim code from the 2025 to 2027 seasons, plus training handbooks for new vision and navigation members. Took second prize at RMUL 2023 with three robots. Nearly all material is in Chinese, and most items state no license.

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Survey of engineer robot arms and custom controllers, with a 3-IMU controller plan](https://gitee.com/ucas-sas-robot-team/engineer-algorithm-research) | article | Reviews 2023 and 2024 engineer releases from SJTU, SUSTech, HKUST, USTC and others, comparing T265, encoder-arm and IMU controllers. Then outlines a wearable controller using three DJI C boards; the algorithm sections are unfinished. | SAS (University of Chinese Academy of Sciences) · 2025 | [English notes: Alliance (Nanjing University of Science and Technology)...](../../notes/pdfs/mechanical/alliance-nanjing-univ-of-science-and-technology-rm2024-engineer-robot.md) · [English notes: Nanjing Univ. of Science and Technology Alliance: RM2024...](../../notes/pdfs/mechanical/nanjing-univ-of-science-and-technology-alliance-rm2024-scara-engineer.md) · [Arm model drafts](https://gitee.com/ucas-sas-robot-team/engineer-algorithm-research/tree/master/arm_draft) · [SJTU 2023 engineer control code post](https://bbs.robomaster.com/article/9431) · [SUSTech 2023 engineer mechanical post](https://bbs.robomaster.com/wiki/4571/9433) · [USTC 2024 engineer code and report post](https://bbs.robomaster.com/article/18706) · [NJUST 2024 engineer report post](https://bbs.robomaster.com/article/43607) |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Small neural network for gimbal pitch friction feedforward](https://gitee.com/ucas-sas-robot-team/mlp-enhanced-ctc-training) | code | Trains a 2-8-1 PyTorch network on robot logs to predict the pitch friction torque a 3-parameter model misses, then exports a C/C++ header. With 563 measured samples, RMSE fell 14.8% and max error 27.9%; under 5 us per inference on STM32F4/H7. | SAS (University of Chinese Academy of Sciences) · 2027 |  |
| [SASML: reusable embedded middleware library](https://gitee.com/ucas-sas-robot-team/sasml) | code | Library in progress with drivers for GM6020, C620, C610 and Damiao motors, CAN, UART, PID, a Kalman filter and referee messages. Limited to C++03 features. Supercap and power control modules are still planned. | SAS (University of Chinese Academy of Sciences) · GPL-3.0 |  |
| [UCAS wheel-legged infantry firmware with LQR scripts](https://gitee.com/ucas-sas-robot-team/electric-control-wheelleg-code) | code | STM32F407 firmware still under active work in December 2026, with MATLAB scripts that compute LQR gains and check leg kinematics and closed-loop behavior. Links to an operating manual and a list of open problems. | SAS (University of Chinese Academy of Sciences) |  |
| [UCAS SAS 2026 engineer robot firmware](https://github.com/alpha-beta-wang/UCAS-SAS-miner-code) | code | STM32CubeMX and Keil MDK project for the team's 2026 engineer robot. The README covers only code style, naming and branch rules and does not explain the arm control. Depends on a separate SASML submodule. | SAS (University of Chinese Academy of Sciences) · 2026 |  |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [UCAS SAS 2027 auto-aim, built on Tongji sp_vision_25](https://gitee.com/ucas-sas-robot-team/suanfazu2027daimaku/tree/master/sp_vision_25) | code | Adapted copy of Tongji's no-ROS auto-aim. The long README adds the team's draft CAN protocol V1.2 (absolute angles, feedforward frames 0x108/0x109), timing measurements, known issues, a fault-finding order and live-fire tuning. | SAS (University of Chinese Academy of Sciences) · 2027 |  |
| [UCAS SAS RMVision auto-aim: rm_vision plus four-point model](https://gitee.com/ucas-sas-robot-team/RMVision-2026) | code | ROS 2 auto-aim that adds SJTU's four-keypoint armor model, CAN and IMU links and an anti-spin node to Chen Jun's rm_vision. Config files pick RealSense or MindVision cameras and classic or YOLO detection. README suits beginners. | SAS (University of Chinese Academy of Sciences) · 2026 · MIT | [2025 version](https://gitee.com/ucas-sas-robot-team/RMVision-RM4P-2025) · [Four-point model training (Ultralytics fork)](https://gitee.com/ucas-sas-robot-team/RM4P-Training) |
| [Ten-video course on auto-aim, navigation, LQR and YOLO training (SAS team)](https://www.bilibili.com/video/BV1KNjXzUEQ9) | course | Ten-video playlist: auto-aim practice and architecture, navigation practice and architecture, robot structure, LQR math, Ubuntu and compiling basics, and a YOLO labeling and training workflow. Links the auto-aim code it explains. | SAS (University of Chinese Academy of Sciences) · 2025 | [Auto-aim framework (copy of chenjunnn's...](https://github.com/TantalumKevin/rm_auto_aim) · [Auto-aim model repo (CVRM2021-sjtu)](https://github.com/Harry-hhj/CVRM2021-sjtu) |
| [Reading notes on the rm_vision auto-aim code (ROS 2)](https://docs.qq.com/doc/DV1BrSWNUc2loY1Fm) | article | Walks through Chen Jun's rm_vision from Docker setup and launch files to the armor detector, PnP solver, digit classifier and tracker nodes, with the reader's open questions left in. The team built its own auto-aim on this code. | SAS (University of Chinese Academy of Sciences) · 2024 | [Team auto-aim repo that links the notes (Gitee)](https://gitee.com/ucas-sas-robot-team/RMVision-RM4P-2025) · [Original rm_vision code](https://github.com/chenjunnn/rm_vision) · [Chen Jun's thesis on the design (PDF viewer)](https://docs.qq.com/pdf/DV1ZwTHNHTEhoQmV4) |
| [UCAS 2025 auto-aim: rm_vision with the SJTU four-point armor model](https://gitee.com/ucas-sas-robot-team/RMVision-RM4P-2025) `EN` | code | ROS 2 Foxy auto-aim with EKF tracking, spinning-target aiming, IMU input and USB-CAN output. Runs the network on OpenVINO (NUC) or TensorRT (Jetson NX) with a RealSense camera. | SAS (University of Chinese Academy of Sciences) · 2025 | [Baidu Pan (code w6fw)](https://pan.baidu.com/s/1IdKN-XNSiF6MLV-Dg0wDOg?pwd=w6fw) · [Auto-aim code reading notes (Tencent Docs)](https://docs.qq.com/doc/DV1BrSWNUc2loY1Fm) · [Original rm_vision repo](https://github.com/chenjunnn/rm_vision) |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [UCAS SAS MuJoCo RL platform for wheel-legged infantry with STM32 export](https://gitee.com/ucas-sas-robot-team/wheelleg_infantry) | code | MuJoCo and PyTorch training (PPO, HIMLoco) on native Windows, with DM8009 motor limits, gas springs and a 3v3 field. Covers jumps, stairs, impacts and self-righting. Exports the policy as C99 for STM32: 307 KB flash, 74 us per call in the GCC check. | SAS (University of Chinese Academy of Sciences) · 2027 |  |
| [University of Chinese Academy of Sciences 2027 sentry navigation (ROS 2)](https://gitee.com/ucas-sas-robot-team/nav-2027) | code | ROS 2 Humble sentry stack for Livox Mid-360: ScanContext + small_gicp relocalization, FAST-LIO or Point-LIO odometry, Nav2, CAN chassis control and Gazebo simulation. Third-party source is bundled; README has a pre-match checklist. | SAS (University of Chinese Academy of Sciences) · 2027 · MIT | [2026 season version](https://gitee.com/ucas-sas-robot-team/ros2_navigation_2026) · [Older ROS 1 version (FAST-LIO + move_base)](https://gitee.com/ucas-sas-robot-team/ros-navigation-system) |
| [UCAS SAS RM2026 navigation system video, part 1](https://www.bilibili.com/video/BV1UPNzzDE2D/) | video | First part of a team video on the new navigation system it built for the 2026 season. In Chinese. | SAS (University of Chinese Academy of Sciences) · 2026 |  |
| [UCAS SAS wheel-legged infantry RL training in Isaac Lab](https://gitee.com/ucas-sas-robot-team/sas-wheelleg-rl) | code | Isaac Sim, Isaac Lab and RSL-RL training code for a wheel-legged robot on flat and rough ground. Has PPO, DreamWaQ, HIMLoco and NP3O, jump and stair state machines, keyboard play, sample weights and TorchScript or ONNX export. | SAS (University of Chinese Academy of Sciences) · 2026 · MIT |  |
| [UCAS SAS RM2025 navigation system walkthrough: architecture](https://www.bilibili.com/video/BV1xPjXzEEUz/) | video | 55-minute video posted in May 2025 on the architecture of the team's RM2025 navigation system. The same playlist has a 20-minute practical navigation part and a 17-minute auto-aim walkthrough. | SAS (University of Chinese Academy of Sciences) · 2025 | [Team tutorial playlist (Bilibili)](https://space.bilibili.com/3546890259925351/channel/collectiondetail?sid=6497873&spm_id_from=333.788.0.0) |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [UCAS SAS vision and navigation training handbooks](https://gitee.com/ucas-sas-robot-team/Algorithm-Group-Training) | course | Two new-member handbooks. Vision: a staged path from Linux and C++ to OpenVINO detection, PnP, EKF and aim planning. Navigation: 12 parts on Git, ROS 2, TF, SLAM, Nav2, decisions, CAN and simulation, tied to the team's own code. | SAS (University of Chinese Academy of Sciences) · 2027 | [Vision new-member training](https://gitee.com/ucas-sas-robot-team/Algorithm-Group-Training/raw/master/%E8%A7%86%E8%A7%89%E7%BB%84%E6%96%B0%E4%BA%BA%E5%9F%B9%E8%AE%AD.md) · [Navigation new-member training](https://gitee.com/ucas-sas-robot-team/Algorithm-Group-Training/raw/master/%E5%AF%BC%E8%88%AA%E6%96%B0%E4%BA%BA%E5%9F%B9%E8%AE%AD.md) |
| [UCAS SAS 2025 algorithm training course (12 chapters)](https://gitee.com/ucas-sas-robot-team/algorithm-group-training-2025) | course | Self-study chapters on match and referee basics, C++, Ubuntu tools, Eigen, OpenCV, serial, ROS, Kalman filter, PID and machine learning, then walkthroughs of the team's 2023 auto-aim and navigation code. Has sample images. | SAS (University of Chinese Academy of Sciences) · 2025 · MulanPSL-2.0 |  |
| [University of Chinese Academy of Sciences at RMUL 2023: a small team's problems](https://news.ucas.edu.cn/xydt/e1569eb0ba284aaba6f7db195b59d5cf.htm) | article | Written by a member. Covers missing written rules, a small workroom, no large CNC or high-power laser cutter, and members lost in 2022, then how archived notes and Q&A sessions trained control recruits. Second prize with three robots. | SAS (University of Chinese Academy of Sciences) · 2023 |  |

## Learning paths

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [UCAS-SAS team tutorials: auto-aim, navigation, LQR and YOLO (10 videos)](https://space.bilibili.com/3546890259925351/channel/collectiondetail?sid=6497873) | course | RM2025 teaching set: robot structure tour, driving demo, auto-aim practice and architecture, navigation in two parts, LQR math, Ubuntu and compiling basics, and a YOLO labeling and training walkthrough with ultralytics. | SAS (University of Chinese Academy of Sciences) · 2025 | [RoboMaster robot structure](https://www.bilibili.com/video/BV1da8tzFETa/) · [Navigation: architecture](https://www.bilibili.com/video/BV1xPjXzEEUz/) · [LQR control math](https://www.bilibili.com/video/BV1u4xPzrEWR/) |

## Teams

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [UCAS SAS team code on Gitee: 2027 navigation, heavy robot and balancing infantry](https://gitee.com/ucas-sas-robot-team) | code | 60 public repos, about half in C. Featured ones: 2027 navigation, 2027 heavy robot firmware, a Windows laptop custom client demo, an embedded middleware library, balancing infantry firmware and 2026 robot code. | SAS (University of Chinese Academy of Sciences) |  |

## Videos

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [UCAS SAS complete-form review video, RMUL 2023](https://www.bilibili.com/video/BV1j54y1M7fw) | video | 3-minute submission for the league's complete-form review, showing the infantry and sentry robots built for the 1v1 and 3v3 events. A reference for teams filming their own review video. | SAS (University of Chinese Academy of Sciences) · 2023 |  |
| [UCAS-SAS teaching playlist with an introduction to RoboMaster robot structure](https://space.bilibili.com/3546890259925351/lists/6497873?type=season) | video | 10-video Bilibili teaching playlist from the UCAS-SAS team. One part introduces how a RoboMaster robot is built. | SAS (University of Chinese Academy of Sciences) |  |
