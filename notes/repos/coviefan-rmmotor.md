# RmMotor: M2006 and C610 feeder wheel test with jam recovery on DJI Board A

<!-- source: https://github.com/CovieFan/RmMotor -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: Bare-metal test firmware for one M2006 feeder wheel motor with C610 ESC on DJI Board A, with speed PI, stall detection and automatic jam back-off. -->

Bare-metal STM32F427 test project that spins one M2006 feeder wheel motor through a C610 ESC on CAN1, with speed PI, current limiting and automatic back-off when the feeder jams. It is a single-motor bench test by GitHub user CovieFan, not full robot firmware. Team and season are not stated.

[Repository](https://github.com/CovieFan/RmMotor) · C · license: not stated · last change 2026-11-12

## What you need

- DJI RoboMaster Board A (STM32F427)
- One DJI M2006 motor with 36:1 internal gearbox
- One C610 ESC set to ID 1, wired to CAN1
- 9-slot feeder wheel with 5:2 external reduction (default configuration)
- CMake or Keil MDK-ARM to build
- STM32CubeMX to edit pin, CAN timing or LED setup in `RmMotor.ioc`
- Debugger that can load the ELF symbols, for watching `dial_status`

## Build and run

1. Set the C610 to ID 1 and connect it to CAN1 on Board A.
2. Edit `const dial_config_t dial_config` at the top of `USER/dial/dial.c` to match your speed, gearing and current limit. Changes need a rebuild and reflash.
3. Build with `cmake --build build`, which produces `build/RmMotor.elf`, `.hex` and `.bin`, or build the Keil project in `MDK-ARM/`.
4. Flash the board. The motor stays stopped at power-up.
5. Short press the PB2 button to start at 12000 rpm rotor speed. Green LED PF14 stays on. A stall in this mode stops the motor and latches a fault.
6. While running, hold PB2 for 0.5 s to enable jam recovery. The green LED blinks at 2 Hz and the speed does not change.
7. Short press PB2 again to stop. This also turns jam recovery off, so the next start is in normal mode.
8. After a fault (red LED PE11 on), short press once to clear it and once more to start. A long press does not clear a fault.

## Where things are

| Path | What is there |
|---|---|
| `USER/dial/dial.c` | Default configuration, button handling, speed PI, soft start, protection, jam back-off, CAN send and receive |
| `USER/dial/dial.h` | Configuration and status types, field units, public functions |
| `Core/Src/main.c` | HAL and peripheral setup, call to `Dial_Init()`, main loop calling `Dial_Task()` |
| [`RmMotor.ioc`](https://github.com/CovieFan/RmMotor/blob/main/RmMotor.ioc) | STM32CubeMX project file |
| [`CMakeLists.txt`](https://github.com/CovieFan/RmMotor/blob/main/CMakeLists.txt) | CMake build entry point |
| [`cmake/`](https://github.com/CovieFan/RmMotor/tree/main/cmake) | CMake support files |
| [`MDK-ARM/`](https://github.com/CovieFan/RmMotor/tree/main/MDK-ARM) | Keil project |
| [`README.md`](https://github.com/CovieFan/RmMotor/blob/main/README.md) | Chinese README with parameter, LED and status tables |

## Good to know

- 20 Hz is a theoretical feed rate: 12000 rpm rotor speed through 36:1 and 5:2 reductions with 9 slots per turn. The README gives no measured feed rate or jam test results.
- Jam recovery reverses the feeder wheel 45 degrees (92160 encoder counts), then resumes forward. After 3 consecutive retries, another stall stops the motor and latches a fault.
- Default control values: Kp 3, integral divisor 100, output limit 2000 in raw C610 current units, current change limited to 100 per cycle.
- Output goes to 0 if motor feedback is lost for 100 ms. Overcurrent and current limits stay active in both modes.
- The loop is paced by a 2 ms `HAL_Delay`, with no RTOS. If you change the period, recheck the PI integral and the current ramp.
- `dial.c` defines `HAL_CAN_RxFifo0MsgPendingCallback`. To add other CAN devices, dispatch their messages from that one callback so it is not defined twice.
- Angle tracking needs the rotor to turn less than half a revolution between feedback frames. The author says the high-speed limit still needs checking on real hardware.
- For another feeder, change `normal_rpm`, `load_gear_ratio` and `retreat_output_deg`. Keep the target speed positive. Button, CAN and LED bindings are `DIAL_*` macros below the configuration table.
- No license is stated. The README title mentions the DT7/DR16 remote, but its text only describes control by the PB2 button. No CMake configure command, compiler version or flashing method is given.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
