# SP_recruitment_proj: mecanum chassis power control, Tongji SuperPower recruit project, 2026

<!-- source: https://github.com/OskarPzy/SP_recruitment_proj -->
<!-- section: embedded/chassis-control -->
<!-- about: STM32F407 mecanum chassis firmware from a Tongji recruit, with power prediction, torque scaling to a power limit, and a supercapacitor mode. -->

STM32F407 firmware for a remote-controlled mecanum chassis with power prediction, power limiting and supercapacitor support. A recruit wrote it as the final project for the embedded control group of Tongji University's SuperPower team. It passed the team's in-person acceptance check, but it is a training project, not a full robot.

[Repository](https://github.com/OskarPzy/SP_recruitment_proj) · C · SuperPower (Tongji University) · 2026 · license: not stated · last change 2025-10-12

## What you need

- STM32F407 main controller (exact board not stated)
- Four M3508 motors (RM3508 in the README)
- Mecanum wheel chassis
- Remote control with two sticks and two switches (model not stated)
- Supercapacitor module for the compensation mode (model not stated)
- Servo, only for the servo task
- An RTOS (the README describes the code as RTOS tasks)
- sp_middleware, a separate top-level entry; the repository has a .gitmodules file

## Build and run

1. Right switch DOWN: all motors are disabled.
2. Right switch MID: normal remote driving. The left switch then selects power limiting or supercapacitor compensation.
3. Right switch UP: the chassis strafes left and right repeatedly so you can watch the PID response over serial and retune after adding the power limit.
4. Single-motor demo `RM3508_playground`: right stick up/down sets speed (single loop); left stick left/right sets position (double loop), with limits at +90 and -90 degrees.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/OskarPzy/SP_recruitment_proj/blob/main/README.md) | Switch positions, power limiting notes, two result plots and demo video links (Chinese) |
| [`applications/`](https://github.com/OskarPzy/SP_recruitment_proj/tree/main/applications) | Likely home of the author's tasks: led_task, servo_task, mecanum_chassis (main task) and RM3508_playground |
| [`SP_recruitment_proj.ioc`](https://github.com/OskarPzy/SP_recruitment_proj/blob/main/SP_recruitment_proj.ioc) | STM32CubeMX project with pin and peripheral setup |
| [`CMakeLists.txt`](https://github.com/OskarPzy/SP_recruitment_proj/blob/main/CMakeLists.txt) | Top-level CMake build file |
| [`CMakePresets.json`](https://github.com/OskarPzy/SP_recruitment_proj/blob/main/CMakePresets.json) | CMake build presets |
| [`openocd.cfg`](https://github.com/OskarPzy/SP_recruitment_proj/blob/main/openocd.cfg) | OpenOCD configuration for flashing and debugging |
| [`sp_middleware`](https://github.com/OskarPzy/SP_recruitment_proj/blob/main/sp_middleware) | Separate middleware entry, probably a Git submodule |
| [`Core/`](https://github.com/OskarPzy/SP_recruitment_proj/tree/main/Core) | STM32CubeMX startup and peripheral code |
| [`STM32F407XX_FLASH.ld`](https://github.com/OskarPzy/SP_recruitment_proj/blob/main/STM32F407XX_FLASH.ld) | Linker script for the STM32F407 |

## Good to know

- Power is predicted from measured motor speed and the torque commanded by the PID. The torque command is then multiplied by a scale factor to stay under the limit.
- Failed try 1: measured speed with measured torque. Prediction worked but limiting did not, because the PID raised its output until it cancelled the scale factor.
- Failed try 2: commanded speed with commanded torque. When commands went far over the limit, the scale factor became so small that the chassis stopped moving.
- In supercapacitor mode the torque scaling is off. The capacitor supplies whatever exceeds the limit, and the author reports that measured input power stayed under it.
- A reviewer also checked the approach most other recruits used, raising the power limit. The author reports stable prediction and limiting at high power.
- The README gives both left-switch modes the same positions (DOWN or MID), and calls the right switch sw_l in one line. Check the code; UP is probably the supercapacitor mode.
- The README has no build, flashing or wiring steps, and no power model coefficients, PID gains or numeric power results. The plots are images only.
- No license is stated. Ask the author before reusing code. The last change was 2025-10-12.
- The demo video shows only the single-motor RM3508_playground task, not the chassis. It is on Baidu Netdisk, linked from the README with its access code (6666).

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
