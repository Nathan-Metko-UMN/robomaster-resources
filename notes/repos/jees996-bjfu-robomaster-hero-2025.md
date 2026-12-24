# BJFU Hero 2025: STM32F407 hero robot firmware, Forestry Wolves, 2025 season

<!-- source: https://github.com/Jees996/BJFU-Robomaster-Hero-2025 -->
<!-- section: embedded/robot-code -->
<!-- about: STM32F407 firmware for Beijing Forestry University's 2025 hero robot, using HAL, FreeRTOS and Keil MDK, with a build guide but no hardware description. -->

Competition firmware for the 2025 hero robot of the Forestry Wolves, Beijing Forestry University. It runs on an STM32F407 with STM32 HAL and FreeRTOS and is built in Keil MDK. The README covers building and troubleshooting but does not describe the robot or its control features.

[Repository](https://github.com/Jees996/BJFU-Robomaster-Hero-2025) · C · Forestry Wolves (Beijing Forestry University) · 2025 · license: No license file; README says all rights reserved · last change 2026-04-03

## What you need

- STM32F407 main controller (exact board not stated)
- Keil MDK (uVision), version not stated
- ST-Link or J-Link debug probe
- STM32 HAL and CMSIS (in `Drivers/`)
- FreeRTOS (configured in `Inc/FreeRTOSConfig.h`)
- STM32CubeMX, only to edit or regenerate from `Hero.ioc`

## Build and run

1. Clone this repository: `git clone https://github.com/Jees996/BJFU-Robomaster-Hero-2025`. The README's own clone command points to a different repository, `BJFU-Forestry-Wolves/Hero-code`.
2. Check that your Keil compiler version matches the project settings, because the README warns of FreeRTOS compatibility problems with compiler 6.
3. Open `MDK-ARM/Hero.uvprojx` in Keil, select the target and compiler toolchain, and click Build.
4. If headers or libraries are missing, confirm that `Drivers/` and `Inc/` are in the Keil include paths.
5. Connect an ST-Link or J-Link, then use Download in Keil to flash the board and Start/Stop Debug Session to debug.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Jees996/BJFU-Robomaster-Hero-2025/blob/main/README.md) | Build, flash and troubleshooting guide, in Chinese |
| `MDK-ARM/Hero.uvprojx` | Keil project file to open first |
| [`Hero.ioc`](https://github.com/Jees996/BJFU-Robomaster-Hero-2025/blob/main/Hero.ioc) | CubeMX configuration file |
| `Src/main.c` | System initialization and task creation |
| [`Src/`](https://github.com/Jees996/BJFU-Robomaster-Hero-2025/tree/main/Src) | Source code |
| `Inc/FreeRTOSConfig.h` | FreeRTOS clock, stack and priority settings |
| `Inc/stm32f4xx_hal_conf.h` | HAL configuration |
| `MDK-ARM/startup_stm32f407xx.s` | Startup assembly for the STM32F407 |
| [`Drivers/`](https://github.com/Jees996/BJFU-Robomaster-Hero-2025/tree/main/Drivers) | STM32 HAL, CMSIS and third-party drivers |
| [`Middlewares/`](https://github.com/Jees996/BJFU-Robomaster-Hero-2025/tree/main/Middlewares) | Middleware folder; contents not described in the README |

## Good to know

- The README does not list motors, ESCs, sensors, wiring, CAN IDs, chassis type or shooter design. You would have to recover these from the source code and `Hero.ioc`.
- No control methods, tuning values or measured results are given, so the README offers no basis for judging performance.
- The README names `Algorithm/`, `Application/`, `Periphal/` and `Modules/` as code folders, but they are not at the top level. Their location is not stated.
- For FreeRTOS faults, the README says to check clock, stack size and priorities in `Inc/FreeRTOSConfig.h`, or switch to a toolchain compatible with the project.
- For HardFault or MemoryFault crashes, it advises getting a backtrace in the Keil debugger and checking interrupt priorities and the HAL interrupt settings.
- No license file is present, and the README ends with an all rights reserved notice in the name of Jees996 (Leexian). Ask the author before reusing code.
- The README gives no steps for adapting the code to another robot.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
