# RM2027-EC-HW3-HW-I2C: STM32F103 LED, serial and OLED training homework, season 2027

<!-- source: https://github.com/lancerArtoriaPendragon/RM2027-EC-HW3-HW-I2C -->
<!-- section: embedded/tutorials -->
<!-- about: STM32F103 training homework: LED chaser with buttons, a DMA serial protocol and an SSD1306 OLED over hardware I2C, with notes on common faults. -->

A finished homework exercise from the embedded control group of a team called Nanhai Shark (translated name). An STM32F103C8T6 board runs a three-LED chaser controlled by two buttons and a 6-byte serial protocol, with status on an SSD1306 OLED over hardware I2C. It is not code for a competition robot.

[Repository](https://github.com/lancerArtoriaPendragon/RM2027-EC-HW3-HW-I2C) · C · Nanhaisha · 2027 · license: not stated · last change 2026-11-14

## What you need

- STM32F103C8T6 board (64 KB flash, 20 KB RAM) with 8 MHz crystal
- 0.96 inch SSD1306 OLED, I2C, with 4.7k pull-ups to 3.3 V on the module or added externally
- 3 LEDs with 220 ohm resistors, 2 push buttons
- ST-Link V2 over SWD
- USB serial adapter or equivalent for USART1 at 115200 8N1
- STM32CubeMX 6.15.0 with STM32Cube FW_F1 V1.8.7
- arm-none-eabi-gcc 10.3.1 (STM32CubeCLT 1.22.0)
- CMake and Ninja; the author used CLion 2026.2.2

## Build and run

1. Wire LEDs to PB12, PB13, PB14 (lit when high), direction button to PB10, pause button to PB11 (both active low).
2. Wire the OLED: SCL to PB6, SDA to PB7. With power off, measure SCL to VCC and SDA to VCC. The README uses a continuity beep, but a 4.7k resistor may not beep, so read the resistance. Add 4.7k pull-ups to 3.3 V if absent.
3. Connect serial to PA9 (TX) and PA10 (RX), 115200 8N1. Set the terminal to send hex and receive text.
4. Open the project in CLion or another CMake tool and build with Ninja. `CMakePresets.json` is included; the README gives no exact build commands. The output is `RM2027-EC-HW3.elf`.
5. Flash the ELF with ST-Link over SWD. If it reports `No STM32 target found!`, check the board's USB power first: the 3.30 V reading from ST-Link does not prove the chip is powered.
6. Send `AA 01 00 2C 01 D8` to run forward at 300 ms per step, or `AA 00 01 E8 03 96` to pause with direction reversed and 1000 ms per step.
7. Check for a reply such as `STATE=RUN,DIR=FWD,STEP=200,LED=1`. Replies follow accepted packets and button presses, not LED steps.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/lancerArtoriaPendragon/RM2027-EC-HW3-HW-I2C/blob/main/README.md) | Chinese report: pinout, protocol, design reasoning, fault list, code excerpts, memory use |
| `Core/Src/main.c` | Application logic: main loop, button and serial callbacks, packet checks |
| `Core/Src/OLED.c` | SSD1306 driver; its two low-level write functions use the I2C1 peripheral |
| `Core/Inc/OLED_Font.h` | Font table for the display |
| `Core/Src/i2c.c` | CubeMX-generated I2C1 setup |
| `Core/Src/usart.c` | CubeMX-generated USART1 setup |
| [`RM2027-EC-HW3.ioc`](https://github.com/lancerArtoriaPendragon/RM2027-EC-HW3-HW-I2C/blob/main/RM2027-EC-HW3.ioc) | CubeMX project with pin, clock and DMA settings |
| [`CMakePresets.json`](https://github.com/lancerArtoriaPendragon/RM2027-EC-HW3-HW-I2C/blob/main/CMakePresets.json) | CMake presets for the build |
| [`STM32F103XX_FLASH.ld`](https://github.com/lancerArtoriaPendragon/RM2027-EC-HW3-HW-I2C/blob/main/STM32F103XX_FLASH.ld) | Linker script |

## Good to know

- Interrupts only set flags or copy a packet; the main loop makes all state changes. Timing uses `HAL_GetTick()` differences instead of `HAL_Delay()`, so buttons and serial keep working while paused. The time base is reset on resume to avoid skipped LEDs.
- Packet: `AA RUN DIR STEP_L STEP_H CHECK`. RUN 01 runs, 00 pauses; DIR 00 is forward, 01 reverse (the internal `dir` variable is the opposite). STEP is 100 to 2000 ms, low byte first. CHECK is the sum of the first five bytes modulo 256. Invalid packets are dropped.
- A full OLED refresh takes about 300 ms (1024 I2C transactions of about 290 us at 100 kHz) and blocks the main loop. LED steps therefore redraw only line 4, which still takes about 75 ms.
- Hardware I2C needs external pull-ups: the STM32F1 HAL ignores the `Pull` setting on open-drain pins. The HAL address is `0x78`, which is `0x3C` shifted left by one.
- I2C calls use a 10 ms timeout because the STM32F1 BUSY bit can lock up; `HAL_MAX_DELAY` could then hang the main loop.
- In CubeMX files, keep loop code after `USER CODE BEGIN 3` and before the closing brace of `while(1)`. Code placed just before that marker was erased when the author regenerated the project.
- Reported build size: 19900 B flash (30.36%) and 2568 B RAM (12.54%). The software I2C version uses 18528 B flash and the same RAM.
- The required software I2C version is in a separate repository, `lancerArtoriaPendragon/RM2027-EC-HW3-SW-I2C`. A second Chinese document here compares the two methods, and a demo video is included.
- No license is stated. The README, extra notes and quoted code comments are in Chinese. The README covers no motors, CAN bus, RTOS or referee system.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
