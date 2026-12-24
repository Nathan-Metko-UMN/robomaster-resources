# STM32F4xx Reference Manual, Chinese edition (ST, February 2013), shared on the RoboMaster forum

<!-- source: https://bbs.robomaster.com/article/2810 -->
<!-- section: electrical/main-boards -->
<!-- about: Chinese edition of ST's STM32F4 reference manual (February 2013), covering clocks, GPIO, DMA, timers, ADC, CAN and other peripherals. -->

Chinese edition of ST's register-level manual for STM32F405/407, F415/417, F42x and F43x chips, dated February 2013 and posted to the forum in November 2016. It is a chip manual with no RoboMaster content. English readers should use ST's own English manual, RM0090, in its current revision.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201611/01/095445enkq7bd9qmcty5pb.attach/STM32F4xx%E4%B8%AD%E6%96%87%E5%8F%82%E8%80%83%E6%89%8B%E5%86%8C.pdf) · [Forum post](https://bbs.robomaster.com/article/2810) · 1284 pages

## Key points

- Open this mainly to match a page or register cited in a Chinese tutorial. Register and bit names are in English here too, so you can search for the same name in RM0090. Section and page numbers may differ between revisions.
- Clock limits in this 2013 edition: 168 MHz for the AHB bus and 84 MHz for APB2. On F405/407, the VOS regulator bit must be 1 for 168 MHz; with VOS at 0 the ceiling is 144 MHz. Check F42x limits in a newer revision.
- Main PLL setup: VCO = input x PLLN / PLLM, and system clock = VCO / PLLP, where PLLP is 2, 4, 6 or 8. Set the flash wait states to suit the clock speed and supply voltage, or flash reads become unreliable.
- Peripheral clocks are off after reset, except for SRAM and the flash interface. Enable the matching bit in RCC_AHBxENR or RCC_APBxENR before touching a peripheral's registers.
- Memory: F405/407 has 192 KB of system SRAM and F42x/43x has 256 KB, plus 4 KB of backup SRAM on both. The 64 KB CCM data RAM connects to the core's D-bus, not to the DMA buses, so keep DMA buffers out of it.
- Flash goes up to 1 MB on F40x/41x and 2 MB on F42x/43x. A 1 MB block has four 16 KB sectors, one 64 KB sector and seven 128 KB sectors; F42x/43x parts have up to 24 sectors. Saving parameters to flash means erasing a whole sector.
- The built-in bootloader can reflash the chip over USART1 (PA9/PA10), USART3 (PB10/11 or PC10/11), CAN2 (PB5/PB13) or USB (PA11/PA12). The CAN and USB routes need an external clock that is a whole number of MHz, from 4 to 26 MHz.
- DMA: each stream picks one of 8 request channels. One transaction moves at most 65,535 items, and a burst must not cross a 1 KB address boundary. Only DMA2 can do memory-to-memory transfers.
- Pins: PA13, PA14, PA15, PB3 and PB4 start up as debug pins, so using them as GPIO can cost you debug access. A pin in analog mode is no longer 5 V tolerant.
- The ADC is a 12-bit successive-approximation type with up to 19 channels: 16 external, two internal and VBAT. Sampling time is set per channel, and lowering the resolution shortens each conversion.

## Where to look

| Pages | Topic |
|---|---|
| 2-32 | Table of contents |
| 49-57 | Bus layout, memory map, boot modes and bootloader pins |
| 58-82 | Flash: wait states, erase, programming, protection |
| 86-104 | Power supply, brown-out reset, low-power modes |
| 105-174 | Reset, clock tree, PLL and clock enable registers |
| 175-193 | GPIO modes, alternate functions and registers |
| 201-232 | DMA streams, channels, FIFO and registers |
| 233-247 | Interrupt vector tables and external interrupts |
| 248-287 | ADC |
| 347-357 | Advanced timers: PWM input, 6-step PWM, one-pulse mode |
| 403-416 | General-purpose timers: clocks, input capture, encoder mode |
| 611-620 | CAN: test modes and receive mailbox mapping |
| 663-664 | I2C registers (start) |
| 713-720 | USART baud rate, control registers and register map |
| 761-762 | SPI and I2S registers (start) |
| 1245-1263 | JTAG/SWD debug port, pins and trace |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
