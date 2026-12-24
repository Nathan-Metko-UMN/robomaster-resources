<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# ITL (Civil Aviation University of China)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 16 links · China

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Homemade energy unit exchange station for engineer practice](https://www.bilibili.com/video/BV1gNrKBzEZu) | video | 25-second clip of an exchange station copy that the team's trainee mechanical group built after rulebook V1.1 came out. Shows the result only; no files are linked. | ITL (Civil Aviation University of China) · 2026 |  |

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Split 3D-printed holder under 16 g for DJI TB-series batteries](https://bbs.robomaster.com/article/1316675) | CAD | For drones on older TB packs; the team found the official holder too heavy and its switch underrated. Two PLA halves, three M3 screws each, with copper contacts fixed by 502 super glue, plus a strap. STEP files. The 16 g excludes the mounting plate. | ITL (Civil Aviation University of China) · 2026 · CC BY-NC-SA 4.0 | [ZIP](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/8626bd1e2e57434ca30abd133001a5581766844213973/%E8%BD%BB%E9%87%8F%E5%8C%96%E7%94%B5%E6%B1%A0%E6%9E%B6.zip) · [ZIP 2](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/8626bd1e2e57434ca30abd133001a5581766844213973/轻量化电池架.zip) |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [ITL 2025 sentry firmware (STM32, Keil project)](https://github.com/RM-ITL/RM_ITL_Sentry_auto) | code | CubeMX and Keil project with separate tasks for chassis, gimbal, shooter, IMU, referee link and fault detection. Its inner README still describes an infantry robot: mecanum chassis, spin mode, auto-aim serial input and supercap support. | ITL (Civil Aviation University of China) · 2025 |  |
| [ITL infantry robot firmware (October 2025, work in progress)](https://github.com/RM-ITL/ITL_infantry_new10.2) | code | STM32 firmware in C for a new infantry robot, as a CubeMX and Keil project with separate task, application and component folders. The CubeMX file is named hero.ioc. The README warns that the pitch axis still has problems. | ITL (Civil Aviation University of China) |  |
| [ITL ROS 2 drivers for Hikrobot camera, Livox LiDAR and DM IMU](https://github.com/RM-ITL/ros2_drivers) | code | One ROS 2 source tree with a Hikrobot MVS camera package, a Livox LiDAR driver and a DM IMU package. The README is one line with no setup steps. | ITL (Civil Aviation University of China) | [Package source folder](https://github.com/RM-ITL/ros2_drivers/tree/main/src) |
| [Motor test projects in C, including the Damiao DM4310](https://github.com/RM-ITL/RM_Motor) | code | Separate C test projects in folders named DM, GQ and LK motor test. The Damiao 4310 example was added in June 2025 and built with the EIDE extension for VS Code. The README is only a short change note. | ITL (Civil Aviation University of China) |  |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Auto-aim training notes, from detection to the ROS2 node pipeline](https://github.com/RM-ITL/aim-training-system) | course | Study notes in a set reading order: project overview, detection, corner points, PnP solving, target tracking, planner and shooter, hardware I/O, then the ROS2 node pipeline and the auto-aim parameter file. One folder per stage. | ITL (Civil Aviation University of China) · 2026 |  |
| [ITL_Vision: shared ROS2 vision framework for all robot types](https://github.com/qwq9966qwq/ITL_Auto_aim_2026) | code | ROS2 Humble nodes over C++ modules adapted from Tongji SuperPower's 2025 auto-aim. Covers armor, power rune and dart guide-light aiming, with YOLO detectors on OpenVINO and configs for infantry, hero, sentry, dart and drone. | ITL (Civil Aviation University of China) · 2026 | [Repo notes](../../notes/repos/qwq9966qwq-itl-auto-aim-2026.md) |
| [RM2026 LiDAR-assisted hero lob-shot aiming (simulation only)](https://bbs.robomaster.com/article/1883342) | code | LiDAR relocalization (Point-LIO, small_gicp) gives the hero pose, then yaw and pitch are solved for lob shots at a known target. Tested only in Gazebo, not on a robot. Lists failure cases such as yaw error after hard motion. | ITL (Civil Aviation University of China) · 2026 · CC BY-NC-SA 4.0 | [GitHub code](https://github.com/qwq9966qwq/ITL_Hero_Shoot) · [Demo video (Bilibili)](https://www.bilibili.com/video/BV1spDeBAEHx/?spm_id_from=333.1387.upload.video_card.click) · [Bilibili video](https://www.bilibili.com/video/BV1spDeBAEHx/) |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [ITL sentry navigation and decision workspace with RMUL 2027 simulation](https://github.com/RM-ITL/ITL_SentryNav) | code | ROS 2 Humble stack for a MID360: Point-LIO, small_gicp relocalization, terrain analysis, and Nav2 with MPPI and Smac2D. Adds a 2027 referee serial driver, a decision engine and a 3v3 simulator. Detailed team docs are not public. | ITL (Civil Aviation University of China) · 2027 | [Repo notes](../../notes/repos/rm-itl-itl-sentrynav.md) |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Civil Aviation University of China team rules: mechanical, naming and wiring standards](https://bbs.robomaster.com/wiki/24969388/997969) | article | Explains the switch from fixed clock-in hours to progress-based review. Four PDFs attached: mechanical group work standard, file and part naming rules, wiring standard, and training and assessment of trainee members. | ITL (Civil Aviation University of China) · 2026 · CC BY-NC-ND 4.0 | [PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/8573db964e3747758e8333015820bc701764226011860/1_机械组工作规范.pdf) · [PDF 2](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/ba1c3cd015e04d8d82082d363c1b925f1764226032093/机械组文件及其零件命名规范.pdf) · [PDF 3](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7dcffe1aaea0442c9fdad4a4da2e8b951764226035127/走线规范.pdf) · [PDF 4](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/67f944f0ec3841c68104343c77e0580e1764226100376/2025年中国民航大学ITL战队机械组预备队员培训及其考核方法.pdf) |
| [Civil Aviation University of China (ITL team): 5 mechanical training videos](https://bbs.robomaster.com/wiki/2871763/119304) | course | Bilibili playlist of 5 mechanical training videos, posted on the team's own channel. | ITL (Civil Aviation University of China) · 2025 | [Bilibili](https://www.bilibili.com/video/BV1qtqWYaERe) · [Bilibili 2](https://www.bilibili.com/video/BV16K6FYgEVU) · [Bilibili 3](https://www.bilibili.com/video/BV1zK6FYgE4B) · [Bilibili 4](https://www.bilibili.com/video/BV1Ebz4YjEHD) · [Bilibili 5](https://www.bilibili.com/video/BV1oxzoYfEKe) · [Bilibili video](https://space.bilibili.com/2075522539/channel/collectiondetail?sid=4269209) |
| [Civil Aviation University of China infantry racing and smart shooting plan, RMUT 2022](https://bbs.robomaster.com/article/8787) | PDF | PDF season plan for the infantry racing and smart shooting event in the 2022 single-event contests (RMUT). | ITL (Civil Aviation University of China) · 2022 | [English notes](../../notes/pdfs/team-admin/civil-aviation-university-of-china-itl-team-infantry-season-plan-2022.md) · [PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202201/10/120024xcas1low4871lluc.attach/中国民航大学%2B%20因特雷%2B步兵竞速与智能射击%2B赛季规划.pdf) |
| [ITL embedded group assessment: answer code](https://github.com/RM-ITL/ITL_ElectronicControl_Examine) | code | Answer code for the team's embedded control assessment, with folders for assessments 1 and 2 in an STM32 CubeMX and Keil project. The project file name points to CAN, PWM and key input exercises. No README and no task text at the top level. | ITL (Civil Aviation University of China) |  |

## Teams

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [CAUC ITL team channel and mechanical training on Bilibili](https://space.bilibili.com/2075522539) | community | Civil Aviation University of China team from Tianjin. Has a five-video mechanical course on standard parts, CAD tools and arm homework reviews, plus swerve module assembly and an omni-wheel infantry build. | ITL (Civil Aviation University of China) | [Mechanical training collection](https://space.bilibili.com/2075522539/channel/collectiondetail?sid=4269209) · [Bilibili](https://www.bilibili.com/video/BV1qtqWYaERe/) · [Building an omni-wheel infantry](https://www.bilibili.com/video/BV1NR4y167ap/) |
| [CAUC ITL team GitHub: auto-aim, firmware and sentry navigation](https://github.com/RM-ITL) | code | 13 public repos: auto-aim, sentry and infantry firmware, sentry navigation, ROS 2 sensor drivers, motor test code, auto-aim training material, and answers to the control group's assessment tasks. | ITL (Civil Aviation University of China) | [Repo notes](../../notes/repos/rm-itl-itl-sentrynav.md) · [Sentry firmware](https://github.com/RM-ITL/RM_ITL_Sentry_auto) · [Infantry firmware](https://github.com/RM-ITL/ITL_infantry_new10.2) · [Sentry navigation](https://github.com/RM-ITL/ITL_SentryNav) · [ROS 2 sensor drivers](https://github.com/RM-ITL/ros2_drivers) · [Auto-aim training material](https://github.com/RM-ITL/aim-training-system) · [Control group assessment answers](https://github.com/RM-ITL/ITL_ElectronicControl_Examine) |
