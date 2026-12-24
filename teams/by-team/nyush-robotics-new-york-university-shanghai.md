<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# NYUSH Robotics (New York University Shanghai)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 13 links · China

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [C board CAN diagnosis tool for Damiao motors](https://github.com/NYUSH-Robotics-Club/rm-cboard-control/tree/Diagnosis) | tool | Turns a RoboMaster C board and ST-Link into a two-channel CAN debugger over RTT. Logs raw frames, sends single test frames, reads Damiao motor IDs and parameters, counts errors, exports JSON. Web page or terminal; starts listen-only. | NYUSH Robotics (New York University Shanghai) | [Repo notes: motor-can-debug](../../notes/repos/nyush-robotics-club-motor-can-debug.md) · [Wiring, build and usage guide](https://github.com/NYUSH-Robotics-Club/rm-cboard-control/blob/Diagnosis/docs/diagnosis.md) · [Motor CAN debugging skill for AI coding agents](https://github.com/NYUSH-Robotics-Club/motor-can-debug) |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [NYU Shanghai robot firmware based on basic_framework, English docs](https://github.com/AlanZhu2006/nyush_rm_control) `EN` | code | STM32F407 (Type C board) FreeRTOS firmware for infantry and sentry; the hero file is unfinished. No power or barrel heat limits. English guides cover setup, flashing, and GM6020/C620 CAN. | NYUSH Robotics (New York University Shanghai) · 2026 · MIT | [Repo notes: basic_framework](../../notes/repos/hnuyuelurm-basic-framework.md) · [Code tour](../../notes/code-tours/alanzhu2006-nyush-rm-control.md) · [Original framework: HNU YueLu basic_framework](https://github.com/HNUYueLuRM/basic_framework) |
| [NYU Shanghai C board firmware for infantry and swerve sentry](https://github.com/NYUSH-Robotics-Club/rm-cboard-control) `EN` | code | STM32F407 firmware on FreeRTOS with build targets for a standard infantry and a swerve sentry. Builds with CMake and Ninja on Windows, macOS or Linux. Has host-side tests and docs on architecture, message center and vision protocol. | NYUSH Robotics (New York University Shanghai) |  |
| [NYU Shanghai dart control firmware with OpenMV light detection](https://github.com/NYUSH-Robotics-Club/Dart-control) | code | Bare-metal STM32G431 firmware that steers a dart with four PWM servos using PID on the target's pixel position. Also has a green light detector for an STM32H743 with OV2640 camera, plus the OpenMV v5.0.1 flash image. | NYUSH Robotics (New York University Shanghai) |  |
| [NYU Shanghai infantry firmware for the RoboMaster C board](https://github.com/NYUSH-Robotics-Club/robomaster-control) `EN` | code | Prototype STM32F407 firmware in application, module and hardware layers with publish-subscribe messaging. English docs cover setup, CAN motor communication and the Seasky vision protocol. Builds with CMake and Ninja. Archived in 2026. | NYUSH Robotics (New York University Shanghai) · 2026 | [Setup guide](https://github.com/NYUSH-Robotics-Club/robomaster-control/blob/main/docs/tutorials/setup-guide.md) · [Architecture overview](https://github.com/NYUSH-Robotics-Club/robomaster-control/blob/main/docs/architecture.md) · [Vision protocol (Seasky)](https://github.com/NYUSH-Robotics-Club/robomaster-control/blob/main/docs/vision-protocol.md) · [CAN communication tutorial](https://github.com/NYUSH-Robotics-Club/robomaster-control/blob/main/docs/tutorials/can.md) |
| [NYU Shanghai infantry and sentry firmware for the RoboMaster C board](https://github.com/ys7688-code/John_Shao-repository-2) `EN` | code | STM32F407 firmware with infantry_standard and sentry_swerve builds, using CMake, Ninja and OpenOCD. Has a publish/subscribe message center, Seasky USB vision protocol and host tests. Startup is still bare-metal, not FreeRTOS. | NYUSH Robotics (New York University Shanghai) | [Documentation index](https://github.com/ys7688-code/John_Shao-repository-2/blob/main/docs/README.md) · [Quick start](https://github.com/ys7688-code/John_Shao-repository-2/blob/main/docs/quickstart.md) |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [NYU Robotics radar station: Mid-360 LiDAR and camera fusion in ROS 2](https://github.com/AlanZhu2006/LIDAR_Station) `EN` | code | ROS 2 Humble stack that tracks opponent robots with a Livox Mid-360 and a Hikvision camera: FAST-LIO field map, camera detection, Kalman fusion. Built on T-DT's 2024 radar. Camera calibration needs a separate NYUSH repo. | NYUSH Robotics (New York University Shanghai) · 2026 · MIT | [Code tour](../../notes/code-tours/alanzhu2006-lidar-station.md) |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [NYU Shanghai RoboMaster sentry navigation and decision stack](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry) `EN` | code | ROS 2 Humble sentry code adapted from SMBU PolarBear: Livox Mid-360, FAST-LIO, Nav2, BehaviorTree.CPP and a Gazebo RMUL 2026 field, with Chinese and English docs. The USB serial bridge and auto-aim code sit in team repos that need access. | NYUSH Robotics (New York University Shanghai) · 2026 · MIT | [Code tour](../../notes/code-tours/nyush-robotics-club-nyush-rm-sentry.md) · [English README](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry/blob/HEAD/README_EN.md) · [Type C board firmware](https://github.com/NYUSH-Robotics-Club/rm-cboard-control) · [NYUSH Robotics Club organization](https://github.com/NYUSH-Robotics-Club) |
| [RM Sim 2027: multiplayer RoboMaster match simulator (MuJoCo + browser)](https://github.com/NYUSH-Robotics-Club/field_RL) | code | MuJoCo server with a browser client for RMUL and RMUC fields. Simulates 2027 RMUL rules, lidar navigation and armor vision. Imports annotated STEP CAD and C/C++ chassis code. Handling is not calibrated against real robot logs. | NYUSH Robotics (New York University Shanghai) · 2027 | [Repo notes](../../notes/repos/nyush-robotics-club-field-rl.md) · [CAD annotation spec](https://github.com/NYUSH-Robotics-Club/field_RL/blob/main/docs/cad-annotation-spec.md) · [VS Code build and flash guide](https://github.com/NYUSH-Robotics-Club/field_RL/blob/main/deploy/vscode/README.md) · [RMUL 2027 rules as simulated](https://github.com/NYUSH-Robotics-Club/field_RL/blob/main/docs/rmul-2027-rules.md) · [Sim-to-real audit](https://github.com/NYUSH-Robotics-Club/field_RL/blob/main/docs/sim2real-audit.md) · [Desktop guide](https://github.com/NYUSH-Robotics-Club/field_RL/blob/main/docs/desktop.md) · [Multiplayer access guide](https://github.com/NYUSH-Robotics-Club/field_RL/blob/main/docs/multiplayer-access.md) |
| [NYU Shanghai sentry navigation with FAST-LIO2 / Point-LIO and Nav2](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR) `EN` | code | ROS 2 Humble stack with a Livox Mid-360 (Unitree L2 is experimental), point cloud to 2D map conversion, Nav2 with DWB, and serial to an STM32 C-board. Reports 90%+ success over 20 runs on a 5x5 m indoor area at up to 0.26 m/s. | NYUSH Robotics (New York University Shanghai) · 2026 | [Repo notes](../../notes/repos/alanzhu2006-nyu-robotics-sentry-lidar.md) · [Code tour](../../notes/code-tours/alanzhu2006-nyu-robotics-sentry-lidar.md) |

## Teams

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [NYU Shanghai Robotics Club website and source](https://www.nyushrobotics.club/) `EN` | website | Club site with competition results, awards and activities for its RoboMaster and VEX U teams, in English and Chinese. Source is React and TypeScript on Vite, and the README documents the design rules. | NYUSH Robotics (New York University Shanghai) | [Website source code](https://github.com/NYUSH-Robotics-Club/NYUSH-Robotics-Club.github.io) |

## Software tools

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Motor CAN debugging skill and notes for AI coding assistants](https://github.com/NYUSH-Robotics-Club/motor-can-debug) | tool | SKILL.md package for Codex and similar assistants. Covers CAN motor checks through ST-Link RTT on the RoboMaster C board, or a USB-CAN adapter to Damiao motors, plus a fault-finding guide. Tested mainly on the DM-J3507-2EC. | NYUSH Robotics (New York University Shanghai) | [Repo notes](../../notes/repos/nyush-robotics-club-motor-can-debug.md) · [Fault-finding guide](https://github.com/NYUSH-Robotics-Club/motor-can-debug/blob/main/references/troubleshooting.md) · [C board firmware (Diagnosis branch)](https://github.com/NYUSH-Robotics-Club/rm-cboard-control/tree/Diagnosis) · [Damiao motor SDK](https://github.com/dmBots/motor-sdk) |

## Community

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [NYU Shanghai Robotics Club technical docs (RoboMaster and VEX)](https://github.com/NYUSH-Robotics-Club/nyush-robotics-docs) `EN` | wiki | Source of the club's docs site. RoboMaster section covers tool setup, first build and flash, hardware safety, CAN, code architecture, debugging and referee system UI. Chinese main version, English derived. Also covers VEX. | NYUSH Robotics (New York University Shanghai) | [RoboMaster section (Chinese)](https://github.com/NYUSH-Robotics-Club/nyush-robotics-docs/tree/main/docs/zh/robomaster) · [RoboMaster section (English)](https://github.com/NYUSH-Robotics-Club/nyush-robotics-docs/tree/main/docs/en/robomaster) |
