# Caliper: STM32H723 embedded control framework in C11 without CubeMX

<!-- source: https://github.com/Zerius486/caliper -->
<!-- section: embedded/frameworks -->
<!-- about: C11 and FreeRTOS control framework for STM32H723 RoboMaster robots, configured from one TOML file instead of CubeMX, with motor drivers, control algorithms, referee protocol and PC tests. -->

C11 and FreeRTOS firmware framework by GitHub user Zerius486 for RoboMaster robots with a gimbal, chassis and shooter on an STM32H723. One TOML file replaces the CubeMX project. It covers drivers, control algorithms, application tasks and PC-side tests. No robot type, team or on-robot results are given.

[Repository](https://github.com/Zerius486/caliper) · C · license: MITNC-1.0 (MIT + NO CLAUDE) · last change 2026-12-22

## What you need

- STM32H723 main controller (exact board not named in the README)
- BMI088 IMU on SPI
- DJI, DM or LK motors on FDCAN 1/2/3
- DT7 remote control receiver
- `arm-none-eabi-gcc`
- `cmake` 3.22 or newer, and `ninja`
- `stm32cube_cli` v0.2.0 or newer, installed with `uv`
- FreeRTOS (source is in `third_party/`)
- Optional: onboard computer running the author's auto-aim framework `vernier`

## Build and run

1. Install the generator tool: `uv tool install git+https://github.com/Zerius486/stm32cube_cli.git@v0.2.0`
2. Check the toolchain: `stm32 doctor`
3. Set clocks, peripherals and DMA in `stm32.toml`, then run `stm32 gen` to fetch HAL/CMSIS and write init code and the linker script to `generated/`
4. Build Debug with `stm32 build`, or Release with `stm32 build -r`
5. For the RMUC referee protocol, configure CMake with `-DREFEREE_MODE=RMUC`, toolchain file `cmake/gcc-arm-none-eabi.cmake` and a separate build folder, then run `cmake --build` on it
6. Check memory use and the largest symbols: `stm32 size --top 15`
7. Build, flash and open a 921600 baud serial monitor: `stm32 flash -B -m`
8. Run all tests on a PC without hardware: `./tests/host/run_all_tests.sh`

## Where things are

| Path | What is there |
|---|---|
| [`stm32.toml`](https://github.com/Zerius486/caliper/blob/main/stm32.toml) | Hardware configuration: clocks, TIM6 time base, memory regions, peripherals and DMA |
| `docs/manual-application.md` | Guide to connecting and extending the application layer |
| `docs/algorithms.md` | Theory and mathematical models of the algorithms |
| `board/board_main.c` | MPU setup in `board_pre_init()` and `main()` |
| `board/board_rtos.c` | FreeRTOS thread creation, stack overflow and allocation failure hooks |
| `caliper/src/bsp` | UART, SPI, FDCAN, PWM, watchdog, ring stream and timing code |
| `caliper/src/device` | DJI/DM/LK motors, BMI088, DT7 remote and the `PeripheralGuard` state machine |
| `caliper/src/algorithm` | EKF, Kalman filter, PID, LADRC, power allocation, chassis dynamics, system identification |
| `caliper/src/app` | Manager, gimbal, chassis and shooter tasks, referee system and vision protocol |
| `tests/host/` | PC tests with hardware stubs for drivers, protocols and algorithms |
| [`CMakePresets.json`](https://github.com/Zerius486/caliper/blob/main/CMakePresets.json) | Debug and Release Ninja presets |

## Good to know

- HAL/CMSIS sources and generated init code are not in the repository. The build depends on the author's own `stm32cube_cli`, which downloads the official files as needed.
- The MPU marks `RAM_D2` (32 KB at `0x30000000`) non-cacheable so DMA and the D-Cache stay consistent. It also blocks speculative FMC/OCTOSPI access to avoid an AXI bus deadlock.
- Six serial ports receive through circular DMA. Two are RS485 with hardware direction control and one is a receive-only SBUS input.
- `PeripheralGuard` forces zero output when a device disconnects or is disabled.
- The referee protocol, RMUL or RMUC, is chosen at compile time, so changing competition format means rebuilding and reflashing.
- For another robot or board, expect to edit `stm32.toml` and the application layer. The README gives no wiring, pin map, motor IDs or tuning values.
- The README reports no measured control performance and does not say the code has run on a competition robot. The described tests run on a PC with hardware stubs.
- The license is MITNC-1.0, which the README describes as "MIT + NO CLAUDE". GitHub does not recognize it as a standard license. Read `LICENSE` before using the code; its terms are not in the README.
- The repository was created 2026-12-09, last changed 2026-12-22 and has 0 stars, so it is very new. The README is in Chinese; the language of the two manuals in `docs/` was not checked.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
