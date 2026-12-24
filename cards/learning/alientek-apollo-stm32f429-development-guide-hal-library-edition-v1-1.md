# ALIENTEK Apollo STM32F429 Development Guide, HAL Library Edition V1.1

<!-- source: https://github.com/eleboss/DJI_robomaster_car -->
<!-- section: learning/embedded-courses -->
<!-- about: Large Chinese STM32F429 HAL textbook from ALIENTEK covering project setup, clocks, GPIO, UART, timers, sensors, networking and UCOSII, with worked examples. -->

A 1073-page beginner-to-intermediate STM32F429 textbook by board vendor ALIENTEK for its Apollo board, found in a 2017 RoboMaster car repository. It is not a RoboMaster document. The tools are old (MDK 5.20, STM32CubeF4 1.10/1.11). This note rests on the contents list and roughly the first 275 pages.

[Chinese PDF](https://raw.githubusercontent.com/eleboss/DJI_robomaster_car/master/STM32F429%25E5%25BC%2580%25E5%258F%2591%25E6%258C%2587%25E5%258D%2597-HAL%25E5%25BA%2593%25E7%2589%2588%25E6%259C%25AC_V1.1.pdf) · [Repo](https://github.com/eleboss/DJI_robomaster_car) · 1073 pages

## Key points

- Three parts: board hardware, software tools (Keil MDK5, STM32CubeF4, STM32CubeMX), then 61 worked examples. Example chapters usually run peripheral theory, wiring, code, and download check; the early ones add a section on doing the same setup in CubeMX.
- Target chip is the STM32F429IGT6 (LQFP176, 1024 KB flash, 256 KB SRAM). The core board adds 32 MB SDRAM, 512 MB NAND, 32 MB SPI flash and a 256-byte EEPROM. Pin assignments apply only to this board, so remap them for any other controller.
- Clock setup: a 25 MHz crystal feeds the PLL through Stm32_Clock_Init(360,25,2,8) for a 180 MHz system clock. AHB, APB1 and APB2 dividers are 1, 4 and 2, and flash latency must be 5 wait states at 3.3 V.
- Explains the HAL split well: HAL_PPP_Init holds chip-independent settings, while the weak MspInit function holds pins, clocks and interrupts. You override MspInit and the callbacks in your own code, which makes moving to another STM32 easier.
- The UART example receives by interrupt one byte at a time and treats 0x0D 0x0A as end of message. A 16-bit status word uses bit 15 for complete, bit 14 for 0x0D seen, and bits 0-13 for length.
- Shared pins are a recurring trap: USB and CAN both use PA11/PA12 and are chosen by jumper P10. The camera connector also conflicts with JTAG and the SD card, so the authors debug over SWD, which needs as few as two signal wires.
- The authors advise against the STM32 hardware I2C peripheral, calling it hard to use, even though the EEPROM sits on hardware I2C pins (PH4 and PH5).
- Watchdog chapters cover both types. The window watchdog, with a 45 MHz APB1 clock, gives timeouts from about 91 us to 46.6 ms depending on prescaler and counter, and is refreshed in its early-wakeup interrupt.
- Later chapters listed in the contents include PWM, ADC, a wireless module, the MPU9250 nine-axis sensor, memory management, an FPU speed test, Ethernet UDP and the UCOSII real-time OS.
- Power warning: one USB port supplies at most 500 mA and usually less than 5 V at the board. With a 4.3-inch screen, network or camera modules, use a separate supply; the DC input accepts 6 to 24 V.

## Where to look

| Pages | Topic |
|---|---|
| 3-17 | Table of contents |
| 22-37 | Board overview and pin assignment table |
| 38-64 | Schematics explained, usage warnings, study advice |
| 66-107 | MDK5, STM32CubeF4, building a HAL project, program flow |
| 108-122 | Serial download and ST-LINK debugging |
| 123-132 | MDK5 editor tips: code completion, go to definition, search |
| 133-164 | C refresher, clock tree, pin multiplexing, interrupt priorities |
| 165-186 | STM32CubeMX walkthrough |
| 187-197 | Delay, bit-band I/O and printf helper code |
| 199-227 | GPIO output and key input |
| 228-247 | UART |
| 248-257 | External interrupts |
| 258-270 | Independent and window watchdogs |
| 271-279 | Timer interrupts |
| 280 | PWM output starts here (from contents list) |
| 458 | ADC starts here (from contents list) |
| 1030 | UCOSII real-time OS starts here (from contents list) |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
