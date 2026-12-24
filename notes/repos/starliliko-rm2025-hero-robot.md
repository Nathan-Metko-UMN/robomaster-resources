# RM2025 Hero Robot: embedded control firmware for STM32 C board and HPM6750 (season 2025)

<!-- source: https://github.com/starliliko/RM2025-Hero-Robot -->
<!-- section: embedded/robot-code -->
<!-- about: 2025 hero robot firmware: an STM32F407 C board runs gimbal and shooter, and a dual-core HPM6750 runs the swerve chassis with power limiting and a supercapacitor link. -->

Embedded control firmware for a 2025 hero robot with a swerve chassis, published by one team member (team not named). An STM32F407 C board runs gimbal, shooter and operator UI; a dual-core HPM6750 runs the chassis. It is a post-season snapshot of the full robot code.

[Repository](https://github.com/starliliko/RM2025-Hero-Robot) · C · 2025 · license: not stated · last change 2026-07-26 · **[Code tour](../code-tours/starliliko-rm2025-hero-robot.md)**

## What you need

- STM32F407 C board (gimbal, shooter, behavior logic)
- HPM6750 dual-core board (chassis)
- 4 drive motors and 4 steering motors for the swerve chassis (models not stated)
- Yaw and pitch gimbal motors, friction wheels and feeder wheel (models not stated)
- Supercapacitor module with a data link (model not stated)
- Referee system, remote control and video link
- Onboard computer for vision, connected by USB
- Keil MDK for the C board project
- HPMicro SDK toolchain matching the bundled SDK source (version not stated in the README)

## Build and run

1. C board: open `rm2025_c_board/MDK-ARM/rm2025_c_board.uvprojx` in Keil MDK and build. The recorded build had 0 errors and 2 warnings.
2. HPM6750: install an HPMicro SDK toolchain that matches the source in `rm2025_hpm/sdk_support`. The Python and OpenOCD host tools were removed from this repository.
3. HPM6750: open and build the two core projects, `rm2025_hpm/core0.emProject` and `rm2025_hpm/core1.emProject`.
4. Before running on a robot, check wiring, swerve steering angles, gimbal zero position and control parameters against your own hardware.

## Where things are

| Path | What is there |
|---|---|
| `rm2025_c_board/application/behavior_task.c` | Robot-wide state machine: disabled, startup, follow, spinning and auto-aim modes, plus the safe state on lost remote or device fault |
| `rm2025_c_board/application/gimbal_task.c` | Closed-loop yaw and pitch gimbal control |
| `rm2025_c_board/application/fire_control_task.c` | Shooter control |
| `rm2025_hpm/task/core0/chassis_task.c` | Swerve chassis control, power limit and CAN bus-off handling |
| `rm2025_hpm/task/core0/communication_task.c` | Link between the C board and the HPM6750 board |
| `rm2025_hpm/task/detect_task.c` | Chassis device and communication status checks |
| `rm2025_hpm/app/` | Entry points for core0 and core1 |
| `rm2025_hpm/module/` | BMI088 IMU module and operator UI |
| `rm2025_hpm/sdk_support/` | Bundled HPMicro SDK source the HPM6750 project depends on (host tools removed) |
| [`robofusionlib/`](https://github.com/starliliko/RM2025-Hero-Robot/tree/main/robofusionlib) | Team library: motors, drivers, PID, filters, kinematics |
| [`rm_referee_system/`](https://github.com/starliliko/RM2025-Hero-Robot/tree/main/rm_referee_system) | Team module for the referee system protocol and UI basics |
| [`rm_remote_control_system/`](https://github.com/starliliko/RM2025-Hero-Robot/tree/main/rm_remote_control_system) | Team module for remote control, video link and custom controller input |

## Good to know

- Work is split by board: the C board handles behavior, gimbal, shooter, vision link, remote input and UI; the HPM6750 handles 8-motor swerve control, power limit and supercapacitor data. The boards exchange data over a board-to-board link.
- The gimbal uses cascaded control with attitude feedback from the onboard INS.
- Fault handling covers CAN bus-off recovery, offline device detection and a switch to a safe state when the remote is lost.
- Recorded C board build size: Code 65288, RO-data 4348, RW-data 980, ZI-data 56540 bytes. No size is given for the HPM6750 build.
- Pre-match work listed by the author includes fixing a failure to fire after entering match mode, reducing jams, and tuning barrel heat and power limits. No performance measurements are given.
- The README gives no flashing steps, wiring diagram, CAN ID table, motor models or parameter guide. Expect to read the source for these.
- The code depends on the original robot's hardware, mechanical calibration, wiring and tuned parameters, so another robot needs its own values.
- No license is stated. The README says no extra permission to reuse the code is granted unless a file or upstream component says otherwise.
- The three shared team libraries were Git submodules on Gitee. They are frozen here as plain folders at the version used in competition, so later team updates are not included.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
