# fashejigou: three-friction-wheel shooter and J4310 yaw gimbal test bench firmware

<!-- source: https://github.com/huj911419-ctrl/fashejigou -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: STM32H723 (DM-MC02) firmware with separate speed-control test benches for a three-friction-wheel shooter and a DM-J4310 yaw gimbal axis, with host tests and USB diagnostics. -->

STM32H723 firmware with two separate test benches: speed control of a shooter with three friction wheels, and speed control of a DM-J4310 gimbal yaw axis. Built on Meta-Embedded-NG, whose sentry and infantry targets remain. It is not a complete firing system. The bench author's team is not stated.

[Repository](https://github.com/huj911419-ctrl/fashejigou) · C · license: MIT · last change 2026-10-19

## What you need

- DaMiao DM-MC02 board (STM32H723VGT6, up to 550 MHz, 1 MB flash)
- Friction wheel bench: three M3508 motors with C620 ESCs, wheels 120 degrees apart
- Gimbal bench: one DaMiao DM-J4310 motor
- DBUS remote control receiver (UART5 on the gimbal bench); the base framework lists DT7
- BMI088 IMU (on the DM-MC02 board)
- GNU Arm Embedded toolchain (`arm-none-eabi-gcc`) and Make
- Debug probe and flashing tool, for example CMSIS-DAP with OpenOCD, or Ozone
- Host tests: GCC or Clang, CMake 3.21+, Python 3

## Build and run

1. Get the code: `git clone https://github.com/huj911419-ctrl/fashejigou.git`, then `cd fashejigou`.
2. Optional tests without hardware: `cmake -S tests -B build/host-tests`, `cmake --build build/host-tests --parallel`, `ctest --test-dir build/host-tests --output-on-failure`. `python3 tests/verify_offline.py` is a scripted alternative.
3. Check motor bus, IDs, directions, speeds and limits against your wiring in `application/friction_bench/friction_config.h` or `application/gimbal_bench/gimbal_config.h`.
4. Choose which modules are compiled in (remote, motors, IMU, attitude, USB, parameters) in `application/bench_features.h`.
5. Build the friction wheel bench: `make -f Makefile.friction -j8`. Output goes to `build/friction_bench/`.
6. Or build the yaw bench: `make -f Makefile.gimbal -j8`. Output goes to `build/gimbal_bench/`.
7. Flash the `.hex` or `.bin` with your own programmer, for example OpenOCD with CMSIS-DAP. The Makefile has no flash target; `cmsis-dap-h7.cfg` is in the top folder.
8. On the friction wheel bench, use USB commands such as `status` and `log` to read state and fault causes. See `application/friction_bench/USB_LOG.md`.

## Where things are

| Path | What is there |
|---|---|
| `application/friction_bench/` | Three-friction-wheel bench: README, `friction_config.h`, remote control notes (`REMOTE.md`) and USB log notes (`USB_LOG.md`) |
| `application/gimbal_bench/` | J4310 yaw bench: README, `gimbal_config.h` and `IMU.md` on BMI088 sampling, calibration and attitude |
| `application/bench_features.h` | Per-module feature switches for the benches |
| `docs/architecture/control-system.md` | Control structure and planned control path |
| `application/gimbal_control/` | Takes timestamped angular velocity commands, independent of the remote protocol |
| `application/robot_cmd/` | Maps remote channels, directions and dead zones to control requests |
| `application/diagnostics/` | USB diagnostics: snapshots, logs, reasons for blocked operation, event history |
| `application/parameters/` | Parameter packages with version, units and CRC; import and export from a PC |
| `application/runtime/` | Event history, interval statistics and the continuous-angle PI core |
| [`module/`](https://github.com/huj911419-ctrl/fashejigou/tree/main/module) | Reusable code: DBUS, DaMiao protocol, speed and angle logic, attitude, motor drivers, algorithms |
| [`bsp/`](https://github.com/huj911419-ctrl/fashejigou/tree/main/bsp) | Board layer for CAN, UART, USB, SPI, queues and timing |
| [`tests/`](https://github.com/huj911419-ctrl/fashejigou/tree/main/tests) | Host tests with stand-in interfaces, and a README on coverage and limits |

## Good to know

- Reaching target wheel speed is not treated as permission to fire. Muzzle speed and sustained temperature rise still need separate acceptance tests, and the README gives no measured values for them.
- The yaw bench controls speed only. It does not hold an angle or stabilize with the IMU. An angle PI core has been tested as an algorithm, but that does not mean it is connected to the motor.
- IMU mounting axes still need to be confirmed. The six-axis BMI088 cannot give a drift-free absolute heading.
- Parameter changes are applied to RAM while the bench is disabled. Two-slot storage logic is tested, but real flash storage and loading at startup are not connected yet.
- Host tests cover algorithms, protocols, configuration and fault rules. They do not model full motor physics, real interrupt timing or power faults.
- Units differ: friction wheel rpm means motor rotor speed, the DaMiao speed target is in rad/s, and current commands are raw protocol values.
- Plain `make` builds the sentry target, not a bench. Use the bench makefiles, or `make ROBOT=friction_bench` and `make ROBOT=gimbal_bench`.
- Meta-Embedded-NG is a port of Hunan University YueLu's `basic_framework` from STM32F407 (DJI C-board) to STM32H723. It adds an XM motor driver and drops the HT and LK drivers.
- MIT license, Copyright (c) 2025 Meta-Team; `basic_framework` is also MIT, Copyright (c) 2022 NeoZng / Even. The project overview and bench sections of the README are in Chinese; the base framework section also has an English version.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
