# RoboMaster Dart 2.0: dart launcher firmware by MechaX, 2023 season

<!-- source: https://github.com/WRtidE/RoboMaster_Dart_2.0 -->
<!-- section: embedded/dart-drone-control -->
<!-- about: MechaX 2023 dart launcher firmware for STM32F427 with FreeRTOS: four M3508 friction wheel motors, M2006 loader, stepper yaw, and 16 m and 25 m presets. -->

Embedded control firmware for MechaX's dart launcher at the 2023 University Championship (RMUC). It runs the friction wheels, loading and yaw aiming from a DJI remote. Semi-automatic and manual modes are described; the fully automatic mode is only reserved.

[Repository](https://github.com/WRtidE/RoboMaster_Dart_2.0) · C · MechaX (Chongqing University) · 2023 · license: not stated · last change 2026-05-14

## What you need

- STM32F427IIH6 main controller, 180 MHz
- 4 x DJI M3508 motors (friction wheels)
- 1 x DJI M2006 motor (loader)
- Stepper motor for yaw (model not stated)
- DJI remote control with SBUS receiver
- ST-Link debugger (SWD)
- PlatformIO, VSCode plugin recommended
- ARM GCC toolchain `toolchain-gccarmnoneeabi ~1.90301`
- FreeRTOS (CMSIS-OS v1) and STM32F4xx HAL, both in the project tree

## Build and run

1. Install PlatformIO and connect the board through an ST-Link.
2. Build: `cd Dart_2`, then `pio run`.
3. Flash: `pio run --target upload`.
4. Debug: `pio debug`.
5. Pick the mode with a three-position switch on the remote: up is reserved for a fully automatic outpost mode, middle is semi-automatic, down is manual adjustment.
6. Semi-automatic: yaw turns to the preset base angle, the operator loads and fires by hand, then yaw returns to center.
7. Manual: load with the stick and set friction wheel speed with a switch. The two range presets are 16 m (outpost) and 25 m (base).

## Where things are

| Path | What is there |
|---|---|
| `Dart_2/platformio.ini` | PlatformIO project configuration |
| `Dart_2/Src/task/` | Task code for yaw aiming, loading and launching |
| `Dart_2/Inc/task/` | Headers for those tasks |
| `Dart_2/Src/app/` | CAN receive, PID and remote control code |
| `Dart_2/Src/bsp/` | Board support for CAN and the remote receiver |
| `Dart_2/Src/device/` | Motor code |
| `Dart_2/Src/freertos.c` | FreeRTOS task definitions |
| `Dart_2/Src/main.c` | Main entry point |
| [`README.md`](https://github.com/WRtidE/RoboMaster_Dart_2.0/blob/main/README.md) | Overview, modes, build commands and CAN IDs, in Chinese |

## Good to know

- Three FreeRTOS tasks (launch, reload, yaw aiming) share one global `dart_control` struct that holds five motors, their speed and reset PID controllers, state flags and speed presets.
- All five motors are on CAN1: feedback IDs `0x201` to `0x205`, control IDs `0x200` for motors 0-3 and `0x1FF` for motor 4.
- The 16 m and 25 m presets are the fields `speed_16` and `speed_25`. The README gives no wheel speed values, so expect to tune them for your own launcher.
- No hit rate, spread or other test results are given.
- The README does not mention mechanical drawings, wiring diagrams or the yaw stepper's driver and pins.
- A separate Chinese usage guide sits in the top folder next to the README. Its contents were not available for this note.
- No license is stated for the team's code. The README points to a license note in the repository, but none is in the top-level file list. ST and FreeRTOS code carries its own copyright.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
