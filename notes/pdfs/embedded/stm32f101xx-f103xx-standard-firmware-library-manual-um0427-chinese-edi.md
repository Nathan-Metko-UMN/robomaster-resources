# STM32F101xx/F103xx Standard Firmware Library Manual UM0427 (Chinese edition, shared 2018)

<!-- source: https://bbs.robomaster.com/article/4989 -->
<!-- section: embedded/drivers -->
<!-- about: Chinese edition of ST's UM0427 manual: function reference for the old STM32F101/F103 firmware library, including CAN, timers, DMA and GPIO. -->

Chinese edition of ST user manual UM0427, the function reference for the old STM32F10x firmware library. It was shared in a 2018 forum post about CAN communication and is not a RoboMaster team document. It covers only F101 and F103 chips and an early library version.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201811/04/232630xc7s7uuyktgst7sx.attach/%E5%9B%BA%E4%BB%B6%E5%87%BD%E6%95%B0%E5%BA%93CH.pdf) · [Forum post](https://bbs.robomaster.com/article/4989) · 368 pages

## Key points

- This is a generic chip library reference with no robot content. English readers should look for ST's own English UM0427 first and use this file mainly to follow Chinese posts that cite it.
- Every function gets a fixed-format table: prototype, behavior, inputs, outputs, return value, preconditions and other library functions called, usually followed by a short C example.
- Naming is regular across peripherals: PPP_DeInit restores register defaults, PPP_Init applies a settings structure, PPP_StructInit fills that structure with defaults, PPP_Cmd turns the peripheral on or off, and PPP_ITConfig controls interrupts.
- Usual start-up order: enable the peripheral clock through RCC, fill the init structure, call PPP_Init, then call PPP_Cmd with ENABLE.
- The CAN chapter is the most relevant to the forum post. It covers protocol 2.0A and 2.0B, normal, silent, loopback and silent-loopback modes, filters with ID and mask, two receive FIFOs, and transmit mailboxes.
- CAN_Transmit returns the mailbox number it used, or CAN_NO_MB when no mailbox is free, so code should check the return value. The example sends a 2-byte standard-ID data frame.
- Debug mode adds parameter checking through assert_param and reports the source file and line of an error. The manual advises removing it from the final program because it makes code larger and slower.
- ADC trap: after ADC_Init, each channel in use still needs its own channel configuration call to set conversion order and sample time.
- Limits worth knowing: the clock output pin must stay at or below 50 MHz, and the SysTick reload value must be between 1 and 0x00FFFFFF (24-bit counter).
- The text has typos in some function names and tables, such as "Watchdong" for Watchdog and FIFO 0 listed twice where FIFO 1 is meant. Check names against the library header files before copying.

## Where to look

| Pages | Topic |
|---|---|
| 27-31 | Abbreviations, naming rules, common types |
| 32-37 | Library files, setup steps, debug checks |
| 39-61 | ADC |
| 70-85 | CAN: init, filters, send, receive, interrupts |
| 86-96 | DMA |
| 97-103 | External interrupts (EXTI) |
| 104-119 | Flash memory |
| 120-133 | GPIO and pin remapping |
| 134-155 | I2C |
| 156-160 | Independent watchdog |
| 161-186 | Interrupt controller (NVIC) |
| 193-213 | Clocks and reset (RCC) |
| 223-236 | SPI |
| 237-241 | SysTick |
| 242-274 | General-purpose timers (TIM2 to TIM4); chapter continues past 274 |
| 297-338 | TIM1 functions; USART follows, around page 358 |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
