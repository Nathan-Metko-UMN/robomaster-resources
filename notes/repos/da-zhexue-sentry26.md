# sentry26: RM2026 sentry firmware for STM32F407, post-season rewrite (team not stated)

<!-- source: https://github.com/da-zhexue/sentry26 -->
<!-- section: embedded/robot-code -->
<!-- about: C firmware for an RM2026 sentry on STM32F407 with HAL, FreeRTOS and a three-layer structure, built with CMake in CLion, with known gimbal and feeder wheel problems listed. -->

C firmware for a 2026-season sentry robot, by GitHub user da-zhexue, built on STM32 HAL and FreeRTOS. It covers chassis, gimbal, shooter and the link to the onboard computer. It was refactored after the season; gimbal tuning, the feeder wheel and vision integration are unfinished.

[Repository](https://github.com/da-zhexue/sentry26) · C · 2026 · license: not stated · last change 2026-11-28 · **[Code tour](../code-tours/da-zhexue-sentry26.md)**

## What you need

- STM32F407 main controller; the CubeMX project is named `standard_robot_c`
- DAPLink or ST-Link debug probe
- Motors named: 6020 on the gimbal, MS9025 on the large gimbal (previously MF9025)
- CLion 2025.3.1.1
- MinGW 11.0 w64, CMake 4.1.2, Ninja
- GCC as C compiler, GDB 16.3
- OpenOCD for flashing
- STM32 HAL and FreeRTOS (versions not stated)

## Build and run

1. Set up the CLion embedded toolchain. The README links a Bilibili video for this step.
2. Create the folder `build/Debug` in the repository root.
3. Run `cmake --preset Debug` in the terminal, then build the project in CLion.
4. Choose OpenOCD as the debug server and load the board config: `dap_f4.cfg` for DAPLink or `stlink_f4.cfg` for ST-Link.
5. Set the reset option to stop (halt), then flash the board.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/da-zhexue/sentry26/blob/main/readme.md) | Architecture, toolchain, build steps and a prioritized list of open problems (Chinese) |
| [`Guide_for_Beginner/`](https://github.com/da-zhexue/sentry26/tree/main/Guide_for_Beginner) | Two Chinese guides: how a new member gets started, and how to read the code |
| [`APP/`](https://github.com/da-zhexue/sentry26/tree/main/APP) | Application layer: combines modules into robot functions such as chassis and gimbal |
| [`Module/`](https://github.com/da-zhexue/sentry26/tree/main/Module) | Device layer: motor control, onboard computer protocol and similar |
| [`BSP/`](https://github.com/da-zhexue/sentry26/tree/main/BSP) | Wrappers over HAL for USART, CAN, PWM and other peripherals |
| [`Core/`](https://github.com/da-zhexue/sentry26/tree/main/Core) | By its name, the CubeMX-generated startup and peripheral setup code |
| [`standard_robot_c.ioc`](https://github.com/da-zhexue/sentry26/blob/main/standard_robot_c.ioc) | STM32CubeMX project with pin and peripheral configuration |
| [`CMakeLists.txt`](https://github.com/da-zhexue/sentry26/blob/main/CMakeLists.txt) | Build file; add any new module here |
| [`CMakePresets.json`](https://github.com/da-zhexue/sentry26/blob/main/CMakePresets.json) | CMake presets, including `Debug` |
| [`dap_f4.cfg`](https://github.com/da-zhexue/sentry26/blob/main/dap_f4.cfg) | OpenOCD config for DAPLink |
| [`stlink_f4.cfg`](https://github.com/da-zhexue/sentry26/blob/main/stlink_f4.cfg) | OpenOCD config for ST-Link |
| [`MDK-ARM/`](https://github.com/da-zhexue/sentry26/tree/main/MDK-ARM) | By its name, a Keil project folder; the README only documents the CMake build |

## Good to know

- Three layers (BSP, Module, APP) separate drivers from robot logic. The author's aim is that a new robot type or hardware change needs edits mainly in APP and a few modules.
- The large gimbal is not usable as is: its MF9025 motor was moved to a wheel-legged robot and the MS9025 replacement reaches only 20 rpm. The author says it must be replaced.
- Mechanical faults limit tuning. Before the motor swap, the large gimbal rocked slightly in roll while spinning; the mechanical group says the whole two-year-old chassis may need replacing. The worn 3D-printed feeder wheel jams, so its target speed and PID are untested.
- Gimbal control is now a cascade of angle and speed loops, both P-only. Friction sometimes jumps when it moves back up from a low angle; adding I or D caused oscillation, so a steady-state error remains. The author says most of these causes are guesses.
- Gimbal behavior under onboard computer control may differ from remote control. The author urges early joint testing with the vision group and a semi-autonomous or operator-controlled fallback in case auto-aim is not ready.
- Much of the logic still sits in two long files, `chassis.c` and `gimbal.c`. Splitting the control loops into separate FreeRTOS tasks is planned and now possible because module registration was decoupled.
- `daemon.c` only cycles an LED color to show the scheduler is alive. It does not detect offline devices. Motor feedback units and names also differ between motor brands.
- The author points to the `robovolley26` branch and the `da-zhexue/wheelleg_dm` repository for fixed modules and extra ones, such as a WFLY remote and VESC motors. Copy them in and add them to `CMakeLists.txt`.
- No license is stated. The README gives no wiring diagram, CAN ID list, full parts list or performance figures.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
