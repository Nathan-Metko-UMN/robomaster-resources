# WHURM2027_sentry_mc02: Wuhan University 2027 sentry firmware for two DM-MC02 boards

<!-- source: https://github.com/Bayekq/WHURM2027_sentry_mc02 -->
<!-- section: embedded/robot-code -->
<!-- about: Wuhan University 2027 sentry firmware for two DM-MC02 (STM32H723VG) boards, with EKF attitude, a chassis safety state machine, jerk-limited speed planning and host tests. -->

Embedded firmware for the Wuhan University RoboMaster sentry, season 2027. One shared source tree is compiled separately for a chassis board and a gimbal board. It covers attitude, chassis safety, speed planning and board-to-board communication. The README does not say how complete it is or whether it has run in matches.

[Repository](https://github.com/Bayekq/WHURM2027_sentry_mc02) · C · Luojia Fox (Wuhan University) · 2027 · license: not stated · last change 2026-12-21 · **[Code tour](../code-tours/bayekq-whurm2027-sentry-mc02.md)**

## What you need

- 2 x DM-MC02 main controller (STM32H723VG), one for chassis, one for gimbal
- BMI088 IMU
- Remote control receiver wired to the chassis board
- GNU Arm Embedded toolchain (arm-none-eabi-gcc and g++), version not stated
- GNU Make and a POSIX shell; MSYS2 works on Windows
- STM32 HAL and FreeRTOS, GNU C11 and GNU C++14
- Python 3.10 or later for the capture and plotting tool tests; matplotlib for the plotting tests
- Optional: Codex, to use the bundled debugging skill

## Build and run

1. Install the Arm toolchain, Make and a POSIX shell, and check that `make`, `sh`, `arm-none-eabi-gcc` and `arm-none-eabi-g++` are found in the terminal.
2. From the repository root, build the chassis firmware: `make -C RM2027-LFTemplate board-chassis -j4`
3. Build the gimbal firmware in a separate call: `make -C RM2027-LFTemplate board-gimbal -j4`. Both targets cannot be given in one call.
4. Take the `.elf`, `.hex` or `.bin` from `build/board_chassis/` or `build/board_gimbal/` inside `RM2027-LFTemplate`.
5. Before flashing, check the board role, image, debug probe serial number and motor power state. Read `skills/LuojiaFox/references/dm-mc02-wiring.md` before wiring.
6. After changing shared code or the board link protocol, rebuild both roles. For a change to one board's application, rebuild only that role.
7. Optional check of the PC-side tools: `python -B -m unittest discover -s skills/LuojiaFox/tests -v`. It needs no hardware.
8. Optional: link `skills/LuojiaFox` to `~/.agents/skills/luojiafox` (README has the commands), then call `$luojiafox` in Codex. It answers in Chinese by default.

## Where things are

| Path | What is there |
|---|---|
| [`AGENTS.md`](https://github.com/Bayekq/WHURM2027_sentry_mc02/blob/main/AGENTS.md) | Change scope, verification steps, commit rules and limits on hardware operations |
| `RM2027-LFTemplate/Makefile` | Build entry; requires a board role |
| `RM2027-LFTemplate/LuojiaFox_H7_Template.ioc` | CubeMX configuration: pins, clocks, DMA, peripherals |
| `RM2027-LFTemplate/Core/Src/freertos.c` | Task entry points and priorities; `main.c` beside it shows the peripheral init order |
| `RM2027-LFTemplate/RM2027-LFCore/1_Middleware` | Drivers, algorithms (matrix, Kalman, EKF) and DWT cycle timing |
| `RM2027-LFTemplate/RM2027-LFCore/2_Device` | BMI088, remote control, motors, referee system and protocols |
| `RM2027-LFTemplate/RM2027-LFCore/3_LuojiaFox/Board_cfg` | Role configuration headers for the chassis and gimbal boards |
| `RM2027-LFTemplate/RM2027-LFCore/3_LuojiaFox/Safety/README.md` | Chassis safety state machine: states, recovery policy, debugging |
| `RM2027-LFTemplate/RM2027-LFCore/4_Application` | Attitude, chassis, gimbal, board link, supercapacitor and USB tasks |
| `RM2027-LFTemplate/RM2027-LFCore/4_Application/Chassis/velocity_planning.md` | Speed planner parameters, integration and on-robot calibration |
| `RM2027-LFTemplate/tests` | Host tests for the safety state machine and speed planner |
| `skills/LuojiaFox` | Codex skill with wiring and firmware references, plus capture and plotting scripts |

## Good to know

- The boards exchange state over USART10 at 115200 8N1, sending every 10 ms and polling every 2 ms, with a 200 ms timeout. A readable old snapshot does not mean the other board is online; check `isPeerOnline(now_ms)`.
- The chassis board (role 1, ID 9) reads the receiver directly. The gimbal board (role 2, ID 10) gets remote control data forwarded over the board link.
- Both roles produce files with the same name, and `build/LuojiaFox_H7_Template.elf` holds only the last successful build. Pick the ELF from the role folder when debugging.
- The safety state machine combines device detection, wheel motor faults, temperature, CAN bus-off, referee system, supercapacitor and board link status into one chassis output permission and a derating ratio.
- The speed planner limits chassis linear speed, angular speed, acceleration and jerk before the PID. It also outputs planned acceleration for debugging and later feedforward use.
- Attitude uses a quaternion EKF by default (`INS_USE_MAHONY` is 0); setting it to 1 selects the Mahony filter. The force allocator is not active until the application calls it in the control loop.
- The README warns that for some serial ports the pin table in the board manual disagrees with the schematic. The firmware is not yet confirmed to support the AresPlot capture protocol. Board and STM32H723 PDFs are in the repository root.
- The README names no flashing command, motor models, wheel type or auto-aim interface, and gives no measured results. For another robot, start with the role configuration headers and the CubeMX file.
- No license is stated for the repository. The matrix module is adapted from the SJTU Jiaolong team's library and keeps its MIT license. Last change listed: 2026-12-21.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
