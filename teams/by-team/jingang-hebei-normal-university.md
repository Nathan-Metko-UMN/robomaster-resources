<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# JINGANG (Hebei Normal University)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 12 links · China

## Rules and official documents

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RMUC 2027 rule changes analyzed against 2026](https://bbs.robomaster.com/wiki/78890980/2226768) | article | Reads the V1.0.0 rule manual (15 Oct 2026) by field, robots and mechanics. Focuses on three shifts from 2026: merged robot classes, rebuilt terrain with low tunnels replacing the fly ramp, and win conditions based on control. | JINGANG (Hebei Normal University) · 2027 · CC BY-NC-ND 4.0 |  |

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [2027 heavy robot (merged hero and engineer) design comparison](https://bbs.robomaster.com/wiki/78890980/2226804) | article | Option tables for chassis, arm, shooter feed, controller and docking connector. Picks swerve drive plus tracks, a 7-axis arm (Damiao DM8009P, DM4340, DM4310), a side-fed gimbal and a detachable shooter module with a magnetic connector. | JINGANG (Hebei Normal University) · 2027 | [Tactical role and assembly payoffs](https://bbs.robomaster.com/wiki/78890980/2226806) · [Requirements and test targets](https://bbs.robomaster.com/wiki/78890980/2226805) · [Feasibility and risks](https://bbs.robomaster.com/wiki/78890980/2226803) |
| [Folding low-profile infantry design for the 2027 tunnels](https://bbs.robomaster.com/wiki/78890980/2226809) | article | Omni-wheel robot planned to fold to 240 mm to pass tunnels. Uses four M3508 motors with 268:17 gearboxes, a 500 x 500 mm aluminum frame, a four-bar folding gimbal, an 800-round magazine and a C board state machine. | JINGANG (Hebei Normal University) · 2027 · CC BY-NC-ND 4.0 | [Tactical role](https://bbs.robomaster.com/wiki/78890980/2226812) · [Requirements and test targets](https://bbs.robomaster.com/wiki/78890980/2226811) · [Feasibility and risks](https://bbs.robomaster.com/wiki/78890980/2226808) |
| [Wheel-legged infantry design plan with reinforcement learning chassis control](https://bbs.robomaster.com/wiki/78890980/2226817) | article | Plan for a serial-leg robot whose chassis runs a learned policy behind a QP safety layer, with scripted and classic control as fallback. Shows the checks: DM8009P joints peak near 40 N·m against a 48 N·m need, and RK3588 auto-aim reaches about 30 fps. | JINGANG (Hebei Normal University) · 2027 | [Tactical role](https://bbs.robomaster.com/wiki/78890980/2226821) · [Requirements and test targets](https://bbs.robomaster.com/wiki/78890980/2226820) · [Feasibility and risks](https://bbs.robomaster.com/wiki/78890980/2226816) |

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Power meter firmware (STM32C011, INA228) with OLED display and ESC PWM output](https://github.com/JinGangRobo/Power_Meter) | code | STM32C011F6P6 firmware that reads voltage, current and power from an INA228 with a 1 mOhm shunt. Streams 500 Hz binary frames over UART, shows live and peak values, and has a 50 Hz ESC output. Keil project and hex included, no PCB files. | JINGANG (Hebei Normal University) | [Repo notes](../../notes/repos/jingangrobo-power-meter.md) · [GitHub](https://github.com/JinGangRobo/Power_Meter/tree/main/MDK-ARM) · [CubeMX project (.ioc)](https://github.com/JinGangRobo/Power_Meter/blob/main/TEST_power_meter_3.ioc) |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [reATRM: ROS 2 robot control stack derived from RMCS](https://github.com/JinGangRobo/reATRM) | code | Gimbal, chassis, shooter and referee UI control in C++, looping at 1 kHz on the onboard PC while C boards bridge CAN over USB. Has configs for two infantry (one dual-yaw), a dual-yaw sentry and a hero. Still marked as under construction. | JINGANG (Hebei Normal University) · 2026 | [Repo notes](../../notes/repos/jingangrobo-jrmcs.md) · [Code tour](../../notes/code-tours/jingangrobo-reatrm.md) · [Matching C board firmware](https://github.com/JinGangRobo/rmcs_slave) · [Engineer branch with arm URDF](https://github.com/JinGangRobo/reATRM/tree/engineer) · [Wheel-legged infantry branch](https://github.com/JinGangRobo/reATRM/tree/wheeleg-infantry) · [MuJoCo simulation branch](https://github.com/JinGangRobo/reATRM/tree/simulation) · [Original RMCS by Alliance](https://github.com/Alliance-Algorithm/RMCS) · [Same team's newer RMCS fork](https://github.com/JinGangRobo/jRMCS) |
| [Custom operator client plan for RM2027 (Qt/C++ and QML)](https://bbs.robomaster.com/wiki/78890980/2226779) | article | Compares moving an existing Qt/C++ and QML desktop client to the 2027 protocol with rebuilding it in a browser, and picks Qt. Covers hardware choice, 1080p60 HEVC video, commander and heavy robot screens, and why paid commands are not auto-resent. | JINGANG (Hebei Normal University) · 2027 | [Role and match timeline](https://bbs.robomaster.com/wiki/78890980/2226781) · [Requirements and test targets](https://bbs.robomaster.com/wiki/78890980/2226780) · [Feasibility and risks](https://bbs.robomaster.com/wiki/78890980/2226778) |
| [StandardRobotPro: general robot firmware for the DJI C board](https://github.com/JinGangRobo/StandardRobotPro) | code | C framework adapted from PolarBear's StandardRobot++. Supports DJI, Damiao, LK and Xiaomi motors, mecanum and omni chassis, direct-drive gimbal, shooter and supercap board. Swerve, balancing and arm modules are listed as not finished. | JINGANG (Hebei Normal University) · MIT | [Framework guide](https://github.com/JinGangRobo/StandardRobotPro/blob/AC6/doc/framework.md) · [Module API reference](https://github.com/JinGangRobo/StandardRobotPro/blob/AC6/doc/API.md) |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [2027 radar station design: camera, radio and sentry strategy](https://bbs.robomaster.com/wiki/78890980/2226784) | article | Weighs single-camera detection with field projection against adding cameras or ranging sensors. The wider plan fuses vision with radio data and sends strategy choices to the sentry. The risk page reports replay checks and known USB faults. | JINGANG (Hebei Normal University) · 2027 · CC BY-NC-ND 4.0 | [Tactical role and marking rules](https://bbs.robomaster.com/wiki/78890980/2226786) · [Requirements and test targets](https://bbs.robomaster.com/wiki/78890980/2226785) · [Feasibility, test data and risks](https://bbs.robomaster.com/wiki/78890980/2226783) |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [New member training schedule and selection gates](https://bbs.robomaster.com/wiki/78890980/2226743) | article | Three-stage path of about 11 weeks from joining to a final assessment, with tasks and pass criteria for mechanical, software, hardware and operations. Linked pages cover the four selection gates and how match rosters are decided. | JINGANG (Hebei Normal University) · 2027 · CC BY-NC-ND 4.0 | [Selection gates and pass criteria](https://bbs.robomaster.com/wiki/78890980/2226645) · [Forum post](https://bbs.robomaster.com/wiki/78890980/2226763) · [Roster decision timeline](https://bbs.robomaster.com/wiki/78890980/2226762) |
| [RMUC 2027 season plan from Hebei Normal University (Jingang)](https://bbs.robomaster.com/wiki/78890980) | wiki | 78-page plan by a team moving up from RMUL to RMUC. Covers goals, last season's review, 2027 rule changes, and requirements, design, risks and staffing for seven projects, plus budget, training, sponsorship and publicity. | JINGANG (Hebei Normal University) · 2027 · CC BY-NC-ND 4.0 | [Last season's problems and fixes](https://bbs.robomaster.com/wiki/78890980/2226823) · [Drone and hangar design](https://bbs.robomaster.com/wiki/78890980/2226796) · [Dart system requirements](https://bbs.robomaster.com/wiki/78890980/2226790) · [Dart system design](https://bbs.robomaster.com/wiki/78890980/2226789) · [Team staffing and schedule](https://bbs.robomaster.com/wiki/78890980/2226766) · [Sponsorship plan](https://bbs.robomaster.com/wiki/78890980/2226494) |
| [RMUC 2027 team budget by project (159,500 RMB)](https://bbs.robomaster.com/wiki/78890980/2226764) | article | Itemized season budget: 22,000 RMB each for the heavy and wheel-legged robots, 32,000 for tunnel infantry and sentry, 15,000 for drones and hangar, 8,000 each for dart and radar, and 38,500 for travel. Also lists funding sources. | JINGANG (Hebei Normal University) · 2027 · CC BY-NC-ND 4.0 |  |
