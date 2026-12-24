# two_link_arm: two-joint arm control training project on the SJTU Jiaolong 2023 framework

<!-- source: https://github.com/jingyi-code/two_link_arm -->
<!-- section: embedded/engineer-control -->
<!-- about: Two-joint arm control training project with full code and a fill-in student copy, for STM32F407 on the SJTU Jiaolong 2023 framework. -->

Midterm training project for a two-joint arm, built on the 2023 embedded control framework of team Jiaolong (Shanghai Jiao Tong University). It holds full arm code (kinematics, trajectory planning) and a student copy with those parts left blank plus a task sheet. It is not code for a competition robot.

[Repository](https://github.com/jingyi-code/two_link_arm) · C · Jiaoloong (Shanghai Jiao Tong University) · license: not stated · last change 2026-11-11

## What you need

- RoboMaster Development Board Type C (STM32F407); the index names STM32F407 as the target
- The framework also supports Development Board Type A (STM32F427)
- STM32CubeMX with the HAL library
- FreeRTOS
- Keil MDK-ARM with ARM Compiler 6 and MicroLIB, or CMake with arm-none-eabi-gcc
- MinGW Make on Windows, or make on Linux
- OpenOCD and a debug probe; the README example uses ST-Link

## Build and run

1. In the root `CMakeLists.txt`, set the board: `set(mcu "stm32f407")` for Type C or `set(mcu "stm32f427")` for Type A.
2. Create a `build` folder if it is missing (it is not in the top-level file list), then run `cd build`.
3. Windows: `cmake .. -G "MinGW Makefiles" -DCMAKE_BUILD_TYPE=RelWithDebInfo`, then `mingw32-make -j`.
4. Linux: `cmake .. -DCMAKE_BUILD_TYPE=RelWithDebInfo`, then `make -j`.
5. Flash with ST-Link: `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg -c 'program RM_frame.elf verify reset exit'`.
6. Keil alternative: use the project in `mcu/stm32f407/MDK-ARM` with compiler version 6 and MicroLIB. Add the include paths and defines from README section 2.1.
7. In the Keil defines, keep only the one for your board: `STM32F407xx` for Type C or `STM32F427xx` for Type A.

## Where things are

| Path | What is there |
|---|---|
| [`training/`](https://github.com/jingyi-code/two_link_arm/tree/main/training) | By its name, the training material; the README does not describe it, so look here first for the student copy and task sheet |
| [`app/`](https://github.com/jingyi-code/two_link_arm/tree/main/app) | Application code such as control and the arm |
| [`base/`](https://github.com/jingyi-code/two_link_arm/tree/main/base) | Framework packages: board peripherals (`bsp`), common functions and algorithms, IMU, motor, remote control |
| [`interface/`](https://github.com/jingyi-code/two_link_arm/tree/main/interface) | Glue code between the framework and the MCU drivers |
| [`mcu/`](https://github.com/jingyi-code/two_link_arm/tree/main/mcu) | Driver source and CubeMX/Keil project files for each MCU |
| [`lib/`](https://github.com/jingyi-code/two_link_arm/tree/main/lib) | External libraries, including `arm_math` |
| [`tests/`](https://github.com/jingyi-code/two_link_arm/tree/main/tests) | Test folder; contents not described in the README |
| [`doc/`](https://github.com/jingyi-code/two_link_arm/tree/main/doc) | Documentation |
| [`.config/`](https://github.com/jingyi-code/two_link_arm/tree/main/.config) | OpenOCD flashing config and Serial Studio debug config |
| [`.backup/`](https://github.com/jingyi-code/two_link_arm/tree/main/.backup) | Backups of modified FreeRTOS and USB CDC source, and VSCode settings |
| [`CMakeLists.txt`](https://github.com/jingyi-code/two_link_arm/blob/main/CMakeLists.txt) | Build file; the `mcu` variable selects the board |
| [`UPDATE.md`](https://github.com/jingyi-code/two_link_arm/blob/main/UPDATE.md) | By its name, the change log; contents not seen |

## Good to know

- The README is the general 2023 framework README. It says nothing about the two-joint arm, the exercise, the motors, link lengths or wiring.
- The index entry says the student copy compiles but was not run on an arm. No measured results are given.
- No license is stated, so reuse terms are unknown. Ask the author before copying code.
- Keil with ARM Compiler 6 gives many FreeRTOS errors after CubeMX generates code, because the bundled RVDS port files do not support that compiler. The framework replaces them with files from a newer FreeRTOS; steps are in `.backup/freertos/README.txt`.
- Source comments may be in Chinese. Files should be UTF-8, while Keil defaults to GB2312, so change the Keil encoding setting before editing.
- The framework is meant to move to other MCUs with small changes. Code style follows the Google C++ guide.
- The repository was created and last changed on 2026-11-11 and has 0 stars, so there is no sign of outside use.
- This note is based on the README, the top-level file list and the index entry. The source code and task sheet were not read.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
