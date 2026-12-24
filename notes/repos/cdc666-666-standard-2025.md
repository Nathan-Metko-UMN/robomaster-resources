# Standard_2025: C Board infantry firmware based on SMBU PolarBear StandardRobot++

<!-- source: https://github.com/CDC666-666/Standard_2025 -->
<!-- section: embedded/robot-code -->
<!-- about: C Board infantry firmware based on SMBU PolarBear's StandardRobot++, with VT13 keyboard and mouse control not yet verified on a real robot. -->

Infantry embedded control firmware in C for the DJI C Board, derived from the StandardRobot++ framework of the SMBU PolarBear team. It adds VT13 remote control with keyboard and mouse mapping and a selectable UART2 role. The README says VT13 control still awaits testing on a real robot. The team behind this copy is not named.

[Repository](https://github.com/CDC666-666/Standard_2025) · C · license: MIT · last change 2026-11-27

## What you need

- DJI RoboMaster C Board (main controller)
- Keil5 for build and debug
- VSCode for editing, with the extensions recommended in `.vscode/`
- VT13 remote control (default) or DT7 remote control (older path)
- Supported motors: DJI, Damiao, LK (Lingkong), Xiaomi
- Optional: supercapacitor control board
- Optional: servos and air pumps driven by PWM
- Optional: StandardRobot++ Tool, a PC debugging program (separate Gitee repository)
- Optional: ROS2_StandardRobot++ driver package for onboard computer control (separate Gitee repository)

## Build and run

1. Open the repository in VSCode, type `@recommended` in the Extensions page and install the listed extensions. The README warns against editing code in Keil5.
2. Select the chassis and gimbal types and change the physical parameters to match your robot.
3. In `robot_param.h`, choose the UART2 role: VOFA, VT13 or the older board-to-board link. See `doc/uart2_role.md`.
4. Read `doc/vt13_control.md` for the control mapping and the disable gating before powering a robot.
5. Use the Keil5 project under `MDK-ARM/` to build and debug. The README gives no exact build or flash steps.

## Where things are

| Path | What is there |
|---|---|
| `doc/framework.md` | Framework description and module details |
| `doc/vt13_control.md` | VT13 whole-robot control mapping and interfaces |
| `doc/uart2_role.md` | How to switch the UART2 role and receive VT13 data |
| `doc/keymouse_control.md` | Older DT7 control path and the record of its keyboard and mouse control being disabled |
| `doc/API.md` | Interface standard that module code should follow |
| `doc/LOG.md` | Development log with ideas and lessons |
| `doc/TODO.md` | Planned work |
| [`application/`](https://github.com/CDC666-666/Standard_2025/tree/master/application) | Application code folder, by name; contents not listed |
| [`MDK-ARM/`](https://github.com/CDC666-666/Standard_2025/tree/master/MDK-ARM) | Keil project folder |
| [`standard_robot.ioc`](https://github.com/CDC666-666/Standard_2025/blob/master/standard_robot.ioc) | STM32CubeMX configuration for pins and peripherals |
| [`tests/`](https://github.com/CDC666-666/Standard_2025/tree/master/tests) | Tests folder; contents not described in the README |
| [`AGENTS.md`](https://github.com/CDC666-666/Standard_2025/blob/master/AGENTS.md) | Top-level file not described in the README; the name suggests instructions for AI coding tools |

## Good to know

- VT13 is the default control path. In N mode, keyboard and mouse take priority: right button is auto-aim, left button fires, and Shift or the trigger handles spinning and return to center. Disable gating is kept.
- VT13 control is marked as awaiting real-robot verification, so test it with the robot restrained first.
- Chassis support is checked off for mecanum wheel, omni wheel and balancing. Swerve is not done.
- Only the direct-drive yaw-pitch gimbal is checked off. Both lead-screw gimbal variants are not done.
- The shooter module covers friction wheels with a feeder wheel. The friction wheel, magazine and pushrod version is not done.
- The framework also lists a 6-axis direct-drive arm with differential end joint, its matching custom controller, board-to-board links over CAN and UART2, and onboard computer communication.
- The README is largely about the general framework. It does not state this robot's chassis type, motor models, wiring or tuning values, and gives no test results.
- The upstream project is on Gitee as SMBU-POLARBEAR/StandardRobotpp. Compare against it before choosing this copy.
- MIT license. The repository was created 2026-10-14 and last changed 2026-11-27, although its name says 2025.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
