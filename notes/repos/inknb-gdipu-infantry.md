# gdipu_Infantry: bare-metal STM32F427 firmware for a mecanum infantry (GDIPU)

<!-- source: https://github.com/inknb/gdipu_Infantry -->
<!-- section: embedded/robot-code -->
<!-- about: Bare-metal STM32F427 firmware in C for a mecanum infantry robot, with a documented CAN ID map, Damiao pitch, GM6020 yaw, power limit and referee system UI. -->

Embedded control firmware in C for a mecanum wheel infantry robot from Guangdong Industry Polytechnic University. It covers chassis, gimbal, shooter, remote control, power limit and referee system UI without an RTOS. The README does not state a season or how finished or tested the code is.

[Repository](https://github.com/inknb/gdipu_Infantry) · C · Guangdong Industry Polytechnic University · license: AGPL-3.0 · last change 2026-03-07

## What you need

- STM32F427 main controller
- 4x M3508 chassis motors on CAN1
- 2x M3508 friction wheel motors and 1x M2006 feeder wheel motor on CAN2
- GM6020 yaw motor on CAN2, DIP switch set to 5
- Damiao pitch motor in MIT mode on CAN2 (model not given)
- WitMotion HWT606 IMU on USART1 at 921600 bps
- DBUS remote receiver on USART3 and referee system link on USART6
- Supercapacitor module on CAN1, ID 0x211
- Keil uVision 5 or another ARM IDE, plus a J-Link or ST-Link debugger

## Build and run

1. Check motor IDs and DIP switches before power-on; the README warns they are not defaults. CAN1: chassis LF, RF, LB, RB = 0x201 to 0x204, supercapacitor = 0x211.
2. On CAN2 set feeder wheel = 0x205, left and right friction wheels = 0x206 and 0x207, yaw GM6020 = 0x209 (DIP switch 5), Damiao pitch motor = 0x10C in MIT mode.
3. Wire the serial ports: IMU to USART1 (921600 bps), DBUS receiver to USART3 (100000 bps), referee system video link module to USART6 (115200 bps).
4. Open the code in Keil uVision 5 or another ARM IDE and flash with J-Link or ST-Link. The README gives no build or flash commands.
5. Right switch S1 selects the mode: up = keyboard and mouse (`KB_CONTROL`), middle = remote with follow mode (`RC_CONTROL`), down = spinning (`SPIN_CONTROL`).
6. Left switch S2 controls the shooter: down starts the friction wheels and allows firing, up is safe mode with the friction wheels stopped.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/inknb/gdipu_Infantry/blob/main/README.md) | Task rates, CAN ID table, serial port settings and remote switch functions (Chinese) |
| [`infantry.ioc`](https://github.com/inknb/gdipu_Infantry/blob/main/infantry.ioc) | STM32CubeMX project with the pin and peripheral setup |
| `control/robot_status.c` | Task scheduler driven by the 1 ms TIM2 tick; start reading here |
| `control/chassis_control.c` | Chassis motion control |
| `control/gimbal_control.c` | Gimbal control |
| `control/rc_control.c` | Maps remote control input to robot modes |
| [`periphs/`](https://github.com/inknb/gdipu_Infantry/tree/main/periphs) | Device drivers: CAN receive and send, DBUS, IMU, PID, filters, CRC, referee system parsing and custom UI drawing |
| [`Core/`](https://github.com/inknb/gdipu_Infantry/tree/main/Core) | STM32 startup and peripheral code: main, clock, interrupts, GPIO, USART, timers, CAN, DMA, window watchdog |
| [`RTT/`](https://github.com/inknb/gdipu_Infantry/tree/main/RTT) | SEGGER RTT library for debug output |

## Good to know

- No RTOS: TIM2 gives a 1 ms time base and flags trigger tasks in the main loop. Listed rates are remote parsing 100 Hz, chassis 50 Hz and gimbal about 33 Hz.
- The README lists the gimbal PID task at only about 33 Hz. Check the real rate in `control/robot_status.c` before reusing the gimbal code.
- The IMU driver is named `hwt906.c`, but the code currently targets the HWT606, which replaced the HWT906 because of a hardware problem. An HWT906 may need driver changes.
- The supercapacitor uses CAN ID 0x211 instead of the usual 0x210. Change the `SUPERCAP` macro if your module differs.
- The README shows a `Drivers/` folder with CMSIS and the STM32 HAL, but it is not in the top-level listing. You may have to regenerate it from `infantry.ioc`.
- No Keil project file or folder appears in the top-level listing, and the README has no build steps. Expect to create or regenerate the project yourself.
- The README does not mention auto-aim, an onboard computer link, PID values, robot dimensions or test results.
- License is AGPL-3.0: distributing modified versions, or offering them over a network, carries source-sharing conditions. Read `LICENSE` before reuse.
- The repository was created 2026-01-31 and last changed 2026-03-07.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
