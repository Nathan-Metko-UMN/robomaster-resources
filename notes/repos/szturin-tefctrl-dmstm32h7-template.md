# TEFCtrl: STM32H723 firmware template for the Damiao DM-MC-Board02 (team not stated)

<!-- source: https://github.com/Szturin/TEFCtrl_DMstm32h7_template -->
<!-- section: embedded/frameworks -->
<!-- about: Bare-metal C and C++ template for the Damiao STM32H723 board, with Damiao and DJI motor drivers, PID, IMU filters, and Keil and CMake builds. -->

A general embedded control template for RoboMaster robots using the Damiao STM32H723 board. It supplies drivers, motor modules, PID, IMU filters and a small bare-metal scheduler. It is a starting point with example tasks; the README describes no finished chassis, gimbal or shooter code.

[Repository](https://github.com/Szturin/TEFCtrl_DMstm32h7_template) · C · 2026 · license: not stated · last change 2026-03-12

## What you need

- Damiao DM-MC-Board02 board (STM32H723VGTx, 480 MHz, 1 MB flash, 320 KB RAM listed)
- Onboard BMI088 IMU over SPI
- Damiao joint motors, or DJI M2006, M3508, GM6020, or Snail with C615 ESC (PWM)
- Keil MDK 5.x with the AC6 compiler, or the CMake toolchain below
- arm-none-eabi-gcc 10.3+, CMake 3.22+ and Ninja
- STM32CubeMX 6.x for peripheral changes
- Python 3.8+ for `sync_keil.py`
- VOFA+ on a PC for serial PID tuning (optional)

## Build and run

1. Keil: open `MDK-ARM/TEFCtrl_DMstm32H7_template.uvprojx` and click Rebuild.
2. CMake: run `mkdir cmake-build-debug && cd cmake-build-debug`, then `cmake .. -G "Ninja" -DCMAKE_BUILD_TYPE=Debug`, then `ninja`.
3. Put your own code under `application/`. Set up objects, drivers and scheduler tasks in `application/app_main.cpp`.
4. After adding source files, run `python sync_keil.py` to update the Keil project. CMake finds new files by itself.
5. After regenerating from CubeMX, check that `Core/Src/main.c` still includes `app_main.h` and calls `app_main_init` and `app_main_run`.
6. Also after regenerating, run `python sync_keil.py` to restore the DSP sources, and confirm Keil still treats `main.c` as a C file (FileType 1).

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Szturin/TEFCtrl_DMstm32h7_template/blob/main/README.md) | Architecture, build steps and troubleshooting table, in Chinese |
| `application/app_main.cpp` | C++ entry point: initialization, task registration, scheduler start |
| `application/task/` | Example motor task, UART and remote control task, IMU temperature control, and the simple_os scheduler |
| `application/bsp/` | Board drivers: FDCAN, UART with DMA, DWT delay, BMI088 |
| `application/modules/motor/` | Damiao motor driver (MIT, position, speed modes) and DJI motor driver |
| `application/modules/algorithm/` | PID with VOFA+ tuning, EKF and Kalman code, Mahony filter, math tools |
| `application/modules/referee/` | Referee system communication |
| `application/modules/remote/` | Remote control receiver code for W-BUS and S-BUS |
| `application/modules/daemon/` | Software watchdog that detects devices going offline |
| [`TEFCtrl_DMstm32H7_template.ioc`](https://github.com/Szturin/TEFCtrl_DMstm32h7_template/blob/main/TEFCtrl_DMstm32H7_template.ioc) | CubeMX pin and peripheral configuration |
| [`sync_keil.py`](https://github.com/Szturin/TEFCtrl_DMstm32h7_template/blob/main/sync_keil.py) | Adds new source files to the Keil project and repairs its DSP group |
| [`MDK-ARM/`](https://github.com/Szturin/TEFCtrl_DMstm32h7_template/tree/main/MDK-ARM) | Keil project files |

## Good to know

- The simple_os scheduler is polled and non-preemptive with 1 ms resolution. Priority only sets the order within one tick, so a blocking call such as `HAL_Delay` stalls every task.
- The README advises keeping the summed run time of all tasks below the shortest task period, or low-priority tasks will drift.
- RT-Thread is included but off by default. Switching means replacing the scheduler start and task creation calls, and calling `rt_tick_increase()` from `SysTick_Handler`.
- PID has positional and incremental forms with derivative on measurement (positional form), derivative low-pass, integral separation, anti-windup and feedforward. Setting a limit field to 0 disables it.
- Damiao motors run over FDCAN at 1 Mbps. DJI CAN groups are 0x200 (motors 1-4), 0x1FF (5-8) and 0x2FF (GM6020 5-7).
- If CAN does not respond, the README says to check the call order of `bsp_fdcan_set_baud` and `bsp_can_init`.
- AC6 cannot link the AC5 prebuilt DSP library (Keil error `L6007U`), so DSP sources are compiled instead; `sync_keil.py` restores this. For `multiple definition` errors, add only the `*Functions.c` files, not every `.c`.
- The README gives no flashing steps, wiring guide or measured results. The board manual is included as a PDF with a Chinese file name.
- No license is stated, so reuse terms are unknown. The last change was 2026-03-12.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
