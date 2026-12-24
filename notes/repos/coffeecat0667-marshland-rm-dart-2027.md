# Marshland: RoboMaster 2027 dart launcher control program in C++23 (team not known)

<!-- source: https://github.com/CoffeeCat0667/Marshland_RM_Dart_2027 -->
<!-- section: embedded/dart-drone-control -->
<!-- about: Early-stage C++23 control program for a 2027 four-dart launcher on Ubuntu ARM64, with detailed design documents but only 2 of 19 modules implemented. -->

Main control program for a RoboMaster 2027 dart launcher, designed to fire four darts automatically with SBUS and web manual control. The team is not named. It is mostly design documents so far: per the README only 2 of 19 modules have code, and the program shuts down right after starting.

[Repository](https://github.com/CoffeeCat0667/Marshland_RM_Dart_2027) · C++ · 2027 · license: not stated · last change 2026-11-12

## What you need

- Ubuntu 22.04 ARM64 computer with SocketCAN (CAN0, 1 Mbps), I2C, GPIO and UART
- Cross-compile setup: WSL Ubuntu with cmake 3.16 or newer, make or ninja, g++-aarch64-linux-gnu; the authors use CLion
- Compiler with C++23 support (the README names GCC 13.3)
- 6 CAN motors: 2 for charging, 1 yaw, 1 force adjustment, 2 M3508 for reloading
- PCA9685A 16-channel PWM board at address 0x40 on /dev/i2c-7
- MG996R 180 degree servos: 1 for ammo feed, 1 for firing
- 2 limit switches on the charging mechanism, used for homing
- WFLY ET16S remote control with SBUS receiver (16 channels, 100000 baud 8E2, hardware inverted)
- Vision system that sends yaw speed in rpm and a yaw-in-position flag over TCP port 10001

## Build and run

1. Install `cmake`, `make` or `ninja`, and `g++-aarch64-linux-gnu` in WSL Ubuntu, or build directly on the ARM64 computer. x86 builds are blocked by `CMakeLists.txt`.
2. Configure from the repository root: `cmake -S . -B build-arm64 -DCMAKE_BUILD_TYPE=Debug -DCMAKE_TOOLCHAIN_FILE=cmake/aarch64-linux-gnu.toolchain.cmake` (the README uses the author's own source path for `-S`).
3. Build: `cmake --build build-arm64`
4. Check the result: `file build-arm64/marshland` should report an ELF 64-bit ARM aarch64 program.
5. In CLion, use a WSL toolchain that points to the aarch64 gcc and g++, then enable the `arm64-debug` or `arm64-release` preset from `CMakePresets.json`.

## Where things are

| Path | What is there |
|---|---|
| [`PLAN.md`](https://github.com/CoffeeCat0667/Marshland_RM_Dart_2027/blob/main/PLAN.md) | Known defects and the plan to fix them before modules are connected |
| `Design/PRD.md` | Requirements, version 0.10 |
| `Design/PEF.md` | Program flow, version 1.5: four-dart sequence, control priority, emergency stop, recovery |
| `Design/Interface.md` | Layers, module boundaries and external interfaces, version 1.5 |
| `Design/Config.md` | Configuration table, version 0.8: the only allowed source for numeric values |
| `Design/Atomic/` | Detailed specification for each of the 19 modules |
| [`Atoms/`](https://github.com/CoffeeCat0667/Marshland_RM_Dart_2027/tree/main/Atoms) | One folder per module, plus shared types in Public/; only ATOM-01 and ATOM-02 are implemented per the README |
| [`Entry.cpp`](https://github.com/CoffeeCat0667/Marshland_RM_Dart_2027/blob/main/Entry.cpp) | Program entry point; builds the objects and calls start |
| [`cmake/`](https://github.com/CoffeeCat0667/Marshland_RM_Dart_2027/tree/main/cmake) | Toolchain file for aarch64 cross-compiling |
| [`Docs/`](https://github.com/CoffeeCat0667/Marshland_RM_Dart_2027/tree/main/Docs) | Device reference material, such as the C620 ESC manual |
| [`Lib/`](https://github.com/CoffeeCat0667/Marshland_RM_Dart_2027/tree/main/Lib) | Reference libraries, such as a PCA9685A driver |
| [`Tests/`](https://github.com/CoffeeCat0667/Marshland_RM_Dart_2027/tree/main/Tests) | Tests folder; the README does not describe it and says unit tests are not set up |

## Good to know

- Not usable on a launcher yet. Only startup/shutdown and the state machine with control priority have code. CAN, motors, servos, SBUS, vision, web, configuration and the firing sequence are placeholders.
- Open bugs listed: normal module registration is rejected at startup, the program does not stay running, the web can clear the stop-fire flag without the required SBUS check, and state access lacks common synchronization.
- Planned sequence: dart 1 is charge, set force, vision yaw, fire. Darts 2 to 4 add reload lift, ammo feed, a 2 s wait and reload lower after charging.
- Control priority is SBUS, then web, then automatic. Software emergency stop overrides all, latches, and needs a person to confirm release. No hardware emergency stop is planned in this version.
- Safety risk in the design: if vision gives no yaw response for 30 s, the program marks yaw as in position and clears the stop-fire flag. Review this before reuse.
- The planned web server on port 10000 has no login or permission levels, so anyone on the network could send commands.
- Design timing: 20 ms motor, CAN and SBUS cycle, 100 ms maximum control cycle, 200 ms motor offline timeout, 75 C motor temperature threshold. Threads use normal Linux scheduling, so it is not hard real-time.
- Still undecided: reload motor CAN IDs and PID, limit switch GPIO pins, some servo channels and firing angles, and calibration values. The default PID for motors 1 to 4 is only Kp 3, Ki 0, Kd 0.
- No license is stated, so ask the author before reusing code. The README status may be out of date: its design baseline is 2026-10-10, the last repository change is 2026-11-12, and it gives no test results on hardware.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
