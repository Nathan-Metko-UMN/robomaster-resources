<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# NEXT E (Xi'an University of Technology)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 14 links · China

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Self-built video link demo by NEXT-E (Xi'an University of Technology)](https://www.bilibili.com/video/BV19qq2Y9EqG/) | video | December 2024 video of a video transmission link the team developed itself. The title says the captain has approved open-sourcing it, but the page text shows no download link. | NEXT E (Xi'an University of Technology) |  |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [NEXT-E dual C board robot firmware (work in progress)](https://github.com/XAUT-NEXT-E-Robotics-Team/ne_robot_control) | code | Keil firmware with separate chassis and gimbal projects, based on Hunan University's basic_framework. DJI motors, BMI088, FS-i6 remote and referee parsing are marked done; shooter logic, power limiting and Damiao motors are not. | NEXT E (Xi'an University of Technology) | README says unfinished and meant for team use only |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Deep learning 3D point cloud detection for the radar station: lessons learned](https://bbs.robomaster.com/article/2257277) | article | Tries CenterPillars on distant robots that return only a few LiDAR points. Trained on 20,000 simulated Mid-70 and HAP frames made in Godot from about 210 robot models. Transferred poorly to real data; lists causes and next steps. | NEXT E (Xi'an University of Technology) · 2027 · CC BY-NC-SA 4.0 | No code link; source only on request to the author |
| [Synthetic dataset generator for the changed RM2027 armor plates](https://bbs.robomaster.com/article/2260914) | tool | Godot tool that renders robots and fields with swappable armor art and exports YOLO boxes or segmentation masks. Has 190 robot models. Adding synthetic data raised base IoU but lowered other classes. Not yet tested on real 2027 plates. | NEXT E (Xi'an University of Technology) · 2027 · CC BY-NC-SA 4.0 (post) | [GitHub repo (generator)](https://github.com/DecayInPathos/27-NEXT-SIMULATED--DATASET) · [Baidu Pan (code NEXT)](https://pan.baidu.com/s/1G5RdoUNipsgG-QR4V4_pKg?pwd=NEXT) · [Baidu Pan (code NEXT) 2](https://pan.baidu.com/s/1ZdX8mt-5QTzOUcvUYkL_Pg?pwd=NEXT) |
| [Radar26: RM2026 radar station with three-stage YOLOv11 and height-layer mapping](https://github.com/Nidhogg-max/Radar26) | code | Python radar station for Hikrobot or USB cameras. Detects car, armor, then number; tracks with Kalman and Hungarian matching; maps three height layers. Predicts where hidden robots are, sends data over serial, has training scripts. | NEXT E (Xi'an University of Technology) · 2026 · Apache-2.0 | [Repo notes](../../notes/repos/nidhogg-max-radar26.md) · README says to supply your own trained model files |
| [NEXT E 2024 auto-aim system (ROS2, based on rm_vision)](https://github.com/NEXT-E-Vision/autoaim_nexte_2024) | code | ROS2 Humble stack based on rm_vision with a rewritten USB-CDC serial module, plus added ballistic solving with air drag, armor plate selection and fire-angle thresholds. Uses MV-CS016 or MV-CA013 cameras. Archived. | NEXT E (Xi'an University of Technology) · 2024 · MIT | [rm_vision (upstream project)](https://gitlab.com/rm_vision) |
| [NEXT-E ROS 2 vision packages for auto-aim and power rune (unfinished)](https://github.com/NEXT-E-Vision/ne_vision) | code | C++ ROS 2 packages for detection, tracking, trajectory compensation, serial I/O and launch, with a video simulation mode and tuning tips. The README warns that the code is still in development and not usable as is. | NEXT E (Xi'an University of Technology) · Apache-2.0 |  |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [NEXT-E sentry navigation stack with Point-LIO, ROG-Map, ESDF and MPC](https://github.com/XAUT-NEXT-E-Robotics-Team/ne_sentry_nav) | code | ROS 2 Humble code for a Livox MID360. Point-LIO feeds a rolling 3D map, then height and density checks make a 2D obstacle grid. Readme covers perception only. Planner and SE2 MPC folders are included, plus a JPS planner derivation. | NEXT E (Xi'an University of Technology) · 2026 | [Repo notes](../../notes/repos/xaut-next-e-robotics-team-ne-sentry-nav.md) · [Main config (YAML)](https://github.com/XAUT-NEXT-E-Robotics-Team/ne_sentry_nav/blob/main/ne_nav_config.yaml) · [Global planner](https://github.com/XAUT-NEXT-E-Robotics-Team/ne_sentry_nav/tree/main/ne_global_planner) · [SE2 MPC controller](https://github.com/XAUT-NEXT-E-Robotics-Team/ne_sentry_nav/tree/main/ne_se2_mpc) · [ESDF builder](https://github.com/XAUT-NEXT-E-Robotics-Team/ne_sentry_nav/tree/main/ne_esdf_builder) · [JPS planner optimization derivation](https://github.com/XAUT-NEXT-E-Robotics-Team/ne_sentry_nav/blob/main/docs/jps_planner_optimization_derivation.md) · [Perception front end notes](https://github.com/XAUT-NEXT-E-Robotics-Team/ne_sentry_nav/blob/main/docs/perception_frontend.md) · if the link fails, open it from the wiki menu |

## Strategy and gameplay

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Drone pilot safety and operation handbook by NEXT-E (April 2026)](https://github.com/0130zky/RoboMasterLuftroboter/blob/main/%E6%97%A0%E4%BA%BA%E6%9C%BA%E6%93%8D%E4%BD%9C%E6%89%8B%E6%89%8B%E5%86%8C.docx) | manual | Word handbook for new pilots by the team's 2026 drone pilot. Covers the ET16S transmitter, preflight and battery checks, takeoff, hover, landing, control mapping, in-flight faults, safety and flight controller tuning. | NEXT E (Xi'an University of Technology) · 2026 | [Handbook (Word, 6 MB) (DOCX)](https://raw.githubusercontent.com/0130zky/RoboMasterLuftroboter/main/%E6%97%A0%E4%BA%BA%E6%9C%BA%E6%93%8D%E4%BD%9C%E6%89%8B%E6%89%8B%E5%86%8C.docx) · [GitHub](https://github.com/0130zky/RoboMasterLuftroboter) |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [NEXT-E vision group training plan for the 2025 season](https://www.cnblogs.com/ziyulab/p/18428150) | article | One-page schedule with homework for 27 September to 1 December: Ubuntu and CMake setup by livestream, a month of C++, then a month of OpenCV ending in a detection and positioning project. ROS 2 and core vision algorithms are tentative, for winter break. | NEXT E (Xi'an University of Technology) · 2025 | [Vision group intro and summer self-study guide](https://www.cnblogs.com/ziyulab/p/18323951) |
| [Xi'an University of Technology NEXT E: RMUC 2024 season plan](https://bbs.robomaster.com/article/9573) | PDF | The team's season planning document for RMUC 2024, released as a single PDF. | NEXT E (Xi'an University of Technology) · 2024 | [English notes](../../notes/pdfs/team-admin/xi-an-university-of-technology-next-e-rmuc-2024-season-plan.md) · [Season plan (PDF)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/11/173157ogjvazjdy1zubjqz.attach/西安理工大学NEXT%20E规划文档.pdf) |
| [NEXT-E (Xi'an Univ. of Technology) 2023 online recruiting session, 86 min](https://www.bilibili.com/video/BV1YD4y1k7wo) | video | 86-minute video of the team's online information session for 2023 season recruiting, posted October 2022. The video page has no description and links no slides or other material. | NEXT E (Xi'an University of Technology) · 2023 | [2024 recruiting promo](https://www.bilibili.com/video/BV1f14y1r7bx) |

## Software tools

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [NEXT-E nrt: command-line generator for ROS 2 packages](https://github.com/XAUT-NEXT-E-Robotics-Team/ne_vision_nrt) | tool | Small Python command-line tool, installed with pip as nexte-ros2-tool. The command 'nrt rapc' plus a package name generates a new project. The README documents only that one command. | NEXT E (Xi'an University of Technology) · GPL-3.0 |  |

## Community

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [NEXT-E team site with vision, embedded and mechanical training docs](https://xaut-next-e-robotics-team.github.io/) | wiki | Team docs site with separate training sections for the algorithm, control and mechanical groups, plus a blog. Links to manuals for the team's ne_vision auto-aim code and NECCL embedded component library. The team profile is still a stub. | NEXT E (Xi'an University of Technology) | [Algorithm group training](https://xaut-next-e-robotics-team.github.io/docs/algorithm_group_tuition/) · [Control group training](https://xaut-next-e-robotics-team.github.io/docs/control_group_tuition/) · [Mechanical group training](https://xaut-next-e-robotics-team.github.io/docs/machine_group_tuition/) · [ne_vision auto-aim docs](https://ne-vision-doc.readthedocs.io/) · [NECCL embedded library docs](https://neccl-doc.readthedocs.io/) |
