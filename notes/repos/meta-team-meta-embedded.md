# Meta-Embedded: ChibiOS robot firmware for RoboMaster Board Type A, Meta Team (ZJU-UIUC), 2024

<!-- source: https://github.com/Meta-Team/Meta-Embedded -->
<!-- section: embedded/robot-code -->
<!-- about: Meta team (ZJU-UIUC) 2024 ChibiOS firmware in C and C++ for infantry, hero, engineer and sentry on the RoboMaster Type A board, with unit tests and tuning programs. -->

C and C++ firmware by the Meta team of the ZJU-UIUC Institute for infantry, hero, engineer and sentry, with configuration folders for a drone and a haptic device. One CMake project holds all robots, plus unit tests and parameter tuning programs. The README does not say how complete each robot is.

[Repository](https://github.com/Meta-Team/Meta-Embedded) · C · Meta (ZJU-UIUC Institute, Zhejiang University) · 2024 · license: not stated · last change 2024-07-29 · **[Code tour](../code-tours/meta-team-meta-embedded.md)**

## What you need

- RoboMaster Development Board Type A (STM32); board files exist for `rm_board_2017` and `rm_board_2018_a`
- DJI motors on CAN bus
- MPU6500 gyroscope and IST8310, used by the AHRS module
- ChibiOS/RT (source in `os/`)
- CMSIS DSP library (in `cmsis/`)
- CMake
- OpenOCD (configuration in `config/`)

## Build and run

1. Choose the robot by switching the CMake target; `CMakeLists.txt` is the main build configuration.
2. Set motor IDs and PID parameters for your robot in its folder under `application/vehicles`.
3. A `compile_cli.sh` script sits at the top level. The README does not describe it, so read it before running it.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Meta-Team/Meta-Embedded/blob/master/README.md) | Bilingual overview with an annotated source tree, updated March 13, 2024 |
| [`CMakeLists.txt`](https://github.com/Meta-Team/Meta-Embedded/blob/master/CMakeLists.txt) | Main CMake configuration with the build targets |
| [`config/`](https://github.com/Meta-Team/Meta-Embedded/tree/master/config) | CMake and OpenOCD configuration, helper scripts |
| [`dev/`](https://github.com/Meta-Team/Meta-Embedded/tree/master/dev) | The team's own source code; the paths below appear to sit inside it |
| `application/vehicles` | Per-robot settings such as motor IDs and PID values: aerial, engineer, haptic_device, hero, infantry, sentry |
| `application/unit_tests` | Tests for AHRS, buzzer, chassis, LED, OLED, referee system, remote, SD card, sentry chassis and USB |
| `application/param_adjusts` | Parameter tuning programs for the chassis and infantry |
| `interface/ahrs` | IMU drivers and attitude calculation |
| `interface/can` | CAN send/receive and DJI motor feedback |
| `interface/usb_com` | USB virtual serial port (CDC) |
| `scheduler` | Control threads, including PID control of CAN motors in `CANMotorController.cpp` |
| `logic` | Higher-level control, including the mecanum wheel chassis and haptic device |

## Good to know

- The README gives no build or flash commands and names no compiler version. It sends readers to the project wiki at https://github.com/Meta-Team/Meta-Infantry/wiki, which was not read for this note.
- No license is stated, so ask the team about reuse terms before copying code.
- Board support covers the 2017 board and the 2018 Type A board only. Another board would need its own pin and MCU configuration files under `board_pin`.
- Modules are C++ classes, and threads handle the calls and data passing between them.
- The documented chassis logic is for mecanum wheels and includes velocity decomposition. The README does not mention swerve, omni wheel or wheel-legged chassis.
- The README warns that some interfaces change often, that some schedulers and logic code may be refactored, and that `module` may be merged into `common`.
- A `.gitmodules` file is present, so the project uses git submodules. The README does not explain how to fetch them.
- The README reports no performance measurements or known bugs. The last repository change was on 2024-07-29.

## Known problems and fixes

- **Wiki link for the GCC-ARM-NONE-EABI toolchain on Windows leads to a deprecated page** The docs now add https://developer.arm.com/downloads/-/arm-gnu-toolchain-downloads. The old link was kept on purpose: the newer toolchain was untested with this firmware, so fall back to the old version if you hit incompatibilities. ([issue 20](https://github.com/Meta-Team/Meta-Embedded/issues/20))
- **Possible chassis over-power risk in CapacitorSetThread (chassis_logic.cpp)** The code calls CapacitorIF::set_power(95.0) whenever power buffer minus 0.1 x chassis power is above 5.0, and only otherwise uses 0.8 x chassis_power_limit. The reporter flagged this as a risk; a reply asked for details and none followed. Not confirmed; check it before reuse. ([issue 30](https://github.com/Meta-Team/Meta-Embedded/issues/30))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
