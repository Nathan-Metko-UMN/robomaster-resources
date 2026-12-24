# mas_embedded_threadx: ThreadX firmware framework for multiple robot types, HEBUT MAS

<!-- source: https://github.com/HebutMas/mas_embedded_threadx -->
<!-- section: embedded/frameworks -->
<!-- about: C firmware framework on ThreadX for RoboMaster robots, supporting the DJI C board and Damiao H7 board in single, gimbal and chassis board roles. -->

Embedded control framework in C on the ThreadX RTOS from team Mas robot (Hebei University of Technology), built for several RoboMaster robot types and two main controllers. The README documents the structure, build, flashing and contribution rules, but does not say how complete each robot's code is.

[Repository](https://github.com/HebutMas/mas_embedded_threadx) · C · Mas robot (Hebei University of Technology) · license: not stated · last change 2026-11-13

## What you need

- Main controller: DJI C board (Cortex-M4) or Damiao H7 board (Cortex-M7)
- Debug probe: ST-Link, DAP-Link or J-Link
- CMake and Ninja
- VS Code or Zed for the one-click build and flash tasks
- Cortex-Debug with OpenOCD for ST-Link/DAP-Link, or Ozone for J-Link
- Optional: ccache, Cppcheck, clang-format, clangd
- Bundled in the repository: ThreadX, trimmed CMSIS-DSP, trimmed CherryUSB

## Build and run

1. Clone it: `git clone https://github.com/HebutMas/mas_embedded_threadx.git`. Set up the toolchain with the environment guide in `docs/` (linked from the README).
2. In `apps/config.cmake`, set `ROBOT` (hero, engineer, infantry3, infantry4, infantry5, drone, sentry, darts or customcontrol) and `BOARD` (single, gimbal or chassis).
3. Configure for the DJI C board: `cmake -S board/dji_c -B build/dji_c/Debug --preset Debug -G Ninja`. For the H7 board, replace `dji_c` with `damiao_h7`.
4. Build: `cmake --build build/dji_c/Debug --config Debug -j $(nproc)`. The output is `build/dji_c/Debug/base.elf`.
5. Or use the IDE build task, which also copies the firmware to `build/<board>.elf` and `compile_commands.json` to `build/` for the debugger and clangd.
6. Flash with the `Flash board` task in VS Code or Zed, or run `.vscode/flash_interactive.sh <board> <probe>` with probe `stlink`, `daplink` or `jlink`.
7. Debug with Cortex-Debug using `.vscode/launch.json` (ST-Link/DAP-Link), or start Ozone separately for J-Link.
8. Optional static check after a build: `cmake --build build/dji_c/Debug --target cppcheck-log`, then read `build/dji_c/Debug/cppcheck/cppcheck.log`. An empty log means a pass.

## Where things are

| Path | What is there |
|---|---|
| `apps/config.cmake` | Selects the robot and board role to build |
| `apps/templates/` | Starting code for single, gimbal and chassis boards, plus a reference `robot.cmake` |
| [`apps/`](https://github.com/HebutMas/mas_embedded_threadx/tree/main/apps) | Application code, one folder per robot |
| `modules/MODULES.MD` | Full guide to the module system and adding modules |
| `modules/module_config.cmake` | Default module parameters and module list |
| `modules/MOTOR/` | Motor control |
| `modules/INS/` | Inertial navigation; the BMI088 IMU driver is in `modules/BMI088/` |
| `modules/VISION/` | Auto-aim link to the onboard computer; the navigation link is in `modules/NAV/` |
| `modules/REFEREE/` | Referee system communication |
| `board/bsp/` | Shared drivers over HAL: CAN, UART, SPI, I2C, PWM, GPIO, flash, USB and others |
| `board/dji_c/` | DJI C board project; the H7 equivalent is `board/damiao_h7/` |
| [`utils/`](https://github.com/HebutMas/mas_embedded_threadx/tree/main/utils) | Logging over SEGGER RTT, ring buffer and lock-free queue |

## Good to know

- No license is stated, so reuse terms are unclear. Ask the team before building on the code.
- Modules are compiled conditionally: each robot's `robot.cmake` enables modules and overrides default parameters.
- For a new robot, create `apps/<robot_name>/`, copy and edit `apps/templates/robot.cmake`, then add a `single_board/`, `gimbal_board/` or `chassis_board/` code folder.
- With `MODULE_MOTOR` enabled, the control thread must call `Motor_ControlAll()`, `PowerControl_Update()` and `Motor_ApplyAll()` in that order. Without them the motors get no output.
- Threads have no time slicing, so equal priorities do not preempt each other. The README says to give each new thread an unused priority; lower numbers run first.
- Listed thread rates: CAN receive 1 kHz (priority 3), CAN transmit 500 Hz (4), INS 1 kHz (7), robot control 500 Hz (8), vision 200 to 500 Hz (11), navigation below 100 Hz (13).
- The README does not list supported motor models, wiring, tuning values or test results. Its setup guide and module guide are separate files that were not read for this note.
- `main` is meant for tested merges and `dev` for daily work. CI runs Cppcheck on `board/bsp/`, `modules/`, `apps/` and `utils/`.
- The repository was created 2026-04-16 and last changed 2026-11-13. No competition season is stated.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
