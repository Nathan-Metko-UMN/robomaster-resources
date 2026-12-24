# Hero_A-A: RM2026 hero upper-board firmware for the DJI Type A board (STM32F427)

<!-- source: https://github.com/XH-1365/Hero_A-A -->
<!-- section: embedded/robot-code -->
<!-- about: Keil firmware for the upper board of a 2026 hero on STM32F427, with gimbal, shooter, chassis, CH104 IMU, laser ranging and referee system modules. -->

Embedded control firmware for the upper board of a 2026 season hero robot. It covers gimbal, shooter, chassis and command logic plus referee system communication. Published by GitHub user XH-1365; the team is not named, and the README does not say how complete or tested the code is.

[Repository](https://github.com/XH-1365/Hero_A-A) · C · 2026 · license: not stated · last change 2026-03-18

## What you need

- DJI RoboMaster Type A development board (STM32F427IIHx)
- DJI motors on CAN: the README names 6020, 3508 and 2006
- Damiao (DM) motors: driver included, model not stated
- CH104 IMU over CAN or USART
- DTOF laser ranging module, model not stated
- DR16 remote control receiver on USART
- Mini-PC for vision over USART
- Keil uVision5 with ARM Compiler 5 or 6
- ST-Link or J-Link debugger

## Build and run

1. Install Keil uVision5 with ARM Compiler 5 or 6.
2. Open `MDK-ARM/RM_Template.uvprojx` in Keil.
3. Select and configure the debugger, for example ST-Link or J-Link.
4. Check the wiring against the README list: PG6 to the 2006 pitch motor, PG7 to the 6020 yaw motor, PG8 to power.
5. Build the project and flash it to the STM32F427 board.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/XH-1365/Hero_A-A/blob/main_up/README.md) | Wiring list, module overview and build steps, in Chinese |
| [`application/`](https://github.com/XH-1365/Hero_A-A/tree/main_up/application) | Robot logic: chassis, gimbal, shoot and robot_cmd (command dispatch and state switching) |
| [`modules/`](https://github.com/XH-1365/Hero_A-A/tree/main_up/modules) | DJI and Damiao motor drivers, CH104 IMU, DTOF laser ranging, referee system protocol and UI drawing |
| [`bsp/`](https://github.com/XH-1365/Hero_A-A/tree/main_up/bsp) | Board support layer, judging by the folder name; the README does not describe it |
| [`Core/`](https://github.com/XH-1365/Hero_A-A/tree/main_up/Core) | Startup and peripheral code, the usual STM32CubeMX output folder |
| [`MDK-ARM/`](https://github.com/XH-1365/Hero_A-A/tree/main_up/MDK-ARM) | Keil project, including `RM_Template.uvprojx` |
| [`RM_Template.ioc`](https://github.com/XH-1365/Hero_A-A/blob/main_up/RM_Template.ioc) | STM32CubeMX pin and peripheral configuration |
| Technical log (.md, Chinese file name) | Key changes and test conclusions made during development |
| Joint test notes (.md, Chinese file name) | Records of integration tests across modules |

## Good to know

- This repository is described as the upper-board program only. The README does not link the matching lower-board code or describe any protocol between boards.
- The chassis module is described as supporting omnidirectional motion with chassis-follow and independent modes. The wheel type is not stated.
- Gimbal control uses PID with IMU data fusion on pitch and yaw. The shooter module coordinates the feeder motor and friction wheels.
- The software uses the STM32 HAL with DMA, timer interrupts and task scheduling. Listed filters include Kalman and first-order low-pass.
- The README gives no motor IDs, CAN bus assignment, PID gains, loop rates, muzzle speed or accuracy results. Check the code, the technical log and the joint test notes for these.
- For another robot, expect to recheck the wiring, motor types and IDs, control gains and IMU setup. The README has no porting guide.
- No license is stated, so ask the author about reuse terms before copying code.
- The repository was created 2026-03-06 and last changed 2026-03-18. The top level also contains two Java crash files (`hs_err_pid22772.log`, `replay_pid22772.log`), which are not part of the firmware.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
