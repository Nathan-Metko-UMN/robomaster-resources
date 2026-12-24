# SPI-Tutorial: four-wire SPI on DJI Board C with an ADXL375 accelerometer

<!-- source: https://github.com/WangHaoZhe/SPI-Tutorial -->
<!-- section: embedded/tutorials -->
<!-- about: Tutorial with C code for reading an ADXL375 accelerometer over four-wire SPI on DJI Board C, including CubeMX settings and an oscilloscope check. -->

A written tutorial with a C example that reads three-axis acceleration from an ADXL375 over SPI2 on the RoboMaster Development Board Type C. It covers timing, wiring, CubeMX settings, the driver and an oscilloscope check. By GitHub user WangHaoZhe; team not stated. It is a learning example, not robot firmware.

[Repository](https://github.com/WangHaoZhe/SPI-Tutorial) · C · license: not stated · last change 2023-01-04

## What you need

- RoboMaster Development Board Type C (STM32F407)
- ADXL375 three-axis accelerometer
- STM32CubeMX, to edit `RM_Frame_C.ioc` and generate code (version not stated)
- STM32 HAL library (version not stated)
- Optional: Rigol MSO5000 oscilloscope with four probes for the signal check
- ADXL375 datasheet, Board C user manual and Board C schematic, which the text cites by page

## Build and run

1. Wire sensor power and the four SPI2 lines to Board C. MOSI goes to the sensor's SDI and MISO goes to SDO.
2. Open `RM_Frame_C.ioc` in CubeMX and set PB12, PB13, PB14, PB15 and PI2 to Reset_State to clear the old pin setup.
3. Set SPI2 to Full-Duplex Master with Hardware NSS Signal on Disable.
4. Set Motorola format, 8 bits, MSB first, prescaler 64, CPOL High, CPHA 2 Edge, CRC off and NSS Software.
5. Assign PB13 to SPI2_SCK, PB14 to SPI2_MISO, PB15 to SPI2_MOSI, and PB12 to GPIO_Output for chip select. Generate the code.
6. Delete `main()` from the generated `Src\main.c` and `USART3_IRQHandler()` from `Src\stm32f4xx_it.c`.
7. Call `adxl_init()` to set the data format and measurement mode, then `adxl_Handle()` to read six bytes from register 0x32 and convert x, y and z to g.
8. To check the bus, trigger the oscilloscope on the falling edge of CS and turn on its SPI decoder: MSB first, 8-bit width, 1.5 V thresholds.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/WangHaoZhe/SPI-Tutorial/blob/main/README.md) | The full tutorial, in Chinese: SPI timing, wiring, CubeMX settings, driver walkthrough, oscilloscope test |
| [`Program/`](https://github.com/WangHaoZhe/SPI-Tutorial/tree/main/Program) | By its name, the example code; its contents were not listed |
| [`Document/`](https://github.com/WangHaoZhe/SPI-Tutorial/tree/main/Document) | By its name, supporting documents; its contents were not listed |
| [`res/`](https://github.com/WangHaoZhe/SPI-Tutorial/tree/main/res) | Probably the README images; its contents were not listed |

## Good to know

- Build and flash steps, toolchain and software versions are not given in the README.
- Bus conflict: the ADXL375 is in I2C mode while CS is high, so traffic for other devices on a shared bus can look like valid I2C to it. The author suggests a PMOS that passes MOSI only while CS is low.
- Chip select is a GPIO driven with HAL calls. The author says hardware NSS is buggy and handles only one device per SPI bus; software control lets several sensors share a bus.
- SPI1 on Board C is already used by the onboard BMI088 IMU, so the example uses SPI2.
- The sensor's maximum SPI clock is 5 MHz at 100 pF load. The author says a prescaler above 16 is enough on the STM32F407 and uses 64.
- Acceleration uses a fixed typical scale of 0.049 g per LSB. The README notes that the real factor varies by sensor and temperature, and it gives no calibration steps.
- The README's opening list pairs MOSI with SDO and MISO with SDI, which contradicts its wiring section. Follow the wiring section: MOSI to SDI, MISO to SDO.
- Initialization writes 0x0f to register 0x31 and 0x08 to 0x2d. Output data rate (register 0x2C), low-power mode and shock detection are left for the reader to configure.
- No license is stated. The last change was on 2023-01-04.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
