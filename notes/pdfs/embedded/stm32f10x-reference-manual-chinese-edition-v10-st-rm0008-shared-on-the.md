# STM32F10x Reference Manual, Chinese edition V10 (ST RM0008), shared on the forum in 2019

<!-- source: https://bbs.robomaster.com/article/5319 -->
<!-- section: embedded/tutorials -->
<!-- about: Chinese translation of ST's RM0008 manual for STM32F1 chips; English readers should use ST's English original, and it does not cover STM32F4 boards. -->

Chinese translation of ST's RM0008 reference manual for STM32F101, F102, F103, F105 and F107 chips, shared in a January 2019 post. It is a general chip manual, not a team document. English readers should use ST's own English RM0008, which is the source text and may be newer.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201901/12/114530rfs0mxdkdkkgst2y.attach/STM32%E4%B8%AD%E6%96%87%E5%8F%82%E8%80%83%E6%89%8B%E5%86%8C_V10.pdf) · [Forum post](https://bbs.robomaster.com/article/5319) · 754 pages · Not stated

## Key points

- Version: the translators checked it fully against English Rev 9 (June 2009), then patched in the changes listed for Rev 10 (December 2009). They did not proofread all of Rev 10 line by line, so confirm critical details in the English manual.
- Scope: it covers only the STM32F1 family (Cortex-M3). It is not the register reference for STM32F4 boards such as DJI's Type A and Type C; those need ST's F4 manual.
- It explains peripherals and registers. Pinouts, electrical limits, package data and order codes are in each chip's datasheet instead.
- Clock limits: AHB and APB2 run at up to 72 MHz and APB1 at up to 36 MHz. With the internal HSI oscillator feeding the PLL, the system clock tops out at 64 MHz, or 36 MHz on F105/F107.
- After reset, all peripheral clocks are off except SRAM and the flash interface. Enable a peripheral's clock in the RCC registers before using it, and enable the AFIO clock before mapping external interrupts.
- On chips with one CAN port, CAN RX/TX can be mapped to PA11/PA12, PB8/PB9 or PD0/PD1. The PB8/PB9 option is not available on 36-pin packages.
- Motor-related timer features are in the TIM1/TIM8 chapter: PWM, complementary outputs with dead time, brake input, six-step PWM, quadrature encoder input and Hall sensor input.
- ADC: one conversion takes 1 microsecond with a 14 MHz ADC clock and 1.5-cycle sampling. The manual advises running self-calibration once at power-up.
- The internal temperature sensor's offset can differ by up to 45 degrees C between chips. Use it to track temperature changes and fit an external sensor for absolute readings.
- Each DMA1 channel is shared by several peripherals, and only one request can be active on a channel at a time. Check the request tables before assigning UART, SPI, I2C, timer and ADC channels.

## Where to look

| Pages | Topic |
|---|---|
| 1-5 | Translation notes, part naming, chapter-to-chip cross reference |
| 7-23 | Table of contents |
| 25-33 | Bus architecture, memory map, flash layout, boot modes |
| 37-46 | Power control and low-power modes |
| 54-104 | Reset and clocks (F105/F107 from page 78) |
| 105-129 | GPIO modes, pin remapping, debug port pins |
| 130-141 | Interrupt vectors and external interrupts |
| 142-154 | DMA, with channel request tables on 148-149 |
| 155-181 | ADC |
| 182-198 | DAC |
| 199-252 | Advanced timers TIM1/TIM8: PWM, dead time, encoder, Hall |
| 253-286 | General-purpose timers (registers start on 282 and run past 286) |
| 427-438 | CAN: test modes, filters, bit timing, interrupts |
| 486-490 | SPI registers |
| 532-542 | USART: DMA use, flow control, registers |
| 746-748 | Trace and debug-mode support |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
