# Meta-Embedded-NG: infantry and sentry firmware for the DaMiao DM-MC02 (STM32H723) board

<!-- source: https://github.com/Richardxrz/heavy_27 -->
<!-- section: embedded/frameworks -->
<!-- about: Infantry and sentry firmware for the DaMiao DM-MC02 (STM32H723) board, ported from Hunan University's basic_framework, with FreeRTOS and an added XM motor driver. -->

Embedded control firmware in C for RoboMaster infantry and sentry robots. It ports Hunan University YueLu Team's basic_framework from the STM32F407 DJI C board to the STM32H723 DM-MC02. Copyright is held by "Meta-Team"; the README does not give that team's university, a season or test results.

[Repository](https://github.com/Richardxrz/heavy_27) · C · license: MIT · last change 2026-11-23

## What you need

- DaMiao DM-MC02 control board (STM32H723VGT6, Cortex-M7, up to 550 MHz, 1 MB flash)
- Onboard BMI088 IMU over SPI
- Motors with included drivers: DJI, DM, XM, servo, stepper
- DT7 remote control and receiver
- GNU Arm Embedded toolchain (`arm-none-eabi-gcc`) and `make`; no version given
- Debugger or programmer, for example OpenOCD with CMSIS-DAP, or Ozone
- In the repository: FreeRTOS, STM32H7xx HAL, CMSIS-DSP, USB device library, SEGGER RTT
- STM32CubeMX, only to change the generated peripheral setup (`Meta-Embedded-NG.ioc`)

## Build and run

1. Install the GNU Arm Embedded toolchain and put `arm-none-eabi-gcc` on PATH, or pass its folder to make with `GCC_PATH=/path/to/gcc-arm-none-eabi/bin`.
2. In a fresh checkout, run `mkdir build` first. The Makefile does not create this parent folder and the build fails without it.
3. Set the robot's wheel geometry, gimbal limits and feeder wheel values in `application/<robot>/<robot>_def.h`.
4. Build with `make -j ROBOT=sentry` or `make -j ROBOT=infantry`. Without `ROBOT`, the sentry is built.
5. Find the `.elf`, `.hex`, `.bin` and `.map` files in `build/<robot>/`, named `Meta-Embedded-NG-<robot>`.
6. Flash the `.hex` or `.bin` with your own debugger tool. The Makefile has no flash target.
7. Run `make clean ROBOT=<robot>` to clear one robot's build folder. Switching robots does not require a clean.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Richardxrz/heavy_27/blob/main/README.md) | Full English section after the Chinese one: hardware, differences from basic_framework, build, configuration |
| [`AGENTS.md`](https://github.com/Richardxrz/heavy_27/blob/main/AGENTS.md) | Code style, commit and contribution rules |
| `application/robot_def.h` | Robot selector and the message structs and enums shared by chassis, gimbal and shooter |
| [`application/`](https://github.com/Richardxrz/heavy_27/tree/main/application) | Robot behavior: `chassis`, `gimbal`, `shoot`, `cmd`, plus the `sentry` and `infantry` folders |
| `module/motor/` | Motor drivers: DJI, DM, XM, servo, stepper; DJI notes in `DJImotor/dji_motor.md` |
| `module/message_center/message_center.md` | Notes on the publish-subscribe system that links the applications |
| `module/BMI088/bmi088.md` | IMU notes, including calibration parameters |
| [`module/`](https://github.com/Richardxrz/heavy_27/tree/main/module) | Also holds PID, LQR, Kalman and EKF code, referee system, supercapacitor, multi-board CAN and daemon modules |
| [`bsp/`](https://github.com/Richardxrz/heavy_27/tree/main/bsp) | Wrappers for STM32H7 peripherals: CAN, USART, SPI, IIC, PWM, ADC, GPIO, USB, flash, DWT, log |
| [`Core/`](https://github.com/Richardxrz/heavy_27/tree/main/Core) | CubeMX-generated peripheral, FreeRTOS and interrupt code |
| [`Makefile`](https://github.com/Richardxrz/heavy_27/blob/main/Makefile) | Build script and robot variant block |
| [`cmsis-dap-h7.cfg`](https://github.com/Richardxrz/heavy_27/blob/main/cmsis-dap-h7.cfg) | By its name, a CMSIS-DAP debugger configuration for the H7; the README does not describe it |

## Good to know

- Code is split into `bsp`, `module` and `application`. Applications exchange data through message center topics and do not include each other directly.
- A daemon watches module heartbeats and calls a callback on timeout so the robot can enter a safe state. Attitude estimation runs at about 1 kHz in its own FreeRTOS task.
- Compared with basic_framework, HT and LK motor drivers are removed, as are the IST8310 magnetometer, OLED, Bluetooth and TFminiPlus LiDAR modules. An XM motor driver is added.
- The README says the referee system protocol and task were fixed, but does not say what was wrong or which protocol version is used.
- Only sentry and infantry are included. For another robot, copy `application/sentry/`, add an `#elif defined(ROBOT_<NEW>)` branch in `robot_def.h` and a matching branch in the Makefile.
- Not stated: wiring, CAN IDs, motor models, chassis type, compiler version, or results on a real robot. Check these in the code before powering motors.
- MIT license, Copyright (c) 2025 Meta-Team. The base framework is also MIT, Copyright (c) 2022 NeoZng / Even. Keep both notices when reusing the code.
- The repository was created and last changed on 2026-11-23 and has 0 stars, so there is no sign of outside use or later maintenance.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
