# stm_regis_hal: 68-lesson STM32F103 course comparing register-level and HAL code

<!-- source: https://github.com/czself/stm_regis_hal -->
<!-- section: learning/embedded-courses -->
<!-- about: A 68-lesson STM32F103C8T6 course in Chinese with paired register-level and HAL PlatformIO projects, from GPIO to FreeRTOS, CAN and a bootloader with UART, CAN and LoRa updates. -->

A self-study embedded C course for the STM32F103C8T6 (Blue Pill), not robot code. Its 68 lessons, numbered 00 to 67, each pair Chinese notes with a register-level and a HAL PlatformIO project, from GPIO to FreeRTOS, a bootloader and firmware updates. The author's team is not stated.

[Repository](https://github.com/czself/stm_regis_hal) · C · license: not stated · last change 2026-12-21

## What you need

- STM32F103C8T6 board (Blue Pill, Arm Cortex-M3); typical setup is an 8 MHz external crystal and 72 MHz system clock
- ST-Link programmer over SWD
- PlatformIO Core, or VS Code with the PlatformIO extension
- Lesson parts: AT24C02 EEPROM (27), SSD1306 OLED (28), MPU6050 IMU (29), W25Q64 SPI flash (31)
- CAN hardware for lessons 32, 65 and 67; the README does not name a transceiver
- SX1278 433 MHz LoRa module for lesson 66; lesson 67 also uses LoRa
- External SRAM (lesson 42) and a parallel TFT LCD (lesson 43), both on the FSMC bus; a 12864 LCD for lesson 62
- Python on a PC for the UART firmware update tool in lesson 64

## Build and run

1. Install PlatformIO Core or the PlatformIO extension for VS Code. Lesson 00 covers environment setup.
2. From the repository root, build the register version of lesson 01: `pio run -d stm32_full/01_led/reg`
3. Build the HAL version of the same lesson: `pio run -d stm32_full/01_led/hal`
4. Connect the ST-Link and flash the register version: `pio run -d stm32_full/01_led/reg -t upload`
5. For another lesson, replace `01_led` with its folder name. Each `reg/` and `hal/` folder has its own `platformio.ini`.
6. Check wiring, pins and expected output in that lesson's `README.md` before powering the board.

## Where things are

| Path | What is there |
|---|---|
| [`stm32_full/00_environment_intro/`](https://github.com/czself/stm_regis_hal/tree/main/stm32_full/00_environment_intro) | Toolchain setup and first project |
| [`stm32_full/01_led/`](https://github.com/czself/stm_regis_hal/tree/main/stm32_full/01_led) | GPIO output lesson; the README's suggested first register versus HAL comparison |
| [`stm32_full/13_timer_encoder/`](https://github.com/czself/stm_regis_hal/tree/main/stm32_full/13_timer_encoder) | Timer encoder mode for quadrature encoders |
| [`stm32_full/20_adc_dma/`](https://github.com/czself/stm_regis_hal/tree/main/stm32_full/20_adc_dma) | Continuous ADC sampling moved to memory by DMA |
| [`stm32_full/25_uart_packet_protocol/`](https://github.com/czself/stm_regis_hal/tree/main/stm32_full/25_uart_packet_protocol) | Serial packets with header, tail, checksum and parsing |
| [`stm32_full/32_can_basic/`](https://github.com/czself/stm_regis_hal/tree/main/stm32_full/32_can_basic) | CAN bit rate, identifiers and filters; continued in `stm32_full/65_can_advanced/` |
| [`stm32_full/44_freertos_intro_porting/`](https://github.com/czself/stm_regis_hal/tree/main/stm32_full/44_freertos_intro_porting) | Start of the FreeRTOS series, lessons 44 to 60 |
| [`stm32_full/60_freertos_adc_dma/`](https://github.com/czself/stm_regis_hal/tree/main/stm32_full/60_freertos_adc_dma) | DMA half-full and full events wake a FreeRTOS task that averages the samples |
| [`stm32_full/63_bootloader_iap/`](https://github.com/czself/stm_regis_hal/tree/main/stm32_full/63_bootloader_iap) | Flash partitioning, vector table move and jump to the application |
| [`stm32_full/64_uart_ota/`](https://github.com/czself/stm_regis_hal/tree/main/stm32_full/64_uart_ota) | Firmware update over UART with CRC16/CRC32 and a Python PC tool |
| [`stm32_full/67_multichannel_ota/`](https://github.com/czself/stm_regis_hal/tree/main/stm32_full/67_multichannel_ota) | One bootloader that accepts updates over UART, CAN or LoRa |
| [`stm_register/`](https://github.com/czself/stm_regis_hal/tree/main/stm_register) | Separate bare-metal guide using only GCC and the datasheet; short BSRR and GPIO register notes are in `re/register/` |

## Good to know

- This is general STM32 training material. The README does not mention RoboMaster, robots, motors, the referee system or any competition board.
- The main board is the STM32F103C8T6. For another STM32, expect to change the `platformio.ini` board settings, clock setup, pins and register-level code.
- The STM32F103C8T6 has no FSMC peripheral, so lessons 42 and 43 should need a larger STM32F103. The main README does not mention this; check those lesson READMEs.
- The author advises reading `reg/` first and then `hal/`, and following the lesson numbers because later lessons depend on earlier ones. Each lesson README ends with self-test questions.
- The lesson notes are in Chinese, so a non-reader will rely mostly on the C code, the `platformio.ini` files and machine translation.
- In lesson 67, the first channel to receive valid data handles that update. It reuses the UART update protocol and adds reassembly of CAN fragments.
- `stm32_full.zip` is a packaged copy that is not updated automatically when the folder changes. Use the files in `stm32_full/`.
- No license is stated, so reuse terms are unknown. Ask the author before copying code into a team repository.
- The README gives no test results or list of lessons verified on hardware. It tells readers to check pins, timing and expected output per lesson.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
