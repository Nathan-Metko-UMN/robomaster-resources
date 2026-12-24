# TEFCtrl STM32H7 RT-Thread: STM32H723 robot controller firmware template (2026)

<!-- source: https://github.com/Szturin/TEFCtrl_DMstm32H7_rtt -->
<!-- section: embedded/frameworks -->
<!-- about: STM32H723 firmware template on RT-Thread 5.0.2 with Damiao, DJI, Unitree and Snail motor drivers, BMI088 IMU, PID, messaging and watchdog; builds in Keil or CMake. -->

Firmware template for a RoboMaster control board with an STM32H723VGTx, running RT-Thread 5.0.2. It supplies motor, IMU, remote, referee and PID modules plus motor and UART threads. The README describes no finished robot type, and the author's team is not stated.

[Repository](https://github.com/Szturin/TEFCtrl_DMstm32H7_rtt) · C · 2026 · license: not stated · last change 2026-03-25 · **[Code tour](../code-tours/szturin-tefctrl-dmstm32h7-rtt.md)**

## What you need

- STM32H723VGTx board (Cortex-M7 at 480 MHz, 1 MB flash, 320 KB RAM)
- BMI088 IMU on SPI
- Motors, as used: Damiao; DJI M2006, M3508, GM6020; Unitree GO-M8010-6, A1; Snail (PWM)
- W-BUS or S-BUS remote receiver
- arm-none-eabi-gcc 10.3+ and CMake 3.22+ with Ninja, for the CMake build
- Keil MDK 5.x with the AC6 compiler, for the Keil build
- STM32CubeMX 6.x for peripheral setup
- Python 3.8+ for `sync_keil.py`
- RT-Thread 5.0.2 and CMSIS-DSP source (both included)

## Build and run

1. CMake build: `mkdir cmake-build-debug && cd cmake-build-debug`, then `cmake .. -G "Ninja" -DCMAKE_BUILD_TYPE=Debug`, then `ninja`.
2. Keil build: open `MDK-ARM/TEFCtrl_DMstm32H7_template.uvprojx` and click Rebuild.
3. After adding source files, run `python sync_keil.py` to update the Keil project. CMake finds new files by itself.
4. Put robot code in `application/`. The C++ entry point is `application/app_main.cpp` and threads are in `application/task/`.
5. In the CAN startup code, call `bsp_fdcan_set_baud` before `bsp_can_init`; the README lists the wrong order as a cause of no CAN response.
6. After regenerating with CubeMX, check that the startup file has `bl entry`, not `bl main`, and that the PendSV, HardFault and SysTick handlers in `stm32h7xx_it.c` are still commented out.
7. Also check that `main.c` still calls `app_main_init` and `rtt_app_threads_init` and is still a C file in Keil (FileType 1), then run `python sync_keil.py` to restore the DSP sources.

## Where things are

| Path | What is there |
|---|---|
| `application/app_main.cpp` | C++ application entry point |
| `application/task/` | RT-Thread threads: motor, UART/remote, IMU temperature control, optional micro-ROS |
| `application/modules/motor/` | Damiao, DJI, Unitree and Snail motor drivers |
| `application/modules/algorithm/` | PID with VOFA+ tuning, Mahony filter, EKF/Kalman, math tools |
| `application/modules/topic/` | Publish/subscribe messaging between threads |
| `application/modules/daemon/` | Software watchdog for offline devices |
| `application/modules/referee/` | Referee system communication |
| `application/bsp/` | Board drivers: FDCAN, UART with DMA, DWT delay, BMI088 over SPI |
| `docs/rt-thread-porting.md` | 10 GCC problems met while porting RT-Thread 5.0.2, with fixes |
| `docs/cubemx-regen-fix.md` | Checklist to follow after CubeMX regenerates code |
| `docs/micro-ros-porting.md` | micro-ROS integration guide, building `libmicroros.a` in Docker |
| [`TEFCtrl_DMstm32H7_template.ioc`](https://github.com/Szturin/TEFCtrl_DMstm32H7_rtt/blob/main/TEFCtrl_DMstm32H7_template.ioc) | CubeMX pin and peripheral configuration |

## Good to know

- Thread periods: `motor` 1 ms (Damiao motors and M2006 speed loop), `unitree` 2 ms, `uart` 5 ms. The micro-ROS thread is compiled only when enabled.
- CubeMX code stays in `Core/` and robot code in `application/`, so regenerating does not overwrite robot code. It can still break the startup file, interrupt handlers and Keil project.
- PID has position and incremental forms, with derivative on measurement (position form), derivative low-pass filter, integral separation, anti-windup and feedforward. A limit set to 0 is disabled. Gains can be tuned over serial from VOFA+.
- Damiao motors use FDCAN at 1 Mbps. Unitree motors use half-duplex RS485 on USART3 at 4 Mbps with hardware direction control.
- The watchdog uses static memory and calls its callback once when a device goes offline, not repeatedly.
- The RT-Thread heap is set to 64 KB (`RT_HEAP_SIZE` is 16384 32-bit words), raised from the 4 KB default. The FinSH command line is enabled, and log output goes to `uart1`.
- The README gives no flashing steps, wiring diagram, exact board name or test results. An `openocd.cfg` is in the root, but its use is not explained.
- The README describes no chassis, gimbal or shooter control logic, so expect to write the robot behavior yourself.
- No license is stated, so ask the author about reuse terms. The repository has 0 stars and was created and last changed on 2026-03-25.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
