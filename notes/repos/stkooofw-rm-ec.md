# RMEC: embedded control framework for RoboMaster C board and DM-MC02 (team not known)

<!-- source: https://github.com/StKooofw/RM-EC -->
<!-- section: embedded/frameworks -->
<!-- about: Six-layer C firmware framework for RoboMaster C board and DM-MC02 with CMake builds, FreeRTOS, BMI088 examples, host tests and a wheeled robot entry; some hardware items are untested. -->

C firmware framework with six layers, shared drivers and algorithms, and bench examples for the RoboMaster Development Board C and the Damiao DM-MC02. It also has a wheeled robot build for both boards. FreeRTOS and BMI088 are tested on both boards; other items are still pending. The README names no team.

[Repository](https://github.com/StKooofw/RM-EC) · C · license: see repository · last change 2026-12-24

## What you need

- RoboMaster Development Board C (STM32F407) or Damiao DM-MC02 (STM32H7)
- Debug probe: the README setup uses ST-LINK for Board C and a Horco probe for DM-MC02
- Windows with Visual Studio 2022, C++ desktop workload (MSVC C11 host tests)
- CMake 3.21 or newer, Ninja, Git
- xPack ARM GCC 13.3.1-1.1
- FreeRTOS V11.3.3 and STM32H7 CMSIS/HAL, fetched by setup scripts from GitHub
- Python 3.10 or newer for the team tools
- VS Code (optional; tasks and settings included)
- OpenOCD for the attach configurations

## Build and run

1. Open Developer PowerShell for VS 2022 in the repository root. Run the host tests: `cmake --preset host-debug`, `cmake --build --preset host-debug --parallel 2`, `ctest --preset host-debug`.
2. Set `$env:ARM_GNU_TOOLCHAIN_BIN` to the `bin` folder of the unpacked xPack ARM GCC 13.3.1-1.1.
3. Fetch dependencies: `cmake -P tools/setup/board-c-deps.cmake` for Board C, `cmake -P tools/setup/dmmc02-deps.cmake` for DM-MC02, and `cmake -P tools/setup/dmmc02-freertos.cmake` for either board.
4. Build the Board C IMU example: `cmake --preset f407-bmi088-debug`, then `cmake --build --preset f407-bmi088-debug --parallel 2`.
5. Build the DM-MC02 IMU example: `cmake --preset dmmc02-bmi088-debug`, then `cmake --build --preset dmmc02-bmi088-debug --parallel 2`.
6. Before flashing, follow `docs/development/dmmc02_debug_workflow.md`: identify the target, check protection, read two full backups of affected sectors, then verify and read back after writing.
7. Set `RMEC_OPENOCD` and `RMEC_OPENOCD_SCRIPTS`, attach with the ELF that matches the flashed image, pause, and watch `rmec_bmi088_example_output`. `valid=true` means the six-axis data is usable.
8. For the wheeled robot, configure and build preset `f407-robot-debug` or `dmmc02-robot-debug`. Read `robots/wheeled/README.md` first for assembly, serial port mapping and limits.

## Where things are

| Path | What is there |
|---|---|
| `docs/architecture/overview.md` | Six-layer architecture, dependency rules, scope of the first release |
| `docs/architecture/capability-matrix.md` | Per-module board coverage, test results and open items |
| `docs/development/team_workflow.md` | Onboarding, module development, review and version handover |
| `docs/development/dmmc02_debug_workflow.md` | Debug and flashing procedure |
| `docs/modules/` | Module notes: BMI088, CAN bench, ADC/TIM/RS485, maturity |
| `application/bmi088_example/bmi088_example.c` | IMU example shared by both boards |
| `robots/wheeled/` | Wheeled robot entry, bench configuration, README with limits |
| [`components/`](https://github.com/StKooofw/RM-EC/tree/main/components) | Shared drivers, algorithms, communication and system services |
| [`bsp/`](https://github.com/StKooofw/RM-EC/tree/main/bsp) | Board adaptation for Board C and DM-MC02 |
| [`platform/`](https://github.com/StKooofw/RM-EC/tree/main/platform) | MCU startup, clocks, HAL and memory layout |
| [`tests/`](https://github.com/StKooofw/RM-EC/tree/main/tests) | Host unit tests and hardware acceptance tests |
| [`tools/`](https://github.com/StKooofw/RM-EC/tree/main/tools) | Dependency setup, debug scripts, Python team tools |

## Good to know

- Check the capability matrix before relying on a module. The README confirms static FreeRTOS and BMI088 on both boards, and earlier tests of IST8310 on Board C and an external VL53L0X on DM-MC02. DM-MC02 I2C1 is untested on hardware.
- STM32G431 is only a placeholder until a board and its support code are chosen.
- The CAN bench presets (`f407-can-bench-debug`, `dmmc02-can-bench-debug`) listen silently by default, and the two robot presets also start with CAN silent. The README does not say how to enable transmission.
- The README does not list supported motors, control loops, or gimbal, shooter or referee system features, and shows no result from a complete robot.
- BMI088 output is in m/s² and rad/s along the chip axes. Your application must rotate it to the mounting orientation.
- RTOS builds sample CPU use per task about once per second for up to 16 tasks. `tools/debug/robot-diagnostics.gdb` exports task use, stack margin and the last 16 diagnostic messages over SWD.
- The documented setup is for Windows only. GitHub Actions runs the host tests and both board debug builds with the same presets.
- GitHub does not recognize a standard license (NOASSERTION). Read `LICENSE` before reusing code.
- The repository is new: created 2026-11-22, last changed 2026-12-24, 0 stars. Most linked documents are probably in Chinese, like most of the README.

## Known problems and fixes

- **Which parts of the firmware have been proven on real boards?** As of 2026-12-02 UART, CAN and RS485 were checked only by host tests, ARM builds and offline checks. Real links on Board C and DM-MC02 were marked NOT TESTED, including DBUS and referee input, CAN Bus-Off recovery and RS485 direction timing. ([issue 13](https://github.com/StKooofw/RM-EC/issues/13))
- **Which probe should flash the DM-MC02, and is a separate wired probe required?** Horco is the main flash and debug tool for Board C and DM-MC02, with ST-LINK as backup. An extra wired probe is no longer required. Per write: check target identity, power, protection state and address range, then verify and check it runs. On any mismatch, stop that operation. ([issue 18](https://github.com/StKooofw/RM-EC/issues/18))
- **What safeguards does the project use before writing DM-MC02 flash?** Read every affected sector twice in separate processes and compare bytes, keep a recovery image ready, never mass erase or change option bytes, and read the sectors back after writing. Their readings used 250 kHz SWD; S0 is at 0x08000000 and S1 at 0x08020000. ([issue 18](https://github.com/StKooofw/RM-EC/issues/18))
- **Clean build on Windows fails while fetching the pinned FreeRTOS source** Git hit the Windows long path limit. The build passed after setting core.longpaths=true for that process and using a separate temporary directory. An earlier try had failed because ARM GCC could not create a temporary assembly file. ([issue 13](https://github.com/StKooofw/RM-EC/issues/13))
- **ADC observation on the DM-MC02 (STM32H723) can return TIMEOUT at startup** PR #67 makes the ADC observation entry retry once after a startup TIMEOUT, when the backend has released ADC12. The STM32F407 board still makes a single attempt. Covered by host tests. ([issue 13](https://github.com/StKooofw/RM-EC/issues/13))
- **Old DJI C API is no longer part of the generic rmec_middleware library** PR #64 (merged 2026-12-02) removed the DJI link from rmec_middleware. The old DJI C API is kept in rmec_middleware_dji, so look there if older code still uses it. ([issue 13](https://github.com/StKooofw/RM-EC/issues/13))
- **Do robot outputs come back by themselves after a fault is recovered?** No. In the application framework, recovery only returns to READY, and the application must start again explicitly before outputs are allowed. Merged in PR #136 with host tests and builds for both boards passing; hardware behavior is NOT TESTED. ([issue 135](https://github.com/StKooofw/RM-EC/issues/135))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
