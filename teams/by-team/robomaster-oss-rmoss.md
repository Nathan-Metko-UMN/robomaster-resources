<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# RoboMaster OSS (RMOSS)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 7 links · China

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [MindVision USB3 camera driver for ROS 2 (RoboMaster-OSS)](https://github.com/robomaster-oss/rmoss_mindvision_driver) | code | C++ ROS 2 Humble node for MindVision USB 3.0 industrial cameras, built on the rmoss_cam package. Includes a launch file and camera configs. Needs rmoss_interfaces, rmoss_core, OpenCV 4 and git-lfs. | RoboMaster OSS (RMOSS) · Apache-2.0 | [rmoss_core (dependency, contains rmoss_cam)](https://github.com/robomaster-oss/rmoss_core) · [rmoss_interfaces (dependency)](https://github.com/robomaster-oss/rmoss_interfaces) |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Gazebo simulator for the RoboMaster AI Challenge 2019 (ROS 2 Humble)](https://github.com/robomaster-oss/rmua19_gazebo_simulator) | code | Gazebo Fortress world with mecanum robots carrying a gimbal camera and RPLIDAR A2, plus a simple 1v1 mode with a referee script. The field has only outer walls, and the shooting plugin has a known bug that can crash Gazebo. | RoboMaster OSS (RMOSS) · 2019 · Apache-2.0 | [Repo notes](../../notes/repos/robomaster-oss-rmua19-gazebo-simulator.md) · [Repo notes: rmoss_gz_resources](../../notes/repos/robomaster-oss-rmoss-gz-resources.md) · [Repo notes: rmoss_gazebo](../../notes/repos/robomaster-oss-rmoss-gazebo.md) · [Robot models (rmoss_gz_resources)](https://github.com/robomaster-oss/rmoss_gz_resources) · [Gazebo plugins (rmoss_gazebo)](https://github.com/robomaster-oss/rmoss_gazebo) |
| [RMOSS Gazebo models: armor plates, referee modules, projectiles, robot](https://github.com/robomaster-oss/rmoss_gz_resources) | code | SDF models for the rmoss_gazebo simulator, built with xmacro: 2021 and 2022 armor, light bar, speed monitor and video link modules, 17 mm and 42 mm projectiles, and the 2019 AI Challenge mecanum robot. Control plugins are separate. | RoboMaster OSS (RMOSS) | [Repo notes](../../notes/repos/robomaster-oss-rmoss-gz-resources.md) · [Repo notes: rmoss_gazebo](../../notes/repos/robomaster-oss-rmoss-gazebo.md) · [RMOSS Gazebo modeling guide](https://robomaster-oss.github.io/rmoss_tutorials/#/developer_guides/rmoss_gazebo_modeling) · [rmoss_gazebo simulator](https://github.com/robomaster-oss/rmoss_gazebo) · [GitHub](https://github.com/SMBU-PolarBear-Robotics-Team/rmoss_gz_resources) · [xmacro tool](https://github.com/gezp/xmacro) |
| [rmoss_gazebo: RoboMaster OSS plugins and interfaces for Gazebo (ROS 2)](https://github.com/robomaster-oss/rmoss_gazebo) | code | Gazebo plugins, a robot base interface that mimics part of the MCU, and a camera interface for ROS 2 Jazzy with Gazebo Harmonic. Needs rmoss_interfaces and the separate rmoss_gz_resources repo, which holds robot and field SDF models. | RoboMaster OSS (RMOSS) · Apache-2.0 | [Repo notes](../../notes/repos/robomaster-oss-rmoss-gazebo.md) · [Repo notes: rmoss_gz_resources](../../notes/repos/robomaster-oss-rmoss-gz-resources.md) · [Repo notes: rmua19_gazebo_simulator](../../notes/repos/robomaster-oss-rmua19-gazebo-simulator.md) · [SDF model resources](https://github.com/robomaster-oss/rmoss_gz_resources) · [AI Challenge 2019 simulator built on it](https://github.com/robomaster-oss/rmua19_gazebo_simulator) · [GitHub](https://github.com/robomaster-oss/rmoss_gazebo/tree/humble) · [Robot and field models (rmoss_gz_resources)](https://github.com/robomaster-oss/rmoss_gz_resources.git) · [ROS interfaces dependency (rmoss_interfaces)](https://github.com/robomaster-oss/rmoss_interfaces) |
| [RMUC 2021 field simulator for Ignition Gazebo and ROS 2](https://github.com/robomaster-oss/rmuc21_ignition_simulator) | code | Simplified RMUC 2021 field with two infantry robots, keyboard control and a gimbal camera on a ROS 2 topic. No base, outpost, power rune or textures. README lists ROS 2 Galactic and Ignition Edifice; needs four sibling repos. | RoboMaster OSS (RMOSS) · 2021 · MIT | [Forum post](https://bbs.robomaster.com/article/7779) |

## Learning paths

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Chinese-English table of common RoboMaster terms (2019)](https://robomaster-oss.github.io/rmoss_tutorials/developer_guides/rm_terms.md) `EN` | article | Short lookup tables pairing Chinese terms with English names and code abbreviations. Covers robot types and ID numbers, game terms such as barrel heat and buffer energy, field parts and robot parts. Field names date from 2019. | RoboMaster OSS (RMOSS) · 2019 | [RMOSS docs home](https://robomaster-oss.github.io/rmoss_tutorials/) |

## Community

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RoboMaster OSS docs: ROS 2 design, camera choice and learning links](https://robomaster-oss.github.io/rmoss_tutorials/) | wiki | Docs for the RMOSS open-source ROS 2 stack: project overview, design patterns, Ignition simulation modeling, coding rules, a camera selection guide, and ROS 2 and CMake resource pages. The tutorials section is still marked TODO. | RoboMaster OSS (RMOSS) · 2023 · MIT | [Camera selection guide (Markdown)](https://robomaster-oss.github.io/rmoss_tutorials/resource/camera_selection.md) · [Source repo](https://github.com/robomaster-oss/rmoss_tutorials) |
