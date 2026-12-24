# RM2026: multi-robot firmware and wheel-leg simulations, team not known, 2025-2026 season

<!-- source: https://github.com/kunkunwei/RM2026 -->
<!-- section: embedded/robot-code -->
<!-- about: 2025-2026 STM32 firmware for wheel-legged infantry, hero, drone, sentry and dart, with MATLAB wheel-leg simulations and motor PC tools; hero not fully tested, dart likely buggy. -->

One season's collection of separate C/C++ firmware projects for wheel-legged infantry, hero, drone, sentry and dart, plus MATLAB simulations and motor PC tools. Published by GitHub user kunkunwei. The infantry balances, jumps and compensates for wheel slip; the mecanum hero is not fully tested and the dart code is likely buggy.

[Repository](https://github.com/kunkunwei/RM2026) · C · 2026 · license: not stated · last change 2026-04-08 · **[Code tour](../code-tours/kunkunwei-rm2026.md)**

## What you need

- STM32 main controller; one hero folder name points to an STM32F407 with the HAL library
- ST-Link or J-Link debugger, depending on the board
- ARM GCC toolchain (`arm-none-eabi-gcc`)
- CLion or VS Code with CMake
- MATLAB for the wheel-legged simulations (version not stated)
- Damiao and LK (Lingkong) motors, implied by the PC tools
- Zhangdatou stepper motor for the `fw/` project

## Build and run

1. Pick one project folder, for example `wheel_leg_infantry/`, `gimbal_ground/` or `new_hero/`. Each is a separate project.
2. Look inside it for its own `README.md` or `docs/`, then for an entry file: `*.ioc` (CubeMX), `*.uvprojx` (Keil) or `CMakeLists.txt` (CMake).
3. Set up the compiler, linker script, peripheral libraries and download method that the project requires.
4. Flash and debug with ST-Link or J-Link, depending on the hardware.
5. For simulation, open the scripts or projects in `Wheel-legged-robot-MATLAB-simulation-collection-main/` with MATLAB.

## Where things are

| Path | What is there |
|---|---|
| [`wheel_leg_infantry/`](https://github.com/kunkunwei/RM2026/tree/master/wheel_leg_infantry) | Wheel-legged infantry firmware: balancing, jumping and slip compensation done |
| [`gimbal_ground/`](https://github.com/kunkunwei/RM2026/tree/master/gimbal_ground) | Gimbal firmware for the wheel-legged robot |
| [`Wheel-legged-robot-MATLAB-simulation-collection-main/`](https://github.com/kunkunwei/RM2026/tree/master/Wheel-legged-robot-MATLAB-simulation-collection-main) | Collection of MATLAB simulations and reference material for wheel-legged robots |
| [`new_hero/`](https://github.com/kunkunwei/RM2026/tree/master/new_hero) | Mecanum wheel hero firmware, not fully tested |
| [`RM_PRIME_f407_Template_HAL-hero/`](https://github.com/kunkunwei/RM2026/tree/master/RM_PRIME_f407_Template_HAL-hero) | Another hero version, rewritten by a person named Zhou Zhou and later modified by the author |
| [`gimbal_fly/`](https://github.com/kunkunwei/RM2026/tree/master/gimbal_fly) | Drone gimbal firmware |
| [`Sentinel_Gimbal`](https://github.com/kunkunwei/RM2026/blob/master/Sentinel_Gimbal) | Sentry gimbal; listed without a trailing slash, unlike the other folders |
| [`Feibiao_V1/`](https://github.com/kunkunwei/RM2026/tree/master/Feibiao_V1) | Dart project, first version, written in a hurry |
| [`fw/`](https://github.com/kunkunwei/RM2026/tree/master/fw) | Zhangdatou stepper motor project |
| [`My_NewChassis/`](https://github.com/kunkunwei/RM2026/tree/master/My_NewChassis) | Handwritten new chassis project that the author calls of little use |

## Good to know

- The wheel-legged infantry still lacks driving forward while spinning. The author lists this as work to be added.
- `new_hero/` was not fully tested after it was written; the author describes it as barely usable.
- The author expects many bugs in the dart project `Feibiao_V1/` and calls the code in `RM_PRIME_f407_Template_HAL-hero/` messy.
- The README gives only general setup advice. It has no exact build commands, wiring, board list, pin map or tuning values for any robot.
- `Sentinel_Gimbal` appears in the file list without a trailing slash, so it may be a submodule link or a plain file. Check that it has content after cloning.
- One more top-level folder, with a Chinese name meaning PC software, holds tools for Damiao and LK motors: visualization, parameter tuning and communication.
- No license is stated, and the README says none has been specified. Ask the author before reusing code.
- No measured results are given, such as jump height, speed or control loop rate. This note is based on the README and top-level file list only, not the source code.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
