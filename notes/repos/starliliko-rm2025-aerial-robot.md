# RM2025 Aerial Robot: drone gimbal and shooter firmware (STM32F407), team not named

<!-- source: https://github.com/starliliko/RM2025-Aerial-Robot -->
<!-- section: embedded/dart-drone-control -->
<!-- about: STM32F407 and FreeRTOS firmware for a RoboMaster 2025 drone: yaw/pitch gimbal, shooter with jam handling, USB auto-aim link, referee system and operator UI. -->

Embedded control firmware for a RoboMaster 2025 competition drone: two-axis gimbal, shooter, auto-aim link, operator input, referee system and operator UI. The application layer is mostly by one author, on top of team libraries. It is a post-season snapshot of the code used at competition.

[Repository](https://github.com/starliliko/RM2025-Aerial-Robot) · C · 2025 · license: No reuse license granted (README) · last change 2026-07-26

## What you need

- STM32F407 main controller (project folder is named for a C board)
- BMI088 IMU for attitude
- 2006 motor for the feeder wheel
- Yaw and pitch gimbal motors and friction wheels (models not stated)
- Onboard computer connected by USB for auto-aim
- Remote controller and/or video link for operator input
- RoboMaster referee system
- Keil MDK (version not stated)
- FreeRTOS, STM32 HAL, CMSIS and USB Device middleware (included)

## Build and run

1. Clone the repository. The three team libraries are stored as ordinary folders, so no submodule step is needed.
2. Open `rm2025_c_board/MDK-ARM/rm2025_c_board.uvprojx` in Keil MDK and build. The last recorded build had 0 errors and 2 warnings.
3. Before powering motors, check mechanical zero positions, motor directions, wiring and PID values against your own robot. The code is tuned for the original drone.

## Where things are

| Path | What is there |
|---|---|
| `rm2025_c_board/MDK-ARM/` | Keil project |
| `rm2025_c_board/application/` | FreeRTOS application tasks; the main files named in the README are `gimbal_task.c`, `fire_control_task.c`, `computer_usbd_task.c`, `INS_task.c`, `remote_control_task.c`, `referee_task.c` and `detect_task.c` |
| `rm2025_c_board/components/` | UI, algorithm and device components |
| `rm2025_c_board/bsp/` | Board support package |
| `rm2025_c_board/config/` | Project configuration |
| [`robofusionlib/`](https://github.com/starliliko/RM2025-Aerial-Robot/tree/main/robofusionlib) | Team library: motors, drivers, PID, filters, kinematics |
| [`rm_referee_system/`](https://github.com/starliliko/RM2025-Aerial-Robot/tree/main/rm_referee_system) | Team module for the referee system protocol and UI basics |
| [`rm_remote_control_system/`](https://github.com/starliliko/RM2025-Aerial-Robot/tree/main/rm_remote_control_system) | Team module for remote controller, video link and custom controller input |
| [`docs/`](https://github.com/starliliko/RM2025-Aerial-Robot/tree/main/docs) | Media, including two flight debugging videos in `docs/media/` |
| Top-level Markdown file with a Chinese name | By its title, notes on the gimbal coordinate system; contents not reviewed |

## Good to know

- Yaw and pitch each use an angle loop around a speed loop. Feedback combines motor angle, INS Euler angles and gyro rate. Manual aiming and auto-aim have separate control parameters.
- The gimbal state machine has four states: `GIMBAL_DISABLE`, `GIMBAL_START` (startup and centering), `GIMBAL_FOLLOW` (manual) and `GIMBAL_AUTOAIM`. A separate task, `detect_task.c`, detects CAN motors and communication devices that go offline.
- Over USB the vision side sends target yaw and pitch, a lock flag and a fire flag. The controller returns gimbal attitude and team information. A Kalman filter smooths the target angle and its rate. The vision program is not described here.
- Shooter changes made before matches: the feeder wheel no longer turns with friction wheels off, 2006 motor current is limited to reduce overheating, reverse feed and jam handling were adjusted, and a soft start was added to reduce how far the mechanism rotates back.
- Recorded build size: Code 75844, RO-data 5016, RW-data 1244, ZI-data 58124. The 2 warnings are an integer sign conversion in the referee FIFO and an unused variable in the gimbal task.
- The README gives no flashing steps, wiring diagram, CAN ID list, PID tuning guide or performance figures such as aiming error or muzzle speed.
- The two flight debugging videos include one loss of control and crash. The README does not give its cause.
- No reuse license is granted except where a file or upstream component states its own. Ask the author before copying code. The team libraries came from the team's Gitee submodules and keep their original authorship.
- The code covers the gimbal, shooter and operator interfaces. The README does not describe flight control of the drone itself.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
