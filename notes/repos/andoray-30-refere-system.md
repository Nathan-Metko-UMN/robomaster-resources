# Refere-System: DIY referee-style power monitor firmware (STM32F103RC), by Andoray-30

<!-- source: https://github.com/Andoray-30/Refere-System -->
<!-- section: electrical/power -->
<!-- about: STM32F103RC firmware that measures voltage, current and power with an INA240A1, reports over UART, and opens a relay above 60 W. -->

Firmware for a small board that measures a robot's voltage, current and power, sends the values over UART, and opens a relay when power exceeds 60 W. It also reads the STM32's internal temperature sensor. It is a first release by GitHub user Andoray-30; no team, season or specific robot type is named.

[Repository](https://github.com/Andoray-30/Refere-System) · C · license: not stated · last change 2025-12-21

## What you need

- STM32F103RCT6 board (72 MHz, 256 KB flash, 48 KB RAM)
- INA240A1PWR current sense amplifier, gain 20 V/V
- 10 mOhm shunt resistor
- 20 kOhm / 2 kOhm voltage divider
- Relay driven by a GPIO pin
- J-Link programmer (SWD)
- ARM GCC and `mingw32-make`
- Optional: STM32CubeMX and VS Code

## Build and run

1. Wire the divider output to PB0 (ADC1 IN8) and the INA240A1 output to PB1 (ADC1 IN9). Look up the relay and USART1 pins in `Referee_System.ioc`; the README does not list them.
2. Build from the repository root with `mingw32-make -j16`.
3. Flash over SWD with `JLink.exe -device STM32F103RC -if SWD -speed 4000 -CommanderScript flash.jlink`.
4. Or use the two VS Code tasks: `build task` compiles, `download jlink` compiles and flashes.
5. Power up. The firmware calibrates the ADC, starts DMA sampling, then computes voltage, current and power in the main loop.
6. Read the binary packets from USART1 at 115200 baud. Send `0xAA` to restore the relay output, `0x55` to query status, or `0x00` to force the output off.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Andoray-30/Refere-System/blob/main/README.md) | Circuit values, formulas, packet format, commands and build steps (Chinese) |
| `bsp/adc/` | ADC driver for voltage and current sampling |
| `bsp/usart/` | Serial protocol code |
| [`Core/`](https://github.com/Andoray-30/Refere-System/tree/main/Core) | STM32 HAL application code, headers in Inc and sources in Src |
| [`Referee_System.ioc`](https://github.com/Andoray-30/Refere-System/blob/main/Referee_System.ioc) | STM32CubeMX project with pin and peripheral setup |
| [`Makefile`](https://github.com/Andoray-30/Refere-System/blob/main/Makefile) | ARM GCC build |
| [`flash.jlink`](https://github.com/Andoray-30/Refere-System/blob/main/flash.jlink) | J-Link flashing script |
| [`STM32F103XX_FLASH.ld`](https://github.com/Andoray-30/Refere-System/blob/main/STM32F103XX_FLASH.ld) | Linker script |
| [`TestDemo/`](https://github.com/Andoray-30/Refere-System/tree/main/TestDemo) | Test example code |
| [`Drivers/`](https://github.com/Andoray-30/Refere-System/tree/main/Drivers) | CMSIS and STM32F1 HAL libraries |

## Good to know

- This is a homemade monitor, not DJI's referee system. The README describes no link to the official referee system or its protocol.
- The relay opens above 60 W, and recovery is allowed below 58 W (2 W hysteresis). To use another power limit, change these thresholds in the code.
- Packet: header `0xAA55`, version `0x01`, length byte, three 4-byte floats (voltage, current, power), tail `0x55AA`. The README says 15 bytes, but its listed fields add up to 18. Check the code in `bsp/usart/` before writing a parser.
- Voltage = ADC pin voltage x 11 (20k/2k divider). Current = INA240A1 output / (20 x 0.01 ohm). With a 3.3 V ADC supply, assumed here, full scale would be about 36 V and 16.5 A.
- Current is measured in one direction only, so regenerative current from motors is not captured.
- The startup file is `startup_stm32f103xb.s`, a name ST uses for parts with up to 128 KB flash, while the README names the 256 KB RCT6. Check the startup file and linker script against your chip.
- Not done yet, per the README: better data filtering, energy totals and an LCD interface. No accuracy or response time measurements are given.
- The README and top-level file list show no schematic or PCB files, so you must design the board yourself from the listed values.
- No license is stated for the author's own code; the README only refers to the terms of the ST HAL library. The repository was created and last changed on 2025-12-21.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
