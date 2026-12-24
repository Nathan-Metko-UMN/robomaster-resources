# Hero-code: STM32F407 hero robot firmware, BJFU Forestry Wolves, season 2025

<!-- source: https://github.com/BJFU-Forestry-Wolves/Hero-code -->
<!-- section: embedded/robot-code -->
<!-- about: Keil MDK firmware for the BJFU Forestry Wolves 2025 hero on STM32F407 with HAL and FreeRTOS; build steps are given, robot hardware is not documented. -->

Embedded C firmware for the 2025 season hero of Forestry Wolves (Beijing Forestry University). It runs on an STM32F407 with STM32 HAL and FreeRTOS and is built in Keil MDK. The README covers building and layout but does not describe the robot, its control features or how finished the code is.

[Repository](https://github.com/BJFU-Forestry-Wolves/Hero-code) · C · Forestry Wolves (Beijing Forestry University) · 2025 · license: All rights reserved (README notice, no license file) · last change 2026-02-25

## What you need

- STM32F407 main controller (exact board not stated)
- Keil MDK (uVision); version not stated
- ST-Link or J-Link debug probe
- STM32CubeMX, only to edit or regenerate from `Hero.ioc`
- STM32F4 HAL driver, CMSIS and FreeRTOS (README places HAL and CMSIS in `Drivers/`)

## Build and run

1. Clone: `git clone https://github.com/BJFU-Forestry-Wolves/Hero-code.git`
2. Check which Arm compiler the Keil project selects. The README warns of FreeRTOS compatibility trouble with compiler V6, so also review `Inc/FreeRTOSConfig.h`.
3. Open `MDK-ARM/Hero.uvprojx` in Keil, pick the target and toolchain, then click Build.
4. If headers or libraries are missing, confirm that `Drivers/` and `Inc/` are in the Keil include paths.
5. Connect an ST-Link or J-Link, download the firmware from Keil and start a debug session to run it.

## Where things are

| Path | What is there |
|---|---|
| [`Src/main.c`](https://github.com/BJFU-Forestry-Wolves/Hero-code/blob/main/Src/main.c) | System initialization and task creation; start reading here |
| [`Src/`](https://github.com/BJFU-Forestry-Wolves/Hero-code/tree/main/Src) | Source code: peripheral drivers, system files and application logic, per the README |
| [`Inc/`](https://github.com/BJFU-Forestry-Wolves/Hero-code/tree/main/Inc) | Global headers for peripherals and system configuration |
| [`Inc/FreeRTOSConfig.h`](https://github.com/BJFU-Forestry-Wolves/Hero-code/blob/main/Inc/FreeRTOSConfig.h) | FreeRTOS clock, stack and priority settings |
| [`Inc/stm32f4xx_hal_conf.h`](https://github.com/BJFU-Forestry-Wolves/Hero-code/blob/main/Inc/stm32f4xx_hal_conf.h) | STM32 HAL configuration |
| [`Hero.ioc`](https://github.com/BJFU-Forestry-Wolves/Hero-code/blob/main/Hero.ioc) | CubeMX project; open it to see the pin and peripheral setup |
| [`MDK-ARM/Hero.uvprojx`](https://github.com/BJFU-Forestry-Wolves/Hero-code/blob/main/MDK-ARM/Hero.uvprojx) | Keil project file |
| [`MDK-ARM/startup_stm32f407xx.s`](https://github.com/BJFU-Forestry-Wolves/Hero-code/blob/main/MDK-ARM/startup_stm32f407xx.s) | Startup assembly, which identifies the STM32F407 target |
| [`Drivers/`](https://github.com/BJFU-Forestry-Wolves/Hero-code/tree/main/Drivers) | STM32 HAL and CMSIS; 1581 of the 2346 listed files |
| [`Middlewares/`](https://github.com/BJFU-Forestry-Wolves/Hero-code/tree/main/Middlewares) | 36 files, not described in the README |
| [`chesai-git/`](https://github.com/BJFU-Forestry-Wolves/Hero-code/tree/main/chesai-git) | 592 files, not described in the README; contents unknown |

## Good to know

- The README gives no motor models, CAN IDs, wiring, chassis type, shooter design, operator controls or tuning values. Expect to recover these from the source and `Hero.ioc`.
- No measured results or competition performance are reported.
- The README lists `Algorithm/`, `Application/`, `Periphal/`, `Modules/` and `gimbal_task/`, but none of them is at the top level. They may sit inside another folder or be out of date.
- The top-level folder `chesai-git/` holds 592 files and is not explained. Check whether it is a second copy of the code before deciding which version to use.
- For a HardFault or MemoryFault, the README advises a backtrace in the Keil debugger and a check of interrupt priorities and the HAL priority grouping.
- No license file is present, and the README ends with an "All Rights Reserved" copyright notice dated 2025. Ask the maintainers before reusing code.
- Only a Keil workflow is documented; the README gives no GCC, CMake or command-line build.
- The repository was created 2024-11-09 and last changed 2026-02-25.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
