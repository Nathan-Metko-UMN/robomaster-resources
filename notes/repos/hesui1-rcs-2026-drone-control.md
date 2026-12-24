# RCS_2026_Drone_Control: drone gimbal and shooter firmware, RCS (Xiamen University), 2026

<!-- source: https://github.com/HeSui1/RCS_2026_Drone_Control -->
<!-- section: embedded/dart-drone-control -->
<!-- about: C firmware for a 2026 RoboMaster drone's gimbal and shooter on the DM MC-02 (STM32H723) board, with FreeRTOS, message passing, referee UI, and Keil and CMake projects. -->

STM32H7 embedded control firmware for the gimbal and shooter of a RoboMaster drone, written in C by team RCS of Xiamen University. It runs on one board and, per the README, ran stably at a 2026 regional. Chassis control is only a template.

[Repository](https://github.com/HeSui1/RCS_2026_Drone_Control) · C · RCS (Xiamen University) · 2026 · license: MIT · last change 2026-12-14 · **[Code tour](../code-tours/hesui1-rcs-2026-drone-control.md)**

## What you need

- Damiao (DM) MC-02 board with STM32H723VGT6
- DAPLink or ST-Link debug probe
- Windows 11 (the team's development system)
- Keil V5.40 with Arm Compiler V6.22, for the Keil project
- GNU Arm toolchain, for the CMake project
- Visual Studio 2026 with VisualGDB (the team's preferred setup)
- STM32CubeMX, to change pin and peripheral settings
- STM32 HAL and FreeRTOS (both included in the repository)

## Build and run

1. Choose one of the two project setups: Keil or CMake. The README says they are kept compatible.
2. Keil: open `MDK-ARM/RCS_H7.uvprojx`.
3. Visual Studio with VisualGDB: open `RCS_H7/RCS_H7.sln`, which sits next to the VisualGDB CMake project file `RCS_H7.vgdbcmake`.
4. To change pins, clocks or peripherals, edit `RCS_H7.ioc` in STM32CubeMX.
5. Connect a DAPLink or ST-Link probe for live hardware debugging. VisualGDB can plot variables as waveforms without sending them over serial.

## Where things are

| Path | What is there |
|---|---|
| [`USER/Application/Task/`](https://github.com/HeSui1/RCS_2026_Drone_Control/tree/main/USER/Application/Task) | Robot logic: operator input, mode switching, mechanism control and status display |
| [`USER/Components/`](https://github.com/HeSui1/RCS_2026_Drone_Control/tree/main/USER/Components) | Device drivers, algorithms, controllers and the message system (Device, Algorithm, Controller, Message) |
| [`USER/BSP/`](https://github.com/HeSui1/RCS_2026_Drone_Control/tree/main/USER/BSP) | Wrappers for CAN, UART, SPI and PWM, with DMA, cache maintenance and communication recovery |
| [`Core/Src/freertos.c`](https://github.com/HeSui1/RCS_2026_Drone_Control/blob/main/Core/Src/freertos.c) | Where all FreeRTOS tasks are created |
| [`RCS_H7.ioc`](https://github.com/HeSui1/RCS_2026_Drone_Control/blob/main/RCS_H7.ioc) | STM32CubeMX configuration |
| [`MDK-ARM/RCS_H7.uvprojx`](https://github.com/HeSui1/RCS_2026_Drone_Control/blob/main/MDK-ARM/RCS_H7.uvprojx) | Keil project |
| [`RCS_H7/RCS_H7.sln`](https://github.com/HeSui1/RCS_2026_Drone_Control/blob/main/RCS_H7/RCS_H7.sln) | Visual Studio solution for VisualGDB |
| [`CMakeLists.txt`](https://github.com/HeSui1/RCS_2026_Drone_Control/blob/main/CMakeLists.txt) | CMake build, with presets in `CMakePresets.json` |
| [`Document/README.pdf`](https://github.com/HeSui1/RCS_2026_Drone_Control/blob/main/Document/README.pdf) | COD team README, cited as the reference for IMU calibration |
| [`Document/`](https://github.com/HeSui1/RCS_2026_Drone_Control/tree/main/Document) | Also holds two RoboMaster 2026 PDFs: the referee system protocol V1.3.0 and the operator client UI manual |
| [`NOTICE.md`](https://github.com/HeSui1/RCS_2026_Drone_Control/blob/main/NOTICE.md) | Attribution for the code this project is based on |

## Good to know

- The README gives no written build or flash commands. It links to a setup guide on Feishu (a Chinese document site), which was not read for this note.
- Six tasks: `INS_Task` (IMU attitude and heating), `Control_Task` (commands), `Robot_Task` (gimbal, then shooter), `CAN_Task` (motor loops), `Detect_Task` (online checks, serial recovery) and `Referee_Task` (UI).
- `Control_Task` swaps commands and feedback with the gimbal and shooter through `message_center`. Each subscriber holds only the newest message, so do not use it for events that must all be handled.
- The README warns that the message component and shared data interfaces are not guaranteed to be thread-safe snapshots. Some data bypasses messages, such as attitude read through `INS_GetOutput()`.
- Parameters live with their module: gimbal limits in the gimbal module, shooter values in the shooter module. `robot_def.h` holds only board type and whole-robot state.
- For another robot, `chassis/` has only parameter and interface templates. Dual-board macros exist, but that communication and control path may be incomplete. Gimbal and shooter are single-instance.
- Open to-do items: finish chassis control, update the referee system for the 2027 season, and clean up the IMU temperature PID and algorithms, then recalibrate to reduce drift.
- The README does not list the motors, IMU model, remote control, vision protocol or shooter hardware, and gives no measured performance figures.
- MIT license; `NOTICE.md` covers retained third-party rights. Based on the COD team's H7 template (Liaoning), with architecture ideas from Hunan University's `basic_framework`.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
