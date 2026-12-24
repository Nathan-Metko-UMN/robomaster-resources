# Power_Meter: STM32C011 + INA228 power meter firmware, JinGang (Hebei Normal University)

<!-- source: https://github.com/JinGangRobo/Power_Meter -->
<!-- section: electrical/debug-tools -->
<!-- about: STM32C011 and INA228 power meter firmware with an OLED menu, 500 Hz binary serial output and a 50 Hz ESC test output; no PCB files. -->

Firmware for a standalone power meter from team JinGang, not tied to one robot. It reads voltage, current and power from an INA228, shows live and peak values on an OLED, streams data over two UARTs, and can drive an ESC with a 50 Hz PWM ramp. The README reports a clean build but gives no accuracy tests, and no schematic or PCB is included.

[Repository](https://github.com/JinGangRobo/Power_Meter) · C · JINGANG (Hebei Normal University) · license: not stated · last change 2026-10-08

## What you need

- STM32C011F6P6 (Cortex-M0+, 48 MHz, 32 KB flash, 6 KB RAM, TSSOP20)
- INA228 at I2C address 0x40 (A0 to GND) with a 1 mOhm shunt
- SSD1306 128x64 I2C OLED at address 0x3C
- Two buttons to ground (PA6, PA7) and two active-low LEDs (PA4, PA5)
- Optional ESC that accepts 50 Hz servo-style PWM, on PA8
- 115200 8N1 serial adapter for USART1 (PA0/PA1) or USART2 (PA2/PA3)
- Keil MDK 5 with ARMCLANG V6.23
- Keil device pack Keil.STM32C0xx_DFP 2.3.0
- STM32CubeMX, only to change the peripheral setup

## Build and run

1. Wire the INA228 and OLED to the shared I2C1 bus: PB6 is SCL, PB7 is SDA. Check the USART2 wiring, because the firmware swaps its TX and RX pins to correct the authors' board.
2. Set the shunt value, current and voltage thresholds, ESC pulse limits and I2C addresses in `User/Inc/public_config.h`.
3. Open `MDK-ARM/TEST_power_meter_3.uvprojx` in Keil and build. From the command line: `UV4.exe -b TEST_power_meter_3.uvprojx -j0 -o build.log` (exit code 0 is success, 1 warnings, 2 errors). Close the Keil GUI first.
4. Flash `MDK-ARM/TEST_power_meter_3/TEST_power_meter_3.hex`. Keep the `.uvoptx` file, since it stores the `STM32C0x_32.FLM` flash algorithm setting.
5. Power up with no load. The firmware takes the current at about 1 second after boot as zero. Send `C` on either UART to repeat the zero calibration.
6. Navigate the screen: short press PA6 for next, hold PA6 for 1 second to enter, short press PA7 to go back.
7. Read text at 10 Hz on USART2, or parse the 500 Hz binary frames on USART1.
8. To run an ESC, send `S` to start and `X` to stop, or use the PWM page. Output ramps from 1000 to 1300 us in 0.6 s and then holds.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/JinGangRobo/Power_Meter/blob/main/README.md) | Full documentation in Chinese: pins, frame format, parameters, limits |
| [`User/Inc/public_config.h`](https://github.com/JinGangRobo/Power_Meter/blob/main/User/Inc/public_config.h) | All user settings: shunt, thresholds, filter depth, ESC pulses, upload rates |
| [`User/Src/app.c`](https://github.com/JinGangRobo/Power_Meter/blob/main/User/Src/app.c) | I2C bus arbitration, serial output, binary frames, task scheduling |
| [`User/Src/ina228.c`](https://github.com/JinGangRobo/Power_Meter/blob/main/User/Src/ina228.c) | INA228 driver: interrupt reads, decoding, moving average, zero calibration |
| [`User/Src/esc.c`](https://github.com/JinGangRobo/Power_Meter/blob/main/User/Src/esc.c) | 50 Hz ESC output: ramp, hold and fault shutdown |
| [`User/Src/kk_pm_ui.c`](https://github.com/JinGangRobo/Power_Meter/blob/main/User/Src/kk_pm_ui.c) | Screen pages, menu and two-button input |
| [`User/ThirdParty/KK_OLED/driver/kk_oled_driver.c`](https://github.com/JinGangRobo/Power_Meter/blob/main/User/ThirdParty/KK_OLED/driver/kk_oled_driver.c) | Display hardware layer; edit this for another screen or bus |
| [`User/ThirdParty/`](https://github.com/JinGangRobo/Power_Meter/tree/main/User/ThirdParty) | Project copies of the KK_OLED graphics and KK_UI menu libraries |
| [`Core/Src/`](https://github.com/JinGangRobo/Power_Meter/tree/main/Core/Src) | CubeMX-generated startup and peripheral setup |
| [`MDK-ARM/`](https://github.com/JinGangRobo/Power_Meter/tree/main/MDK-ARM) | Keil project folder |
| [`TEST_power_meter_3.ioc`](https://github.com/JinGangRobo/Power_Meter/blob/main/TEST_power_meter_3.ioc) | CubeMX pin and peripheral configuration |

## Good to know

- USART1 frame, 12 bytes, little-endian: `AA 55 46`, voltage uint16 mV, current int16 mA, power uint16 0.01 W, peak power uint16 0.01 W, then the low 8 bits of the sum of the first 11 bytes. It uses about 52% of the 115200 baud link.
- Frame fields saturate at 65.535 V, about +/-32.77 A and 655.35 W. Power comes from the INA228 POWER register, corrected only for the zero-current offset.
- Above 25 A or on INA228 communication failure, the ESC output ramps down at twice the normal step and shuts off. Above 40 V only an LED warning is described. This is not a hardware cutoff, and there is no watchdog.
- Flash is nearly full: the README gives about 220 to 248 bytes free of 32 KB, even with -Os, link-time optimization and MicroLIB. Adding features means removing something or using a larger chip.
- The INA228 and OLED share one I2C bus, and screen writes block, so large redraws can delay sampling. If a device holds the bus low, a power cycle is needed.
- Regenerating code from the `.ioc` restores the unused DMA setup that was removed to save flash. Delete both DMA requests in CubeMX first, then recheck the baud rate, Keil file list, -Os and flash algorithm.
- The README contradicts itself in places. Its last section says KK_UI is not compiled, while the main sections say it is the only display path. DMA is also described both as configured and as removed.
- No schematic, PCB files or parts list are mentioned, so you must design or wire your own board from the pin table. No accuracy or calibration measurements against a reference meter are given.
- No license is stated for the repository. The KK_OLED and KK_UI copies and the font are third-party items; the README points to `User/Inc/kk_pm_font.h` for the font license note.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
