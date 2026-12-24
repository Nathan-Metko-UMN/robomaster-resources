<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# New Legends (Ningbo University of Technology)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 10 links · China

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RM2022 infantry technical report and drawings from New Legends](https://bbs.robomaster.com/article/9060) | report | Infantry robot technical report and drawings, shared through Baidu Pan because the forum upload failed. The post itself gives no design details. | New Legends (Ningbo University of Technology) · 2022 | [Baidu Pan (code 1121)](https://pan.baidu.com/s/1IMGlMWuFkXHYBrBdwR9ALw) |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [New Legends sentry chassis repo for the DJI Type C board (README covers 2022 infantry)](https://github.com/edelweissf/RoboMaster-sentry-chassis) | code | FreeRTOS C code. The repo is named for a sentry chassis, but its README describes the team's 2022 infantry: task list, CAN IDs, calibration and key map. UI and supercap control are listed as unfinished. | New Legends (Ningbo University of Technology) |  |
| [New Legends sentry gimbal board firmware (RoboMaster C board)](https://github.com/ailover218/RoboMaster-sentry-gimbal) | code | Keil and CubeMX project with FreeRTOS. The README was carried over from the team's 2022 infantry code: it lists tasks, CAN IDs, wiring, calibration and controls, and marks UI, power and heat limits as unfinished. | New Legends (Ningbo University of Technology) |  |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Ningbo University of Technology 2025 auto-aim for sentry and infantry](https://github.com/crabxia/nbut2025_vision) | code | ROS 2 Humble auto-aim based on the FYT2024 vision project, with changed serial code and rune model plus a Hikvision camera driver. README reports 8-10 cm ranging error at 5 m and about 80 fps, but weak fire control on spinning targets. | New Legends (Ningbo University of Technology) · 2025 · Apache-2.0 | [Repo notes](../../notes/repos/crabxia-nbut2025-vision.md) |
| [Ningbo University of Technology hero auto-aim with video and virtual serial test mode](https://github.com/October-Vision/NBUT_Hero_AIM) | code | C++ CMake project for a hero robot. Input can be a Daheng or Hikvision camera, a video file or an image sequence. Falls back to a virtual serial port with zeroed IMU data, so it runs without a robot. Has a WSL install guide. | New Legends (Ningbo University of Technology) · 2025 |  |
| [Newlegends RM2025 dart auto-aim code](https://github.com/October-Vision/Newlegends_Dart) | code | C++ CMake project for dart aiming in the 2025 season, with source and config folders. Published as a single commit; the README is only a title, so expect to read the code to learn the method and hardware. | New Legends (Ningbo University of Technology) · 2025 · MIT |  |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [NBUT 2025 sentry navigation workspace (ROS 2 Nav2)](https://github.com/crabxia/nbut2025_sentery_nav) | code | ROS 2 Humble sentry workspace adapted from SMBU PolarBear's pb2025_sentry_nav. Point-LIO odometry, small_gicp relocalization, CMU terrain analysis. README lists launch commands and changes made, and says relocalization can drift. | New Legends (Ningbo University of Technology) · 2025 · Apache-2.0 | [Upstream pb2025_sentry_nav](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_nav) |
| [ROS 2 serial node linking sentry navigation to the MCU](https://github.com/crabxia/nbut2025_serial) | code | C++ node that sends navigation output to the lower controller and receives referee system state over serial. README documents the frame layout (0x5A start byte, CRC8 header check). Needs a separate interfaces package. | New Legends (Ningbo University of Technology) · 2025 · Apache-2.0 | [Reference project: standard_robot_pp_ros2 (SMBU...](https://github.com/SMBU-PolarBear-Robotics-Team/standard_robot_pp_ros2) |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [First-year team reflections: finding information and managing members](https://bbs.robomaster.com/article/6809) | article | A new team's project manager describes scarce competition information, early trouble adopting ONES (project tracking software), work stalling during exams, and how visits to a nearby experienced team helped. | New Legends (Ningbo University of Technology) · 2020 |  |
| [RMUC 2022 season plan: Ningbo University of Technology New Legends](https://bbs.robomaster.com/article/8689) | PDF | The first season plan this recently founded team has published. The PDF combines input from all members; the team credits ideas shared by other teams. | New Legends (Ningbo University of Technology) · 2022 | [English notes](../../notes/pdfs/team-admin/new-legends-ningbo-university-of-technology-rmuc-2022-season-plan.md) · [Season plan (PDF)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/02/130058w8brrp808mc5qpgg.attach/宁波工程学院New%20Legends规划文档.pdf) |
