# ARBATOS: shared STM32 robot firmware on Zephyr 4.4 with desktop config client

<!-- source: https://github.com/Changxichengxian/ARBATOS -->
<!-- section: embedded/frameworks -->
<!-- about: Zephyr 4.4 firmware for STM32 robots with shared control code, per-robot configuration, a desktop client and wheel-legged simulation; the hero is running on hardware. -->

STM32 firmware by Chen Xuan that shares chassis, gimbal, shooter, wheel-legged, arm and communication code across robots, plus a desktop client and simulators. The hero drives on real hardware; the wheel-legged robot has only balanced in place. Team not stated.

[Repository](https://github.com/Changxichengxian/ARBATOS) · C · license: Apache-2.0 · last change 2026-12-06

## What you need

- M board: DM MC02 (STM32H7) for HERO-M, SENTINEL-M, MINIWHEELEG-M
- A board: DJI board with STM32F427 for INFANTRY-TIAN-A
- C board: DJI board with STM32F407 for the BASE-C template
- HERO-M wiring: M board plus a V2 sub-board
- Zephyr 4.4 and Zephyr SDK
- CLion, CMake, Ninja, OpenOCD, ARM GDB (no Keil or CubeCLT)
- PowerShell (`pwsh`) for the build script; launchers are Windows `.cmd` files
- Python and npm for the desktop client

## Build and run

1. Install the toolchain. The README leaves environment setup, flashing and debugging to the CLion guide in `manual/` (in Chinese).
2. Check the project files without hardware: `pwsh -NoProfile -File .\tools\build.ps1 -Action check -Project all`
3. Build the hero from the repository root: `pwsh -NoProfile -File .\tools\build.ps1 -Project HERO-M`. Output goes to `local/build/hero-m/zephyr/`.
4. Or open `projects` in CLion, keep the default `hero-m-local` configuration and build target `zephyr_final`. A root `.cmd` launcher opens it for you.
5. Select chassis, gimbal and services in `Robotconfig/<robot>/RobotConfig.toml`; set motor models, IDs and buses in `ConfigHardware.inc`.
6. Set PID gains and limits in `ConfigTuning.inc`, remote input in `ConfigInput.inc` and run modes in `ConfigOperation.inc`.
7. Build before you flash, because flashing does not trigger a build. Before connecting a real robot, follow the on-robot checks in the debugging and logging manual; breakpoints pause the control tasks.
8. For the desktop client, double-click its `.cmd` launcher in the root. It checks first-run Python and npm dependencies, then starts a local service and window.

## Where things are

| Path | What is there |
|---|---|
| [`Robotconfig/`](https://github.com/Changxichengxian/ARBATOS/tree/main/Robotconfig) | One folder per robot: motors, tuning, input, run modes, IMU mounting and an installation note |
| [`Robotconfig/BASE-C/`](https://github.com/Changxichengxian/ARBATOS/tree/main/Robotconfig/BASE-C) | Template for a new robot on the C board |
| [`projects/`](https://github.com/Changxichengxian/ARBATOS/tree/main/projects) | Shared Zephyr project: CMake presets, Kconfig, `west.yml`; startup is in `projects/src/main.c` |
| [`boards/`](https://github.com/Changxichengxian/ARBATOS/tree/main/boards) | Device trees, pin definitions and OpenOCD files for the A, C and M boards |
| [`shared/application/`](https://github.com/Changxichengxian/ARBATOS/tree/main/shared/application) | Shared robot tasks, including arm, chassis and CAN communication |
| [`shared/controllers/`](https://github.com/Changxichengxian/ARBATOS/tree/main/shared/controllers) | Reusable chassis and gimbal algorithms; add new ones here |
| [`shared/zephyr/`](https://github.com/Changxichengxian/ARBATOS/tree/main/shared/zephyr) | Zephyr system adaptation; `shared/hal/` keeps the older interfaces |
| [`client/`](https://github.com/Changxichengxian/ARBATOS/tree/main/client) | Desktop app: robot configuration, serial plots, build and flash; Vue front end, Python backend |
| [`tools/`](https://github.com/Changxichengxian/ARBATOS/tree/main/tools) | Build script, log tools, audio conversion, auto-tuning and simulation |
| [`tools/WheelLegLqr/`](https://github.com/Changxichengxian/ARBATOS/tree/main/tools/WheelLegLqr) | Wheel-legged parameter calculation and its report |
| [`manual/`](https://github.com/Changxichengxian/ARBATOS/tree/main/manual) | Four guides: CLion, code structure and style, onboard computer protocol and coordinates, debugging and logs |
| [`tests/`](https://github.com/Changxichengxian/ARBATOS/tree/main/tests) | Standalone tests, including A and C board, SD card and music tests |

## Good to know

- HERO-M is reported to move normally as a complete robot, including chassis and gimbal pitch. Older HERO-C wiring and test results do not apply to it.
- MINIWHEELEG-M balanced on 2026-10-27 only as a fixed 90 mm short-leg stand, using `bench.conf` and `WheelLegBench.c`. Variable height, driving, turning, push resistance and long runs are unverified.
- BASE-C can combine a classic chassis, standard gimbal, RM shooter and DBUS or ELRS input. Its motors are disabled by default; parameters and mounting must be confirmed on the real robot.
- The generic `ControlAlgorithm` and `ControlRuntime` path has not replaced the dedicated control tasks on current robots. Its differential chassis and two-axis gimbal examples have not been tuned on hardware.
- For a new robot, normally edit only `Robotconfig/`. Moving an existing mechanism to the generic path means keeping its power limit, calibration, dual-axis coordination, fault recovery and logging.
- ExpressLRS 4.1.0 source is included for an SX1281 sub-board over SPI on the MC02, but it is not compiled into the firmware yet.
- On the H723, fatal faults stop the robot, save a restart record in backup SRAM and lock outputs. The power meter receive code was removed after testing; the original power-limiting model remains.
- Use the `main` branch; `zephyr` only holds finished migration history. Old Keil/CubeMX projects and removed robots are at commit `951857f` or `6bdf19e`.
- The project's own code and documents are Apache-2.0; third-party parts keep their own licenses. A separate root document covers commercial use and contributions. The linked manuals were not read for this note.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
