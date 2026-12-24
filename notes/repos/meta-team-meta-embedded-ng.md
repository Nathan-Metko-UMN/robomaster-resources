# Meta-Embedded-NG: sentry and infantry firmware for DaMiao DM-MC02, Meta Team, 2026

<!-- source: https://github.com/Meta-Team/Meta-Embedded-NG -->
<!-- section: embedded/frameworks -->
<!-- about: Sentry and infantry firmware for the DaMiao DM-MC02 (STM32H723) board, ported by Meta Team from Hunan University's basic_framework. -->

Embedded control firmware for sentry and infantry robots by Meta Team (Shanghai Jiao Tong University, UM-SJTU Joint Institute). It ports Hunan University's basic_framework from the STM32F407 DJI C-board to the STM32H723 DaMiao DM-MC02. It covers chassis, gimbal, shooter, supercapacitor and referee system.

[Repository](https://github.com/Meta-Team/Meta-Embedded-NG) · C · Meta Team (Shanghai Jiao Tong University) · 2026 · license: MIT · last change 2026-07-14

## What you need

- DaMiao DM-MC02 board (STM32H723VGT6, Cortex-M7, up to 550 MHz, 1 MB flash)
- Onboard BMI088 IMU over SPI
- Supported motors: DJI, DM, XM, servo, stepper
- DT7 remote and receiver
- GNU Arm Embedded toolchain (`arm-none-eabi-gcc`), version not stated
- GNU Make
- Debugger or programmer, e.g. OpenOCD with CMSIS-DAP, or Ozone
- FreeRTOS, CMSIS-DSP, USB device library and SEGGER RTT (included in `Middlewares/`)

## Build and run

1. Install the GNU Arm Embedded toolchain. If it is not on PATH, add `GCC_PATH=/path/to/gcc-arm-none-eabi/bin` to the make command.
2. Run `mkdir build` once in the repository root. Without it, the first build fails because the Makefile does not create parent directories.
3. Set wheel geometry, gimbal limits and feeder wheel values in `application/<robot>/<robot>_def.h`.
4. Build one robot: `make -j ROBOT=sentry` or `make -j ROBOT=infantry`. Plain `make -j` builds the sentry.
5. Find the `.elf`, `.hex`, `.bin` and `.map` files in `build/<robot>/`, named `Meta-Embedded-NG-<robot>`.
6. Flash the `.hex` or `.bin` with your own debugger software. The Makefile has no flash target.
7. Read `module/BMI088/bmi088.md` for the IMU calibration parameters; calibration can run online at power-on.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Meta-Team/Meta-Embedded-NG/blob/main/README.md) | Full English section after the Chinese one: hardware, build, configuration |
| [`AGENTS.md`](https://github.com/Meta-Team/Meta-Embedded-NG/blob/main/AGENTS.md) | Code conventions and contribution rules |
| `application/robot_def.h` | Robot selector and the message types shared by chassis, gimbal and shooter |
| `application/sentry/` | Sentry entry point `robot.c`, `robot_task.c` and parameter header |
| `application/infantry/` | Infantry entry point, task file and parameter header |
| [`application/`](https://github.com/Meta-Team/Meta-Embedded-NG/tree/main/application) | Also holds `chassis` (kinematics, power limit), `gimbal`, `shoot` and `cmd` (operator input to setpoints) |
| `module/motor/` | DJI, DM, XM, servo and stepper drivers; DJI notes in `DJImotor/dji_motor.md` |
| `module/message_center/message_center.md` | Explains the publish-subscribe system that links the applications |
| [`module/`](https://github.com/Meta-Team/Meta-Embedded-NG/tree/main/module) | PID, Kalman filter, LQR, EKF attitude solver, daemon, supercapacitor, referee system and UI, multi-board CAN |
| [`bsp/`](https://github.com/Meta-Team/Meta-Embedded-NG/tree/main/bsp) | Wrappers for CAN, USART, SPI, I2C, PWM, ADC, GPIO, USB, flash and timing |
| [`Meta-Embedded-NG.ioc`](https://github.com/Meta-Team/Meta-Embedded-NG/blob/main/Meta-Embedded-NG.ioc) | STM32CubeMX project with the pin and peripheral setup |
| [`Makefile`](https://github.com/Meta-Team/Meta-Embedded-NG/blob/main/Makefile) | Build script and robot variant block |

## Good to know

- Three layers: `bsp` (board), `module` (drivers and algorithms), `application` (robot behavior). Applications exchange data only through message topics, not direct includes.
- A daemon watches module heartbeats and calls a callback on timeout so the robot can enter a safe state. Attitude estimation runs at about 1 kHz under FreeRTOS.
- Compared with basic_framework, XM motor support is new and the referee protocol and task are fixed. HT and LK motor drivers, IST8310 magnetometer, OLED, Bluetooth and TFminiPlus LiDAR modules are removed.
- To add a robot, copy `application/sentry/` to a new folder, add an `#elif defined(ROBOT_<NEW>)` branch in `robot_def.h`, and add a matching branch in the Makefile's robot variant block.
- Each robot builds into its own folder, so switching between sentry and infantry needs no `make clean`.
- The README does not state the wheel type, motor models, CAN IDs or wiring of the team's robots. Check the code and parameter headers before running it on hardware.
- The README gives no test results, competition record or list of known problems.
- Many modules are said to have their own `.md` notes; the README does not say what language they are in.
- MIT license, Copyright (c) 2025 Meta-Team. The base, basic_framework, is also MIT, Copyright (c) 2022 NeoZng / Even.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
