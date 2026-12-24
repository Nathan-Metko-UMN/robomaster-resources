# G6020-M3508-M2006-DM-motor-test: STM32F405 test firmware for DJI and Damiao motors

<!-- source: https://github.com/MYFSillyBa/G6020-M3508-M2006-DM-motor-test -->
<!-- section: embedded/drivers -->
<!-- about: STM32F405 HAL and FreeRTOS firmware that tests DJI GM6020, M3508, M2006 and Damiao DM4310 motors over two 1 Mbps CAN buses. -->

Firmware for an STM32F405RGT6 board that drives DJI GM6020, M3508 and M2006 motors and the Damiao DM4310 over two CAN buses. The GitHub description calls it all-in-one code to test whether each motor works; the README calls it a low-level motor control and multitasking framework. No team is named.

[Repository](https://github.com/MYFSillyBa/G6020-M3508-M2006-DM-motor-test) · C · license: MIT · last change 2026-11-07

## What you need

- Board with STM32F405RGT6 (Cortex-M4, 168 MHz)
- CAN transceivers on CAN1 and CAN2
- Motors to test: DJI M3508, M2006, GM6020 or Damiao DM4310
- Keil MDK v5
- STM32Cube HAL library
- FreeRTOS with the CMSIS-RTOS V1 API

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/MYFSillyBa/G6020-M3508-M2006-DM-motor-test/blob/main/README.md) | Chinese README: clock and CAN timing, pin table, role of each source file |
| [`test_3508.ioc`](https://github.com/MYFSillyBa/G6020-M3508-M2006-DM-motor-test/blob/main/test_3508.ioc) | STM32CubeMX project file with the pin and peripheral setup |
| [`MDK-ARM/`](https://github.com/MYFSillyBa/G6020-M3508-M2006-DM-motor-test/tree/main/MDK-ARM) | Keil MDK project folder |
| [`Core/`](https://github.com/MYFSillyBa/G6020-M3508-M2006-DM-motor-test/tree/main/Core) | STM32CubeMX application code folder; the README does not give folder paths for its source files |
| [`User/`](https://github.com/MYFSillyBa/G6020-M3508-M2006-DM-motor-test/tree/main/User) | User code folder; its contents are not listed |
| [`Drivers/`](https://github.com/MYFSillyBa/G6020-M3508-M2006-DM-motor-test/tree/main/Drivers) | Driver library folder |
| [`Middlewares/`](https://github.com/MYFSillyBa/G6020-M3508-M2006-DM-motor-test/tree/main/Middlewares) | Middleware folder |
| [`CMakeLists.txt`](https://github.com/MYFSillyBa/G6020-M3508-M2006-DM-motor-test/blob/main/CMakeLists.txt) | CMake build file; the README does not mention it |

## Good to know

- CAN1 uses PA11 (RX) and PA12 (TX). CAN2 uses PB12 (RX) and PB13 (TX). Both run at 1 Mbps: prescaler 3, BS1 10 TQ, BS2 3 TQ, with APB1 at 42 MHz. A board with other pins or clocks needs these changed.
- USART3 is on PB10 (TX) and PB11 (RX) at 100000 bps, 8N1, with DMA1 Stream1 for receive and Stream3 for transmit. The README says only that this rate is common for high-speed peripherals or custom remote control protocols.
- TIM2 supplies the system tick while FreeRTOS runs, so do not reuse it. `stm32f4xx_it.c` holds the interrupt handlers for CAN1, CAN2, DMA and USART3.
- `main.c` holds the cascaded PID code, the CAN receive callback and the feedback parsing. `freertos.c` holds the task scheduling, with `StartDefaultTask` as the example entry point.
- `test_DM.c` and `test_DM.h` drive the Damiao motor in MIT mode: float and integer conversion, frame packing and the control commands.
- `Filter.c` sets the CAN mask filters for both buses, enables the receive interrupts and uses FIFO0.
- The README gives no build, flash or wiring steps, and does not explain how to select the motor under test, its CAN ID or its target value. Expect to read `main.c` and `freertos.c` first.
- No PID gains, test results or pass/fail criteria are given in the README. Check the gains and output limits in the code before powering a motor.
- MIT license. The repository was created on 2026-05-24 and last changed on 2026-11-07.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
