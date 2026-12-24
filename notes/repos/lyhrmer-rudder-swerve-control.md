# Rudder Swerve Control: STM32 four-wheel swerve chassis layer, Qiqi (SDUT), 2026

<!-- source: https://github.com/LYHrmer/Rudder-Swerve-Control -->
<!-- section: embedded/chassis-control -->
<!-- about: STM32F407 control layer for a four-module swerve chassis with shortest-path steering and cos^3 wheel-speed scaling, from team Qiqi; needs your own HAL, RTOS and referee code. -->

C control layer for a RoboMaster chassis with four swerve modules, taken from the real robots of team Qiqi, Shandong University of Technology. It covers kinematics, a behavior state machine, CAN motor interfaces and control loops. It is not a complete, flashable firmware.

[Repository](https://github.com/LYHrmer/Rudder-Swerve-Control) · C · qiqi (Shandong University of Technology) · 2026 · license: MIT · last change 2026-08-24 · **[Code tour](../code-tours/lyhrmer-rudder-swerve-control.md)**

## What you need

- STM32F407 (reference MCU)
- 4 drive motors and 4 steering motors on CAN (models not given in the README)
- Absolute steering encoders, 8192 counts per turn
- FreeRTOS (version not given)
- STM32 HAL (version not given)
- CMSIS-DSP (version not given)
- Your own IMU and gimbal feedback, referee system data and CAN motor driver

## Build and run

1. Merge `firmware/User` into your own STM32 project and set the include paths.
2. Write or adapt `CAN_cmd_rudder`, `CAN_cmd_chassis` and the motor feedback interface.
3. In `chassis_task.h`, set the encoder zero of each of the four steering motors and the starting PID gains.
4. In `chassis_task.c`, set wheel radius, wheel-to-center distance, module azimuth angles and directions for your chassis.
5. Before enabling output for the first time, lift the robot off the ground and check steering zeros, wheel numbering, CAN IDs and motor directions.
6. With the chassis still lifted, test in order: steering of one module, drive of one wheel, translation, rotation in place, loss-of-connection protection.

## Where things are

| Path | What is there |
|---|---|
| `firmware/User/Application` | Chassis task, behavior state machine, CAN send and receive interface |
| `firmware/User/Application/src/chassis_task.c` | Main control code, including `Rudder_motor_relative_angle_control` (steering optimization) |
| `firmware/User/algorithm` | PID, ramp and general math helpers |
| `firmware/User/modules` | Motor data structures and power control interface |
| `docs/porting.md` | Porting notes: what your own project must supply |
| `docs/control-algorithm.md` | Control algorithm description |
| `docs/architecture.md` | Software architecture |
| `docs/parameters.md` | Parameter descriptions |
| `docs/testing.md` | Test checklist |

## Good to know

- Known problem from the library index, not mentioned in the README: the power limiters count only 2 of the 4 modules. Fix this before relying on the power limit.
- Shortest-path steering: the encoder error is wrapped to -4096..4096 counts. Above 2048 counts (90 degrees) the target turns by 180 degrees and the drive wheel reverses, so a module never steers more than 90 degrees.
- Drive speed is multiplied by cos(error)^3, not plain cos. A misaligned wheel is slowed smoothly, close to zero near 90 degrees, to reduce sideways drag.
- The control period is 2 ms. Kinematics use single-precision `sqrtf`/`atan2f` and reuse the 45 degree rotation terms to save computation.
- With a different encoder, change the zero positions, the full-scale count and the 90 degree threshold together.
- State machine modes: follow gimbal, swerve follow, rotation and disabled. Steering uses a position loop, drive wheels use a speed loop.
- Left out on purpose: full robot logic, onboard computer code, UI, referee system code and the complete board project. The README gives no build or flash commands.
- The README gives no measured control results. It says its robot and match photos show background and do not replace reproducible test data. Demos are linked as Bilibili videos.
- MIT license covers the publisher's original code only. Third-party SDKs, libraries or older code keep their own licenses, which you must check.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
