# RM2027AT: C robot control framework for the AT32F423 MCU (team not stated, 2027)

<!-- source: https://github.com/tzhazuma/RM2027AT-Empty -->
<!-- section: embedded/frameworks -->
<!-- about: C framework on FreeRTOS V11.3.1 for AT32F423 robot controllers, with DJI CAN motor, TT motor, servo and DBUS/SBUS drivers and an M3508 speed PID example. -->

Layered C firmware framework for a robot main controller based on the AT32F423. It supplies motor, servo, remote receiver and PID code, plus one M3508 speed control example. It is a base to build on: no chassis, gimbal or shooter code is described. The README names no team or robot type.

[Repository](https://github.com/tzhazuma/RM2027AT-Empty) · C · 2027 · license: not stated · last change 2026-10-12

## What you need

- Board with an AT32F423 MCU (the linker script is for AT32F423xC); board model not stated
- DJI motors: M2006 with C610 ESC, M3508 with C620 ESC, or GM6020 in current mode
- Optional: up to 6 TT DC motors and 6 PWM servos
- DBUS or SBUS remote receiver on USART6
- FreeRTOS V11.3.1 (included in the repository)
- CMake with the GCC arm-none-eabi toolchain, or Keil MDK V5

## Build and run

1. Clone the repository or download the GitHub ZIP. The FreeRTOS source is committed as normal files, so no submodule step is needed.
2. CMake/GCC: configure with `cmake --preset Debug`, then build with `cmake --build --preset Debug`. Use `--preset Release` for a release build.
3. Keil: open `project/MDK_V5/RM2027AT.uvprojx` instead.
4. Before running the example, connect an M3508 with C620 on CAN1, ID 1. It commands 500 rpm by default, so secure the motor first.
5. Adjust the motor configuration and PID parameters in `Application/Src/robot_main.c` for your hardware.
6. Write your robot code in `robot_main(void *args)` in the same file. Read the remote with `dbus_get()` and time the loop with `os_delay()`.
7. To stop all TT and DJI motors, include `Components/Inc/motor.h` and call `motor_shutdown()`.

## Where things are

| Path | What is there |
|---|---|
| `Application/Src/robot_main.c` | User entry point and the M3508 speed PID example |
| `project/src/main.c` | Startup and direct initialization of components |
| [`Components/`](https://github.com/tzhazuma/RM2027AT-Empty/tree/master/Components) | DBUS/SBUS remote, TT motor, DJI CAN motor and servo drivers |
| [`Bsp/`](https://github.com/tzhazuma/RM2027AT-Empty/tree/master/Bsp) | Board pin mapping, PWM, CAN, UART, ADC, LED and OS thread interfaces |
| [`Algorithm/`](https://github.com/tzhazuma/RM2027AT-Empty/tree/master/Algorithm) | Hardware-independent PID, ramp, math tools and ring buffer |
| [`docs/`](https://github.com/tzhazuma/RM2027AT-Empty/tree/master/docs) | API design, framework design, pin mapping, DJI motor and SBUS documents (Chinese file names) |
| [`CMakePresets.json`](https://github.com/tzhazuma/RM2027AT-Empty/blob/master/CMakePresets.json) | Debug and Release build presets |
| `cmake/gcc-arm-none-eabi.cmake` | GCC toolchain definition |
| `project/MDK_V5/RM2027AT.uvprojx` | Keil project |
| [`RM2027AT.ATWP`](https://github.com/tzhazuma/RM2027AT-Empty/blob/master/RM2027AT.ATWP) | Project file for the ATWP-generated startup and peripheral code |
| [`openocd.cfg`](https://github.com/tzhazuma/RM2027AT-Empty/blob/master/openocd.cfg) | OpenOCD configuration; `pyocd.yaml` is also present for pyOCD |
| [`AGENT_HANDOFF.md`](https://github.com/tzhazuma/RM2027AT-Empty/blob/master/AGENT_HANDOFF.md) | Handoff notes for coding agents, judging by the name. A second README with a partly Chinese file name covers quick start and agent handoff. |

## Good to know

- Layers run Application, Components, Bsp, then vendor and generated code. Algorithm depends on neither the hardware nor the upper layers, so its PID and ramp code should be the easiest part to reuse.
- DBUS and SBUS share USART6. The driver tells them apart by packet length: 18 bytes for DBUS, 25 for SBUS. SBUS gives 16 analog and 2 digital channels with frame-loss and failsafe detection.
- The example runs every 10 ms and computes motor current from measured rpm. It reads an SBUS snapshot into `remote`, but no channel is bound to the target speed.
- The example does not check for a lost remote or reset the PID. The drivers have their own feedback and command timeouts. Check `valid` and `online` before using remote input.
- GM6020 support is described for current mode only.
- The README gives no flashing steps. OpenOCD and pyOCD configuration files are present, but the debug probe and flash command are not stated.
- The README does not mention an IMU, referee system, supercapacitor or auto-aim link, and gives no test results.
- The original board has two CAN buses, an ADC and three numbered LEDs, all red. On another board, revise the pin mapping in `Bsp/` and the generated peripheral setup.
- No license is stated, so ask the author about reuse terms. The README is in Chinese, and the linked documents have Chinese titles.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
