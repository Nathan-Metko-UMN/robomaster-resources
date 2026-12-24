# Foray MCU: multi-robot C++17 firmware, Zhaoqing University (Foray), season 2027

<!-- source: https://github.com/ZQU-Foray/foray_mcu -->
<!-- section: embedded/frameworks -->
<!-- about: Layered C++17 firmware by Foray (Zhaoqing University) for infantry and sentry gimbal and chassis boards on DM-MC02 and DM-MC01, with FreeRTOS or bare metal and PC unit tests. -->

Embedded controller firmware for RoboMaster robots by team Foray of Zhaoqing University. Build profiles exist for infantry and sentry, each split into a gimbal board and a chassis board. It is a recent rebuild of older team firmware; the README does not state how far it has been tested on robots.

[Repository](https://github.com/ZQU-Foray/foray_mcu) · C · Foray (Zhaoqing University) · 2027 · license: not stated · last change 2026-12-24

## What you need

- DM-MC02 board (STM32H723): infantry gimbal, infantry chassis and sentry gimbal
- DM-MC01 board (STM32C593): sentry chassis
- CMake 3.22 or newer, and Ninja
- Arm GNU toolchain; the baseline version is xPack GCC 15.2.1
- GCC or Clang on the PC for host unit tests
- OpenOCD and a CMSIS-DAP debug probe for flashing
- STM32 HAL/LL, FreeRTOS, ST USB Device and CMSIS
- Infantry chassis: 4 drive wheels plus 4 steering motors (swerve), IMU, referee system, current meter, link to the gimbal board
- Sentry chassis: 4 omni wheels, IMU, referee system, current meter, link to the gimbal board

## Build and run

1. Set `ARM_GCC_ROOT` to the Arm GNU toolchain root, or put `arm-none-eabi-gcc` on PATH. Keep local paths in `CMakeUserPresets.json`, which is not committed.
2. Build the DM-MC02 bring-up firmware: `cmake --preset arm-debug && cmake --build --preset arm-debug`. Output is `build/arm-debug/firmware_bringup_dm_mc02` as elf, bin, hex and map.
3. Flash it with `cmake --build --preset arm-debug --target flash`. This overwrites the firmware on the chip.
4. Build the DM-MC01 bring-up firmware: `cmake --preset arm-m33-debug && cmake --build --preset arm-m33-debug`. For flashing, read `tool/flash/README.md`.
5. Infantry gimbal: `cmake --preset arm-release -B build/arm-release-gimbal -DPROFILE=infantry_gimbal_dm_mc02`, then `cmake --build build/arm-release-gimbal`. For the chassis, replace `gimbal` with `chassis`.
6. Sentry chassis: `cmake --preset sentry-chassis-release`, then `cmake --build --preset sentry-chassis-release`. Use the Release build on the board.
7. Sentry gimbal: `cmake --preset sentry-gimbal-release`, then `cmake --build --preset sentry-gimbal-release`.
8. Run unit tests on a PC: `cmake --preset host-tests && cmake --build --preset host-tests && ctest --preset host-tests`.

## Where things are

| Path | What is there |
|---|---|
| [`config/`](https://github.com/ZQU-Foray/foray_mcu/tree/dev/config) | `profiles/` selects board, features and OS (`profile.cmake`) and holds parameters (`params.hpp`); `assembly/` builds the objects and task table |
| [`app/`](https://github.com/ZQU-Foray/foray_mcu/tree/dev/app) | Robot functions such as IMU, chassis, gimbal, remote, launch and PC link; `topics/` defines all topics |
| [`src/`](https://github.com/ZQU-Foray/foray_mcu/tree/dev/src) | Reusable framework: hardware interfaces, boot, middleware, algorithms, device drivers |
| `src/middleware/robolink` | Encoder and decoder for the RoboLink v0.2 protocol to the onboard computer |
| [`platform/`](https://github.com/ZQU-Foray/foray_mcu/tree/dev/platform) | Vendor and board code such as `st/dm_mc02`, FreeRTOS and bare-metal OS layers, and mocks for tests |
| [`test/`](https://github.com/ZQU-Foray/foray_mcu/tree/dev/test) | Unit and integration tests that run on a PC with ctest |
| [`tool/`](https://github.com/ZQU-Foray/foray_mcu/tree/dev/tool) | Flashing, debugging, data replay, code generation and CI scripts |
| `tool/robolink/README.md` | Guide for the PC link probe script `link_probe.py` |
| [`CMakePresets.json`](https://github.com/ZQU-Foray/foray_mcu/blob/dev/CMakePresets.json) | Build presets for firmware, host tests and the standalone framework |
| [`docs/`](https://github.com/ZQU-Foray/foray_mcu/tree/dev/docs) | Architecture, reviews, migration notes and decision evidence |
| [`plan.md`](https://github.com/ZQU-Foray/foray_mcu/blob/dev/plan.md) | Phased work plan and progress; read it to judge completeness |
| [`decision.md`](https://github.com/ZQU-Foray/foray_mcu/blob/dev/decision.md) | Log of engineering decisions, including those behind the rebuild |

## Good to know

- Apps exchange data only through topics and may not depend on `platform/` or `config/`. They expose init and step functions and contain no RTOS calls.
- The OS layer has FreeRTOS and bare-metal versions. The framework in `src/` must build without the product code; the `framework` and `framework-m0plus` presets do this.
- The code is C++17 without RTTI, exceptions or heap allocation. C is limited to points forced by external code, such as startup entry, HAL callbacks and interrupt entries.
- For another robot, add a profile under `config/profiles/` with its board, features, OS and parameters. A new board also needs code under `platform/`. `-DPROFILE` is the only firmware build switch.
- The onboard computer connects over USB CDC using RoboLink v0.2. The protocol is specified in a separate repository, `foray_interfaces`, so you need that document to write the PC side.
- The older `baseline` firmware can only be built from the tag `archive/pre-rebuild`.
- The README names profiles only for infantry and sentry. It gives no motor models, wiring, control loop rates or test results.
- No license is stated, so reuse terms are unclear. Ask the team before copying code.
- The repository was created 2026-10-26 and last changed 2026-12-24, so expect changes. The README is in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
