# STM32F10xxx Reference Manual (RM0008), Chinese edition, copy in the VESC-Driver repo

<!-- source: https://github.com/OuyangJunyuan/VESC-Driver -->
<!-- section: electrical/main-boards -->
<!-- about: Chinese edition of ST's RM0008 reference manual for STM32F1 chips, covering clocks, GPIO, DMA, ADC, motor-control timers and CAN; use ST's English version. -->

Chinese translation of ST's RM0008 manual for STM32F101/102/103/105/107 chips, bundled with the VESC-Driver motor ESC code. It is a general chip manual, not a RoboMaster document. English readers should use ST's own English RM0008 instead.

[Chinese PDF](https://raw.githubusercontent.com/OuyangJunyuan/VESC-Driver/master/note/STM32F10xxx%E5%8F%82%E8%80%83%E6%89%8B%E5%86%8C.pdf) · [Repo](https://github.com/OuyangJunyuan/VESC-Driver) · 754 pages

## Key points

- The translation was fully checked against English Rev 9 (June 2009). Rev 10 (December 2009) changes were only patched in from its revision history, so any later ST corrections are missing.
- It covers how peripherals work and their registers. Pinouts, electrical limits and package data are in the separate datasheets, and flash programming is in a separate ST manual.
- Chip classes used throughout: low density is 16-32 KB flash, medium 64-128 KB, high 256-512 KB. The F105/F107 connectivity line has its own clock chapter, so check which class your chip is before reading.
- Clock limits: AHB and APB2 run at up to 72 MHz, APB1 at up to 36 MHz. With the internal oscillator feeding the PLL, the system clock tops out at 64 MHz, or 36 MHz on F105/F107.
- Peripheral clocks are off after reset (SRAM and the flash interface excepted). Enable the clock in the RCC registers before using a peripheral.
- For motor drive, TIM1 and TIM8 provide complementary PWM with programmable dead time, a brake input, six-step output, and encoder and Hall sensor interfaces.
- ADC: at a 14 MHz ADC clock the shortest conversion is 14 cycles, or 1 us. The manual advises running self-calibration at power-up. Dual-ADC modes can sample two channels at the same time.
- The internal temperature sensor can be offset by up to 45 C between chips. Use it to track temperature changes and fit an external sensor for absolute readings.
- On single-CAN parts, CAN RX/TX sit on PA11/PA12 by default and can be remapped to PB8/PB9 (not on 36-pin packages) or PD0/PD1.

## Where to look

| Pages | Topic |
|---|---|
| 3-5 | Part number decoding and chapter-by-chip tables |
| 25-33 | Memory map, flash layout, boot modes |
| 37-46 | Power supply and low-power modes |
| 54-77 | Reset and clocks, F101/F102/F103 |
| 78-104 | Reset and clocks, F105/F107 |
| 105-129 | GPIO, pin remapping, debug pins |
| 130-141 | Interrupts and external events |
| 142-154 | DMA and request tables |
| 155-181 | ADC |
| 182-198 | DAC |
| 199-252 | TIM1/TIM8: PWM, dead time, brake, Hall, encoder |
| 253-286 | General-purpose timers: modes and main registers |
| 427-438 | CAN: test modes, filters, bit timing, interrupts |
| 486-490 | SPI registers |
| 532-542 | USART: DMA, flow control, registers |
| 746-748 | Trace and debug module |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
