# SaLTRMF4A-Dart: dart firmware for the RoboMaster Type A board, ShanghaiTech University

<!-- source: https://github.com/SaLTed114/SaLTRMF4A-Dart -->
<!-- section: embedded/dart-drone-control -->
<!-- about: C++20 and FreeRTOS dart firmware for the RoboMaster Type A board from ShanghaiTech University, with a rubber-band test bench, 1 kHz data recording and sensor guides. -->

C++20 and FreeRTOS firmware for the dart project of the ShanghaiTech University RoboMaster team, running on the RoboMaster Type A board (STM32F427IIH6). It includes a separate rubber-band test bench firmware and Python data recording tools. The README does not say how complete the launch sequence is.

[Repository](https://github.com/SaLTed114/SaLTRMF4A-Dart) · C · Magician (ShanghaiTech University) · license: not stated · last change 2026-12-09

## What you need

- RoboMaster development board Type A (STM32F427IIH6)
- CMake and Arm GNU Toolchain, on PATH or through STM32CubeCLT
- PowerShell for the build and flash scripts
- STM32CubeMX to edit the hardware configuration in `aboard.ioc`
- DBUS remote controller
- DJI motors on CAN1
- BRT38 draw-wire sensor on CAN2
- BSQ load cell transmitter on RS485
- Servo on TIM4_CH1 (PD12), 50 Hz, for the dart release

## Build and run

1. If you use STM32CubeCLT, run `Copy-Item tools/config.example.json tools/config.local.json` and set `stm32CubeCltRoot` to its install folder. Skip this if the tools are already on PATH.
2. Check the setup: `.\tools\scripts\check-env.ps1 -Operation Build,Flash`
3. Build: `.\tools\build.ps1`
4. Flash the existing build: `.\tools\flash.ps1 -SkipBuild`
5. Press RESET on the board by hand after flashing.
6. Check the start: the buzzer plays one pattern of two short beeps and one long beep, then the green LED keeps fading in and out.
7. For Release builds, flash options and VS Code debugging, read `tools/README.md`.

## Where things are

| Path | What is there |
|---|---|
| `docs/framework.md` | Default components, dependency interfaces and startup order |
| `docs/business.md` | Guide to adding a project module, using the DJI motor example |
| `docs/dart-bench.md` | Separate `DartBench` firmware, rubber-band calibration and servo endpoint calibration |
| `docs/dart-trace.md` | Recording and exporting dart data at 1 kHz |
| `docs/devices/` | Wiring and use of the draw-wire sensor, load cell, motors, inputs, 24 V outputs and servo |
| [`business/`](https://github.com/SaLTed114/SaLTRMF4A-Dart/tree/master/business) | Project modules, with DJI motor and trace examples in `business/examples/` |
| [`app/`](https://github.com/SaLTed114/SaLTRMF4A-Dart/tree/master/app) | Application wiring, framework assembly and base components |
| [`devices/`](https://github.com/SaLTed114/SaLTRMF4A-Dart/tree/master/devices) | Reusable device drivers |
| [`algorithm/`](https://github.com/SaLTed114/SaLTRMF4A-Dart/tree/master/algorithm) | Reusable algorithms that do not depend on the HAL or the RTOS |
| [`board/`](https://github.com/SaLTed114/SaLTRMF4A-Dart/tree/master/board) | Pin and peripheral mapping for the Type A board |
| [`tools/`](https://github.com/SaLTed114/SaLTRMF4A-Dart/tree/master/tools) | Build, flash and debug scripts, plus Python tools in `tools/python/trace/` |
| [`aboard.ioc`](https://github.com/SaLTed114/SaLTRMF4A-Dart/blob/master/aboard.ioc) | STM32CubeMX project, the source of the hardware configuration |

## Good to know

- No license is stated in the README or the GitHub listing, so ask the authors before reusing the code.
- The repository was created on 2026-12-07 and last changed on 2026-12-09. The README gives no test results, launch accuracy or competition record.
- By default the firmware starts only status indication, CAN1/CAN2 communication and the DBUS receiver. The DJI motor and trace examples must be connected in the Application code.
- USB CDC is initialized at startup, but its application send and receive tasks run only after a call to `usb().start()`.
- The rubber-band bench uses its own firmware, `DartBench`, separate from the default one. The README only links to its guide.
- Handwritten code that hooks into CubeMX-generated files belongs in the `USER CODE` areas. Hardware changes start in `aboard.ioc`.
- The board has four switchable 24 V outputs with a control interface, described in `docs/devices/power-outputs.md`. Servo voltage limits are in `docs/devices/servo.md`.
- For another board, expect to change `board/`, `aboard.ioc`, the startup file and the linker script, since these target the Type A board and STM32F427.
- The README does not link to mechanical drawings, a parts list or wiring schematics for the launcher. This note is based on the README and file list only; the linked guides were not read.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
