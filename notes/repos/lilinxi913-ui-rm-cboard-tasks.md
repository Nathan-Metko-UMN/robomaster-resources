# C Board Basic: FreeRTOS starter tasks for the RoboMaster C Board with dual GM6020 control

<!-- source: https://github.com/lilinxi913-ui/RM-CBoard-Tasks -->
<!-- section: embedded/tutorials -->
<!-- about: FreeRTOS starter project for the RoboMaster C Board covering buzzer, LED, DBUS remote, BMI088 attitude and two linked GM6020 motors, with CMake and OpenOCD setup. -->

FreeRTOS practice project for the RoboMaster C Board (STM32F407IGH6). It runs the buzzer, LED, DBUS remote and BMI088 IMU, and links two GM6020 motors to board yaw under cascaded PID. It is a bench exercise, not robot firmware. Team not stated.

[Repository](https://github.com/lilinxi913-ui/RM-CBoard-Tasks) · C · license: not stated · last change 2026-10-09

## What you need

- RoboMaster Development Board Type C (STM32F407IGH6)
- 2x GM6020 motors on CAN1, IDs 1 and 2, set to current control mode
- DBUS receiver and remote with two 3-position switches
- CMSIS-DAP or ST-Link debug probe (SWD)
- CMake 3.22 or newer, Ninja, Arm GNU Toolchain on PATH
- OpenOCD; optional VS Code with CMake Tools and Cortex-Debug
- STM32CubeMX to edit `cboard.ioc`
- `sp_middleware` Git submodule at commit `0d56d84`
- Optional: 3.3 V USB-to-serial adapter for waveform output

## Build and run

1. Clone with the submodule: `git clone --recurse-submodules https://github.com/lilinxi913-ui/RM-CBoard-Tasks.git`. If `sp_middleware` is empty, run `git submodule update --init --recursive`.
2. In the project root, run `cmake --preset Debug`, then `cmake --build --preset Debug`. Output is `build/Debug/C_Board_Basic.elf`. A `Release` preset also exists.
3. `openocd.cfg` defaults to CMSIS-DAP. For ST-Link, switch to the `interface/stlink.cfg` line already in the file and keep only one interface active.
4. Flash with `openocd -f openocd.cfg -c "program build/Debug/C_Board_Basic.elf verify reset exit"`, or press F5 in VS Code with `OpenOCD: Debug`.
5. Clamp both motor bases, set the right switch down and power on. Keep the board still for about 16 s until `dbg_imu_stage=2` and `linkage_imu_ready=1`.
6. Check that `dbg_a_alive`, `dbg_b_alive` and `dbg_remote_alive` are 1. Turn both motors' R logos to match the board's R logo.
7. Calibrate with the right switch still down: release KEY, then hold it for at least 2 s. `dbg_calibrated=1` confirms it.
8. Right switch: down disables, middle links the motors to board yaw, up realigns the R logos. Left switch sets the B/A ratio: down 0.5, middle -1, up 3.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/lilinxi913-ui/RM-CBoard-Tasks/blob/main/README.md) | Chinese guide: wiring, build, operation, debug variables |
| [`applications/`](https://github.com/lilinxi913-ui/RM-CBoard-Tasks/tree/main/applications) | Application tasks and control logic, including `can_task.cpp` with PID values and motor signs |
| `Src/freertos.c` | Creates all application tasks |
| [`Src/`](https://github.com/lilinxi913-ui/RM-CBoard-Tasks/tree/main/Src) | Peripheral initialization, HAL callbacks and task creation |
| [`Inc/`](https://github.com/lilinxi913-ui/RM-CBoard-Tasks/tree/main/Inc) | Headers for the initialization code |
| [`sp_middleware`](https://github.com/lilinxi913-ui/RM-CBoard-Tasks/blob/main/sp_middleware) | Submodule with peripheral, motor and algorithm code |
| [`cboard.ioc`](https://github.com/lilinxi913-ui/RM-CBoard-Tasks/blob/main/cboard.ioc) | STM32CubeMX configuration: 168 MHz system clock, 12 MHz crystal |
| [`CMakePresets.json`](https://github.com/lilinxi913-ui/RM-CBoard-Tasks/blob/main/CMakePresets.json) | Debug and Release build presets |
| [`openocd.cfg`](https://github.com/lilinxi913-ui/RM-CBoard-Tasks/blob/main/openocd.cfg) | Debug probe and STM32F4 target settings |
| [`.vscode/`](https://github.com/lilinxi913-ui/RM-CBoard-Tasks/tree/main/.vscode) | VS Code debug configuration in `launch.json` |

## Good to know

- GM6020 motors use current/torque control: command frame `0x1FE`, feedback `0x205` and `0x206`. The README warns against setting them up for the voltage control frame (`GM6020_V`).
- CAN and IMU tasks target a 1 ms period. CAN1 runs at 1 Mbit/s. Default limits are 15 rad/s target speed and 0.3 N·m commanded torque; change PID, `A_SIGN` and `B_SIGN` in `can_task.cpp`.
- Pins: DBUS on USART3 (PC11 RX, PC10 TX), CAN1 on PD0 RX and PD1 TX, BMI088 on SPI1 with chip selects PA4 and PB0, KEY on PA0 (active low).
- USART1 (PA9 TX) sends 27-byte binary frames at 921600 baud, about 100 Hz: `AA BB`, length `0x18`, six little-endian float32. Order: A target, A actual, B target, B actual, total yaw (rad), yaw rate (rad/s). Not readable as text.
- In linked mode, turning one motor by hand makes the other follow. Detection uses empirical thresholds held for 80 ms, not a force sensor, so recheck them after any load or mounting change.
- Motors are disabled if motor or DBUS data is older than 100 ms or IMU data older than 20 ms. Return the right switch to down to re-enable. This zero-torque command needs working CAN and does not replace a power cutoff.
- Calibration is held in RAM and is lost on reset or power-off. Yaw is relative and can drift, so it is not an absolute heading. Realignment assumes fixed motor bases.
- Referee system and other motor modules exist in the middleware, but the README says their presence does not mean this application uses them. Keep the pinned submodule version; the README warns against updating to the latest.
- No license is stated. The repository was extracted from a larger development repository and keeps 8 development commits. The README gives no measured control performance.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
