<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# DragonBot (Zhejiang Sci-Tech University)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 16 links · China

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RM2025 drone plan with flight controller and motor comparison](https://bbs.robomaster.com/wiki/2436481/113467) | article | Compares Pixhawk with DJI A3/N3 flight controllers, Guidance with optical flow and Mid-360, and Hobbywing, T-Motor and Langyu motors. Picks N3, Guidance and Langyu 7210 under a 13 kg limit. Also covers frame, gimbal, auto-aim computer and schedule. | DragonBot (Zhejiang Sci-Tech University) · 2025 |  |
| [RM2025 engineer robot plan from Zhejiang Sci-Tech University](https://bbs.robomaster.com/wiki/2436481/113469) | article | Longest chapter of the team's season plan. Works from the 2025 changes (new terrain, 15-degree gold ore offset, automatic and semi-automatic exchange bonuses, no custom controller size limit) to engineer design needs. | DragonBot (Zhejiang Sci-Tech University) · 2025 · CC BY 4.0 |  |
| [RM2025 hero robot plan from Zhejiang Sci-Tech University](https://bbs.robomaster.com/wiki/2436481/113470) | article | Explains why the team ranks long-range lob shots first for its 2025 hero. Looks at deployment mode with chassis power cut, suspension shake while firing, the 43-degree slope and tunnel size limits. | DragonBot (Zhejiang Sci-Tech University) · 2025 · CC BY 4.0 |  |
| [RM2025 infantry robot plan from Zhejiang Sci-Tech University](https://bbs.robomaster.com/wiki/2436481/113471) | article | Turns the 2025 rules into infantry design needs: climbing 200 mm and 300 mm steps, fitting a 550 x 450 mm tunnel, a 25 m/s muzzle speed cap and a limited chassis energy budget per round. | DragonBot (Zhejiang Sci-Tech University) · 2025 · CC BY 4.0 |  |
| [RM2025 plan for a first dart system](https://bbs.robomaster.com/wiki/2436481/113466) | article | Plan by a team building darts for the first time. Covers why purely mechanical launchers no longer work, the 15 s gate window, target priorities, and a geared yaw base with direct motor drive. | DragonBot (Zhejiang Sci-Tech University) · 2025 · CC BY 4.0 |  |
| [RMUL 2022 3v3 sentry robot SolidWorks model](https://github.com/wu-shidong/ZSTU_RoboMaster2022_Sentry_Mechanism) | CAD | SolidWorks files for a 2022 University League sentry, version 2.5.2. Has the top assembly plus folders for the gimbal, ammo feed, drive unit, referee system and parts. No written design notes. | DragonBot (Zhejiang Sci-Tech University) · 2022 |  |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RM2025 operator UI and custom controller plan](https://bbs.robomaster.com/wiki/2436481/113463) | article | Plans to send slow-changing UI data less often to save link bandwidth, and to simplify the drawing library. Also compares other schools' custom controllers, including a 72 RMB design using rotary encoders. | DragonBot (Zhejiang Sci-Tech University) · 2025 · CC BY 4.0 |  |
| [Starter infantry firmware for RM2024 3v3 (Zhejiang Sci-Tech University)](https://github.com/wu-shidong/ZSTU_RoboMaster_Infantry_3V3_2024) | code | Early V1.3 snapshot in C whose README lists only LED blink and remote control reception. Useful mainly as a layered Keil project skeleton. The repo also holds the Chinese Type C board tutorial PDF. | DragonBot (Zhejiang Sci-Tech University) · 2024 |  |
| [Zhejiang Sci-Tech University 2023 balancing infantry V1 firmware](https://github.com/wu-shidong/ZSTU_RoboMaster2023_Balancing-infantryV1_Program) | code | First-version C firmware for a balancing infantry built for the 2023 University League (RMUL). Includes the Keil MDK project, STM32CubeMX .ioc file, and application, bsp and component folders. The README gives no control details. | DragonBot (Zhejiang Sci-Tech University) · 2023 |  |
| [ZSTU 2023 RMUL sentry firmware (STM32F4, FreeRTOS)](https://github.com/wu-shidong/ZSTU_RoboMaster2023_Auto-Sentry_Program) | code | Control code for a sentry in the 2023 University League 3v3, adapted from the team's infantry code. Keil MDK-ARM V5 project using STM32Cube F4 V1.21.1 and FreeRTOS 10.0.1. The README covers only the software versions. | DragonBot (Zhejiang Sci-Tech University) · 2023 |  |
| [Zhejiang Sci-Tech University infantry firmware for the RMUL 2021 1v1 match](https://github.com/ZSTU-Robotics/ZSTU_RoboMaster_Infantry_1V1_2021) | code | Infantry robot code in C for the University League infantry duel. STM32F4 with FreeRTOS 10.0.1, built in Keil MDK V5, split into application, bsp and components folders. README lists only the toolchain versions. | DragonBot (Zhejiang Sci-Tech University) · 2021 | [GitHub](https://github.com/fan-ziqi/ZSTU_RoboMaster_Infantry_1V1_2021) |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RM2025 radar station plan and open-source survey](https://bbs.robomaster.com/wiki/2436481/113465) | article | Lists LiDAR plus camera, camera-only and ultrasonic options and sums up open-source radar work from four universities. Plans a ROS 2 system with a Mid-70 LiDAR, MindVision camera, YOLOv8 and SORT tracking. Has a timeline and parts prices, no results. | DragonBot (Zhejiang Sci-Tech University) · 2025 |  |
| [C++ auto-aim code from Zhejiang Sci-Tech University](https://github.com/ZSTU-Robotics/cv) | code | C++ CMake auto-aim project uploaded in April 2023, with init and start scripts and an SVM model file named for the rune (windcar). The README has only the two script commands, so expect to read the source. | DragonBot (Zhejiang Sci-Tech University) · GPL-3.0 |  |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Qiantangjiao 2025 resource review and budget by robot](https://bbs.robomaster.com/wiki/2436481/113487) | article | Breaks down last season's spend of about 60,000 RMB, half on robots and travel, half on reusable equipment, and losses from poor parts tracking and 3D printer downtime. Lists 2025 funding and resources and a 204,000 RMB budget by robot. | DragonBot (Zhejiang Sci-Tech University) · 2025 | [Team budget (XLSX)](https://bbs-web-static.robomaster.com/bbs-prod/80edce0694f64f2abef7df70a0b99ef1/团队预算.xlsx) |
| [Zhejiang Sci-Tech University RM2025 season plan](https://bbs.robomaster.com/wiki/2436481) | wiki | 33-page plan from a young team moving from RMUL to RMUC. Covers a 2024 review, rule analysis, a plan per robot, staffing, team rules and sponsorship, with schedule and budget spreadsheets attached. | DragonBot (Zhejiang Sci-Tech University) · 2025 · CC BY 4.0 | [Schedule (XLSX)](https://bbs-web-static.robomaster.com/bbs-prod/81b6b1bc669e44deaa27ec47bc15326c/进度安排.xlsx) · [Team budget (XLSX)](https://bbs-web-static.robomaster.com/bbs-prod/80edce0694f64f2abef7df70a0b99ef1/团队预算.xlsx) · [2024 season review](https://bbs.robomaster.com/wiki/2436481/113490) · [2025 rule analysis](https://bbs.robomaster.com/wiki/2436481/113474) · [Sentry plan](https://bbs.robomaster.com/wiki/2436481/113468) · [Team structure and roles](https://bbs.robomaster.com/wiki/2436481/113488) |

## Community

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [DragonBot new-member handbook: vision, control and hardware basics](https://docs.015609.best/get-started/) | wiki | New-member handbook. The algorithm track covers Linux, Python, C++, OpenCV, camera calibration, YOLO, ROS, URDF and Docker, with 14 tasks. The hardware page goes from STM32F103 basics to PCB and power board design. | DragonBot (Zhejiang Sci-Tech University) | [Algorithm track](https://docs.015609.best/algorithm/) · [Advanced control track](https://docs.015609.best/senior-control/) · [Hardware track](https://docs.015609.best/hardware/) · [Control video series](https://space.bilibili.com/337732684/lists/1043942) |
