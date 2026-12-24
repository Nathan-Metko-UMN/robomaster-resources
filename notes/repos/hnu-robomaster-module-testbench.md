# Module_Testbench: bare-metal motor test bench for the Damiao MC02 board (HNU-RoboMaster)

<!-- source: https://github.com/HNU-RoboMaster/Module_Testbench -->
<!-- section: embedded/tools -->
<!-- about: Bare-metal STM32H723 test bench for the Damiao MC02 board, running 500 Hz dual-loop PID on DJI M2006, M3508 and GM6020 motors; no mechanism tested yet. -->

STM32H723 firmware from the HNU-RoboMaster GitHub organization for testing robot mechanisms one at a time before full-robot integration. It runs dual-loop PID on DJI M2006, M3508 and GM6020 motors over one CAN bus. Early stage: the README says no mechanism has been tested yet.

[Repository](https://github.com/HNU-RoboMaster/Module_Testbench) · C · license: not stated · last change 2026-12-11

## What you need

- Damiao DM-MC-Board02 (MC02) board with STM32H723VGT6 (Cortex-M7)
- DJI M2006, M3508 or GM6020 motors
- Classic CAN bus at 1 Mbps on FDCAN1 (PD0 = RX, PD1 = TX)
- SWD debug probe (PA13 = SWDIO, PA14 = SWCLK)
- STM32CubeMX to open `magazine_test.ioc`

## Build and run

1. Connect the motors to the FDCAN1 bus and a debug probe to the SWD pins.
2. In `Usr/rm_config.h`, set the motor count, and for each motor the CAN handle, type, transmit and receive IDs, and control callback.
3. In the same file, set the dual-loop PID gains, target speeds, reduction ratio and task period (`MOTOR_TASK_PERIOD_MS`, 2 ms by default).
4. To add a motor, add its `MOTORn_*` macros, change `MOTOR_NUM`, then fill in the matching index of `motor_config_table` in `motor_task.c`.
5. Build and flash with your own toolchain setup; the README gives no commands. The repository has `CMakeLists.txt` and Eclipse-style project files (`.project`, `.cproject`).
6. After power-on, wait 5 seconds. `HAL_Delay(5000)` runs before motor registration, so the board is not frozen. The main loop then calls `motor_task()`.

## Where things are

| Path | What is there |
|---|---|
| `Usr/rm_config.h` | Central settings: PID gains, target speeds, reduction ratio, task period, motor count and per-motor CAN settings |
| `Core/Src/main.c` | Entry point: peripheral setup, module registration, main loop |
| `Usr/tasks/motor_task/` | Dual-loop PID calculation and periodic scheduling |
| `Usr/modules/DJI_MOTOR/` | DJI motor driver: registration, CAN send and receive, feedback parsing, control frame packing |
| `Usr/modules/PID/` | General positional PID controller |
| `Usr/modules/Time_Base/` | 1 ms global time base on TIM4 |
| [`magazine_test.ioc`](https://github.com/HNU-RoboMaster/Module_Testbench/blob/main/magazine_test.ioc) | STM32CubeMX project file |
| [`CMakeLists.txt`](https://github.com/HNU-RoboMaster/Module_Testbench/blob/main/CMakeLists.txt) | CMake build file |
| [`docs/`](https://github.com/HNU-RoboMaster/Module_Testbench/tree/main/docs) | Documentation folder; contents not described in the README |

## Good to know

- No test results are given. The README lists the current branch's mechanism under test as none.
- There is no RTOS. The main loop polls, and each task checks `time_base_tick` to decide when to run. The motor task runs at 500 Hz (2 ms).
- Clocks: 24 MHz external crystal, 480 MHz system clock, 240 MHz HCLK and 120 MHz APB buses. Another board needs new clock and pin settings.
- The motor driver holds up to 14 statically allocated instances and groups commands by motor ID into CAN frames 0x1FF, 0x200 and 0x2FF.
- Motor feedback covers encoder, speed, current and temperature, with a first-order low-pass filter.
- The PID module has integral limiting, trapezoidal integration, derivative on measurement, derivative and output filtering, variable-rate integration and stall detection.
- Tasks depend on modules but modules never depend on tasks, so the motor, PID and time base code is meant to be reusable.
- The README does not state build or flash commands, toolchain versions, wiring, or any safety procedure for spinning motors.
- No license is stated. The repository was created 2026-12-01 and last changed 2026-12-11.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
