# qdu-rm-mcu: infantry and hero firmware for DJI Type C board, Qingdao University, 2022

<!-- source: https://github.com/qsheeeeen/qdu-rm-mcu -->
<!-- section: embedded/robot-code -->
<!-- about: Archived 2022 C firmware from Qingdao University for infantry and hero robots on the DJI Type C board, with robot and operator chosen by USB command line. -->

C firmware for RoboMaster infantry and hero robots from WEILAI, the Qingdao University team. One image holds the settings for several robots and operators, chosen over a USB command line. The README still marks it as in development and testing, and the repository is archived.

[Repository](https://github.com/qsheeeeen/qdu-rm-mcu) · C · WEILAI (Qingdao University) · 2022 · license: GPL-3.0 · last change 2022-03-27

## What you need

- DJI Type C board (STM32F407)
- Ubuntu, native or in WSL 2 (recommended; the README says the project is not tied to one OS or IDE)
- `cmake`, `gcc-arm-none-eabi`, `ninja-build` (no versions given)
- J-Link debug probe and driver
- SEGGER Ozone for flashing and debugging
- Visual Studio Code with the C/C++ and CMake extensions (recommended)
- FreeRTOS and STM32 HAL

## Build and run

1. Install the tools: `sudo apt install cmake gcc-arm-none-eabi ninja-build`
2. Clone with submodules: `git clone --recursive https://github.com/qsheeeeen/qdu-rm-mcu.git` (the README uses the Gitee mirror). If already cloned without them, run `git submodule init && git submodule update`.
3. Configure from the repository root: `cmake -DCMAKE_TOOLCHAIN_FILE:STRING=cmake/arm-none-eabi.cmake -H. -B./build -G Ninja`
4. Build: `cd build && ninja`. In VS Code, pick the build type and then build.
5. On native Ubuntu, install the J-Link driver and Ozone for Linux, then flash and debug from Ozone.
6. On WSL with WSLg, install the J-Link driver on Windows and Ozone for Linux in WSL, then connect to the J-Link over the network.
7. On WSL without WSLg, install the J-Link driver and Ozone on Windows, connect the J-Link by USB, and correct the paths in the Ozone project.
8. After flashing, use the USB command line to select the robot and operator, calibrate the board and read back parameter sets. The README does not list the commands.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/qsheeeeen/qdu-rm-mcu/blob/2022/README.md) | Build and debug steps, folder table, system diagrams (Chinese) |
| `src/module` | Abstractions of the robot's mechanisms, which together make up a robot |
| `src/thread` | Independent threads that run the modules, plus communication and attitude estimation |
| `src/component` | Self-contained components that do not depend on other folders |
| `src/component/comp_pid.c` | PID controller, named in the README as the PID reference |
| `src/device` | Drivers for devices outside the board, built on HAL and bsp |
| `src/bsp` | Board support for on-board peripherals; start here to port to another board |
| `src/middleware` | RTOS-based services used by the threads |
| `src/firmware` | Firmware entry point |
| [`cmake/`](https://github.com/qsheeeeen/qdu-rm-mcu/tree/2022/cmake) | CMake scripts, including the toolchain file `arm-none-eabi.cmake` |
| [`ozone/`](https://github.com/qsheeeeen/qdu-rm-mcu/tree/2022/ozone) | By its name, the Ozone debugger project files |
| [`doc/`](https://github.com/qsheeeeen/qdu-rm-mcu/tree/2022/doc) | Project documents |

## Good to know

- One firmware image serves all supported robots and operators. The aim is to flash once and switch by command line, which cuts maintenance and mistakes.
- The code was written from scratch after studying DJI's official code, other teams' code and PX4. Software layers, gimbal control and the chassis mixer with CAN control groups follow PX4 documentation.
- The library index lists power limiting, supercapacitor control and referee system UI. The README shows the operator UI in a picture but does not explain power limiting or the supercapacitor.
- The README claims strong real-time behavior and low CPU use but gives no measurements.
- OpenOCD instructions are only a TODO, so J-Link with Ozone is the only documented way to flash and debug.
- Unfinished in the TODO list: TinyUSB, memory protection with the MPU, and hardware-in-the-loop simulation with Gazebo. Use of CCM RAM is marked done.
- The README text does not give motor models, wiring, CAN IDs or tuning steps. The hardware block diagram is an image and says only that all devices are official DJI parts.
- The repository is archived and last changed on 2022-03-27. Check referee system protocol code and power rules against the current season before use.
- License is GPL-3.0: if you distribute firmware based on this code, you must provide its source under the same license.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
