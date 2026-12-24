# sentry27-jelly: RMUL sentry firmware for STM32F407 (2027 season, team not stated)

<!-- source: https://github.com/miu20250609/sentry27-jelly -->
<!-- section: embedded/robot-code -->
<!-- about: STM32F407 C firmware for a 2027 RMUL sentry with BSP, Module and APP layers on FreeRTOS, with beginner guides and known yaw motor, feeder and gimbal faults. -->

C firmware for a University League sentry robot, on STM32 HAL and FreeRTOS, split into BSP, Module and APP layers. It runs chassis, gimbal and shooter control. The README lists open mechanical faults and unfinished tuning, so treat it as work in progress.

[Repository](https://github.com/miu20250609/sentry27-jelly) · C · 2027 · license: not stated · last change 2026-12-22

## What you need

- STM32F407 main controller (CubeMX file is named `standard_robot_c.ioc`)
- MS9025 motor on the large yaw gimbal (replaced an MF9025)
- 6020 motors on the gimbal, voltage controlled
- 3D-printed feeder wheel
- DAPLink or ST-Link debug probe
- CLion 2025.3.1.1
- MinGW 11.0 w64, CMake 4.1.2, Ninja, GCC
- GDB 16.3 and OpenOCD
- Onboard computer (protocol notes exist for NUC and NX)

## Build and run

1. Set up the CLion embedded toolchain. The README links a Bilibili video for this step.
2. Create the folder `build/Debug` in the project root.
3. Run `cmake --preset Debug` in the terminal.
4. Build the project in CLion.
5. Select OpenOCD and load the board config: `dap_f4.cfg` for DAPLink or `stlink_f4.cfg` for ST-Link.
6. Set the reset option to stop (halt), then flash the board.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/miu20250609/sentry27-jelly/blob/main/readme.md) | Architecture, toolchain versions, build steps and the ordered list of open problems |
| [`Guide_for_Beginner/`](https://github.com/miu20250609/sentry27-jelly/tree/main/Guide_for_Beginner) | Two guides: how a new member gets started, and how to read the code |
| [`APP/`](https://github.com/miu20250609/sentry27-jelly/tree/main/APP) | Application layer: chassis, gimbal and other robot functions |
| [`Module/`](https://github.com/miu20250609/sentry27-jelly/tree/main/Module) | Device layer: motor control, onboard-computer protocol and similar modules |
| [`BSP/`](https://github.com/miu20250609/sentry27-jelly/tree/main/BSP) | Wrappers over HAL for USART, CAN, PWM and other peripherals |
| [`standard_robot_c.ioc`](https://github.com/miu20250609/sentry27-jelly/blob/main/standard_robot_c.ioc) | STM32CubeMX pin and peripheral configuration |
| [`CMakeLists.txt`](https://github.com/miu20250609/sentry27-jelly/blob/main/CMakeLists.txt) | Build file; new modules must be added here |
| [`CMakePresets.json`](https://github.com/miu20250609/sentry27-jelly/blob/main/CMakePresets.json) | CMake presets, including `Debug` |
| [`dap_f4.cfg`](https://github.com/miu20250609/sentry27-jelly/blob/main/dap_f4.cfg) | OpenOCD config for DAPLink; `stlink_f4.cfg` is the ST-Link version |
| [`AGENTS.md`](https://github.com/miu20250609/sentry27-jelly/blob/main/AGENTS.md) | Top-level file, not described in the README |

## Good to know

- Large yaw gimbal: the MS9025 motor reaches only 20 rpm, which the author calls unusable. The motor must be replaced.
- The chassis is two years old. Before the motor swap, the large gimbal wobbled slightly in roll while spinning. The cause was not found, and the whole chassis may need replacing.
- The worn 3D-printed feeder wheel jams, so the feeder target speed and speed PID are untested.
- The gimbal now uses cascaded angle and speed loops with P gain only. Friction sometimes jumps when it pitches back up from a low angle, and adding I or D caused oscillation, so a variable steady-state error remains.
- Control from the onboard computer still needs joint testing with the vision group. The author advises preparing a semi-autonomous mode with a gimbal operator in case auto-aim is not finished.
- Code structure: much of the logic sits in `chassis.c` and `gimbal.c`. The author wants to split it into separate FreeRTOS tasks, and to replace the mailbox serial sender with direct DMA.
- `daemon.c` only drives a color-changing LED that shows the scheduler is alive. There is no device offline detection.
- To port to another robot, the stated aim is to change mainly the APP layer and a few modules. Motor data and units are not unified across brands, so swapping motors still takes code edits.
- No license is stated. For missing or fixed modules (WFLY remote, VESC motor), the author points to `da-zhexue/wheelleg_dm` and the `robovolley26` branch of `da-zhexue/sentry26`. Wiring, to-do and protocol notes have Chinese file names.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
