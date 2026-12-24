# H7-Framework: STM32H723 robot control framework, catapult hero app (2026)

<!-- source: https://github.com/ckq1115/H7-Framework -->
<!-- section: embedded/frameworks -->
<!-- about: STM32H723 control framework in C with pub/sub messaging, FDCAN motors, chassis power control and a default catapult hero application. -->

Embedded control framework in C for STM32H723 boards. It covers chassis, gimbal, shooter, IMU, supercapacitor, remote, referee system and dual-board link. The default application is a hero robot with a catapult shooter. Team is not named, and no test results or completeness status are given.

[Repository](https://github.com/ckq1115/H7-Framework) · C · 2026 · license: not stated · last change 2026-08-16 · **[Code tour](../code-tours/ckq1115-h7-framework.md)**

## What you need

- Main controller with an STM32H723 (linker script is for STM32H723XG); board model not stated
- CMake; the README gives no version or compiler
- Motors on FDCAN; models not stated in the README
- IMU; model not stated in the README
- Remote control and VT13 input over UART; the README does not say if both are required
- Referee system connection over UART
- Supercapacitor module on FDCAN
- Second board for the dual-board FDCAN link
- FreeRTOS, STM32 HAL, CMSIS-DSP and the ST USB device library (CMSIS-DSP, HAL and USB sources are in the repository)

## Build and run

1. In the root `CMakeLists.txt`, check the selected application: `set(ACTIVE_APP "1_Catapult_Hero")`.
2. Configure the project with CMake. A `CMakePresets.json` is in the root, but the README does not name the presets.
3. Build. The output is an `.elf`, a `.hex` and a `.bin` file.
4. Flash one of these files to the board. The README does not describe a flashing tool or method.
5. To build another robot application, change `ACTIVE_APP`, then configure and build again.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ckq1115/H7-Framework/blob/master/README.md) | Short Chinese overview: folders, tasks, main mechanisms, build outline |
| [`CMakeLists.txt`](https://github.com/ckq1115/H7-Framework/blob/master/CMakeLists.txt) | Build file; `ACTIVE_APP` selects the robot application |
| [`User/App/1_Catapult_Hero/`](https://github.com/ckq1115/H7-Framework/tree/master/User/App/1_Catapult_Hero) | Default hero application: init, command, IMU, chassis and catapult tasks, scheduling, and motor group and PWM configuration |
| [`User/Algorithm/`](https://github.com/ckq1115/H7-Framework/tree/master/User/Algorithm) | Control, filters, kinematics and chassis power control |
| [`User/Device/`](https://github.com/ckq1115/H7-Framework/tree/master/User/Device) | Drivers for IMU, motors, remote control, referee system and power modules |
| [`User/System/`](https://github.com/ckq1115/H7-Framework/tree/master/User/System) | Pub/sub message center, system state and system feedback |
| [`User/BSP/`](https://github.com/ckq1115/H7-Framework/tree/master/User/BSP) | Board drivers for UART, FDCAN, SPI, TIM and DWT |
| [`User/Utils/`](https://github.com/ckq1115/H7-Framework/tree/master/User/Utils) | General tools, math and offline detection |
| [`H7_Framework.ioc`](https://github.com/ckq1115/H7-Framework/blob/master/H7_Framework.ioc) | STM32CubeMX project with the chip configuration |
| [`Core/`](https://github.com/ckq1115/H7-Framework/tree/master/Core) | Generated HAL startup, peripheral and FreeRTOS code |

## Good to know

- Tasks exchange data through a pub/sub message center. A command module merges input from the remote control, keyboard and mouse, and the onboard computer.
- Three attitude estimation options are supported: VQF, Mahony and EKF. The IMU task also handles temperature control and calibration.
- A periodic TIM4 interrupt drives the system tick, offline detection and state refresh. A state module tracks task health, global mode and error codes.
- Safe mode sets the chassis, gimbal and shooter outputs to zero to prevent unintended motion.
- For another robot, start with the application's `Robot_Config` module, which holds the motor groups and PWM setup, and select the application with `ACTIVE_APP`.
- The README names only one application, `1_Catapult_Hero`. It gives no chassis type, wiring, CAN IDs, tuning values or catapult mechanism details.
- Not documented in the README: compiler, toolchain versions, exact build commands and flashing method.
- No license is stated for the project, so ask the author about reuse terms. Bundled ST and CMSIS driver folders have their own license files.
- Created 2026-06-13, last changed 2026-08-16. This note is based on the README and a partial file list; the source code was not reviewed.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
