# Code tour: RoboMaster Development Board Examples: seven STM32F427 peripheral demos (DJI, 2018)

<!-- source: https://github.com/RoboMaster/DevelopmentBoard-Examples -->
<!-- section: embedded/drivers -->
<!-- about: Seven small official STM32F427 demos: IMU, PWM, remote receiver, OLED, SD card, USB virtual serial port and UWB over CAN, each a separate Keil project. -->

Seven separate bare-metal demo projects for a RoboMaster board with an STM32F427IIHx: IMU, PWM, remote receiver, OLED, SD card, USB virtual serial port and UWB module. Each is its own STM32CubeMX and Keil project with one `main.c` loop. They are bench demos with no robot control, no RTOS and little error handling.

[Repository](https://github.com/RoboMaster/DevelopmentBoard-Examples) · DJI RoboMaster (official) · license: not stated · commit `ce2cc57` of 2021-04-22 · [README notes](../repos/robomaster-developmentboard-examples.md)

## How it runs

1. Start-up, same in every `Src/main.c`: `HAL_Init()`, `SystemClock_Config()`, the generated `MX_..._Init()` calls, `led_off()`, then an endless `while (1)` loop. The projects share no code; each folder has its own copy of the generated files.
2. `Imu/Src/main.c`: after `mpu_device_init()` and `init_quaternion()`, each loop calls `mpu_get_data()`, `imu_ahrs_update()` and `imu_attitude_update()`, then prints `imu.rol`, `imu.pit` and `imu.yaw` on USART6. The sensor is on SPI5.
3. `PWM/Src/main.c`: starts all 4 channels of TIM2, TIM4, TIM5 and TIM8 (16 outputs, 50 Hz). `PWM_SetDuty()` then sets TIM8 channels 1 to 4 to 10, 20, 30 and 40 %. The other 12 stay at the 50 % default from `PWM/Src/tim.c`.
4. `RemoteControl/Src/main.c`: `dbus_uart_init()` starts reception on USART1, which uses circular DMA (`RemoteControl/Src/usart.c`). The loop prints `rc.ch1` to `rc.ch4`, `rc.sw1` and `rc.sw2` on USART6, with a 50 ms delay per pass.
5. `RM_OLED/Src/main.c`: `oled_init()` resets and configures the display. Every 500 ms the loop draws `LOGO_BMP` into the `OLED_GRAM` buffer with `oled_LOGO()` and sends it over SPI1 with `oled_refresh_gram()` (`RM_OLED/BSP/oled.c`).
6. `SDCard/Src/main.c`: `MX_FATFS_Init()` links the SD driver to FatFs, `BSP_SD_Init()` starts the card in 4-bit mode, and `sd_test()` runs once. The loop then calls `error_detect(err)` every 500 ms. File access goes through `SDCard/Src/sd_diskio.c`.
7. `USB/Src/main.c`: `MX_USB_DEVICE_Init()` starts a USB CDC device (virtual serial port), then `HAL_UART_Receive_IT_IDLE()` starts USART6 DMA reception into `UART_RxBuffer` (2048 bytes). The loop only blinks the green LED.
8. `USB/Src/usart.c`: when the serial line goes idle, `HAL_UART_IDLE_IRQHandler()` stores the byte count in `RxXferCount`, restarts the DMA and calls `UART_RxCplCallback()`. Its comments say the aim is to pass UART data of any length to the PC.
9. `UWB/Src/main.c`: `can_filter_init()` runs for CAN1 and CAN2. Every 500 ms the loop prints `uwb_data.coor_x`, `uwb_data.corr_y`, `uwb_data.yaw` and `uwb_data.sig_level` on USART6. The CAN receive code is in `UWB/MDK-ARM/bsp/bsp_can.c` (not shown here).

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/RoboMaster/DevelopmentBoard-Examples/blob/ce2cc57325effa15b7f53c2b82119723ba4abd16/README.md) | Chinese list of the seven demos with links. The part shown has no build, wiring or flashing steps. |
| [`PWM/Src/main.c`](https://github.com/RoboMaster/DevelopmentBoard-Examples/blob/ce2cc57325effa15b7f53c2b82119723ba4abd16/PWM/Src/main.c) | Simplest demo, good first read. Holds `PWM_SetDuty()` and a comment list of timer channels and pins. |
| [`PWM/Inc/main.h`](https://github.com/RoboMaster/DevelopmentBoard-Examples/blob/ce2cc57325effa15b7f53c2b82119723ba4abd16/PWM/Inc/main.h) | `PWM_FREQUENCE` (50 Hz), `PWM_RESOLUTION` (10000), `PWM_DEFAULT_DUTY` (5000) and the timer clock constants. |
| [`RemoteControl/Src/usart.c`](https://github.com/RoboMaster/DevelopmentBoard-Examples/blob/ce2cc57325effa15b7f53c2b82119723ba4abd16/RemoteControl/Src/usart.c) | USART1 settings for the receiver (100000 baud, even parity, DMA2 Stream2) and USART6 for debug output. |
| [`RemoteControl/MDK-ARM/bsp/bsp_uart.c`](https://github.com/RoboMaster/DevelopmentBoard-Examples/blob/ce2cc57325effa15b7f53c2b82119723ba4abd16/RemoteControl/MDK-ARM/bsp/bsp_uart.c) | Hand-written receiver code behind `dbus_uart_init()` and `rc`. Listed in the tree, source not shown for this tour. |
| [`Imu/Src/main.c`](https://github.com/RoboMaster/DevelopmentBoard-Examples/blob/ce2cc57325effa15b7f53c2b82119723ba4abd16/Imu/Src/main.c) | IMU loop: read, update attitude, print roll, pitch and yaw. |
| [`Imu/MDK-ARM/bsp/bsp_imu.c`](https://github.com/RoboMaster/DevelopmentBoard-Examples/blob/ce2cc57325effa15b7f53c2b82119723ba4abd16/Imu/MDK-ARM/bsp/bsp_imu.c) | IMU driver and attitude code called by `main.c`. Register headers for several MPU chips and the IST8310 sit beside it. Source not shown for this tour. |
| [`RM_OLED/BSP/oled.c`](https://github.com/RoboMaster/DevelopmentBoard-Examples/blob/ce2cc57325effa15b7f53c2b82119723ba4abd16/RM_OLED/BSP/oled.c) | OLED driver: points, lines, characters, numbers, `oled_printf()` and the logo. Rectangles and circles are only a to-do comment. |
| [`RM_OLED/BSP/oledfont.h`](https://github.com/RoboMaster/DevelopmentBoard-Examples/blob/ce2cc57325effa15b7f53c2b82119723ba4abd16/RM_OLED/BSP/oledfont.h) | 6 x 12 pixel ASCII font `asc2_1206` and the 128 x 64 bitmap `LOGO_BMP`. |
| [`SDCard/Src/sd_diskio.c`](https://github.com/RoboMaster/DevelopmentBoard-Examples/blob/ce2cc57325effa15b7f53c2b82119723ba4abd16/SDCard/Src/sd_diskio.c) | FatFs disk driver: `SD_initialize`, `SD_read`, `SD_write`, `SD_ioctl`. It calls `SDCard/Src/bsp_driver_sd.c`. |
| [`SDCard/MDK-ARM/app/sd_card.c`](https://github.com/RoboMaster/DevelopmentBoard-Examples/blob/ce2cc57325effa15b7f53c2b82119723ba4abd16/SDCard/MDK-ARM/app/sd_card.c) | By its name and the calls in `main.c`, the SD test and error code (`sd_test()`, `error_detect()`). Source not shown for this tour. |
| [`USB/Src/usart.c`](https://github.com/RoboMaster/DevelopmentBoard-Examples/blob/ce2cc57325effa15b7f53c2b82119723ba4abd16/USB/Src/usart.c) | Hand-written idle-line DMA receive: `HAL_UART_Receive_IT_IDLE()` and `HAL_UART_IDLE_IRQHandler()`. |
| [`USB/Src/usbd_cdc_if.c`](https://github.com/RoboMaster/DevelopmentBoard-Examples/blob/ce2cc57325effa15b7f53c2b82119723ba4abd16/USB/Src/usbd_cdc_if.c) | USB CDC interface file, the usual place for virtual serial port send and receive code. Source not shown for this tour. |
| [`UWB/Src/can.c`](https://github.com/RoboMaster/DevelopmentBoard-Examples/blob/ce2cc57325effa15b7f53c2b82119723ba4abd16/UWB/Src/can.c) | CAN1 and CAN2 pins, bit timing and interrupts. |
| [`UWB/MDK-ARM/bsp/bsp_can.c`](https://github.com/RoboMaster/DevelopmentBoard-Examples/blob/ce2cc57325effa15b7f53c2b82119723ba4abd16/UWB/MDK-ARM/bsp/bsp_can.c) | CAN filter and UWB receive code. Look here for the UWB message ID and data layout. Source not shown for this tour. |
| [`Imu/Imu.ioc`](https://github.com/RoboMaster/DevelopmentBoard-Examples/blob/ce2cc57325effa15b7f53c2b82119723ba4abd16/Imu/Imu.ioc) | STM32CubeMX project for the IMU demo. Every demo folder has its own `.ioc` file for pins and clocks. |

## To run it on your robot

- Clock, `SystemClock_Config()` in each `Src/main.c`: `PLLM = 6`, `PLLN = 168`, `PLLP` = 2 gives the 168 MHz that `PWM/Inc/main.h` assumes only with a 12 MHz crystal. Change `PLLM` for another crystal. USB and SD use `PLLQ = 7` for 48 MHz.
- USART6, `Src/usart.c` in Imu, RemoteControl and USB: PG14 (TX) and PG9 (RX), 115200 baud, 8 data bits, no parity. It carries debug text, except in the USB demo. The LEDs are PE11 (red) and PF14 (green) in each `Inc/main.h`.
- IMU wiring, `Imu/Src/spi.c`: SPI5 on PF7 (SCK), PF8 (MISO) and PF9 (MOSI), clock divider 128. `Imu/Src/gpio.c` also drives PF6 high, probably the chip select. Check that in `bsp_imu.c`.
- PWM pins, `PWM/Src/tim.c`: TIM2 on PA0 to PA3, TIM4 on PD12 to PD15, TIM5 on PH10 to PH12 and PI0, TIM8 on PI5, PI6, PI7 and PI2. Frequency and resolution are in `PWM/Inc/main.h` and apply to all four timers.
- Remote receiver, `RemoteControl/Src/usart.c`: USART1 RX on PB7 with DMA2 Stream2, channel 4. On another UART, change the pins, DMA stream and interrupt together, and check the handle used in `bsp_uart.c`.
- OLED, `RM_OLED/Src/spi.c` and `RM_OLED/Inc/main.h`: SPI1 on PB3 (SCK), PB4 (MISO) and PA7 (MOSI), data/command on PB9, reset on PB10. `oled.c` uses `hspi1` directly. No chip select pin is driven.
- CAN, `UWB/Src/can.c`: CAN1 on PD0/PD1, CAN2 on PB12/PB13. Prescaler 3 with 9 + 4 time segments gives 1 Mbit/s from the 42 MHz APB1 clock. Recalculate if the clock changes.
- SD card, `SDCard/Src/sdio.c`: SDIO on PC8 to PC12 and PD2. Card detect is PE15 (`SD_EXTI_Pin` in `SDCard/Inc/main.h`), read by `sd_insert()` in `SDCard/Src/gpio.c`. `BSP_SD_IsDetected()` does not use it.

## Worth reusing

- `RM_OLED/BSP/oled.c`, `oled.h` and `oledfont.h`: small text and pixel driver for a 128 x 64 OLED. Needs `hspi1`, the `OLED_DC` and `OLED_RST` pin names, and the fixes listed under watch.
- `HAL_UART_Receive_IT_IDLE()` and `HAL_UART_IDLE_IRQHandler()` in `USB/Src/usart.c`: variable-length DMA receive. Needs RX DMA, `UART_RxCplCallback()`, and the second function in place of ST's UART handler.
- `PWM_SetDuty()` in `PWM/Src/main.c` with the constants in `PWM/Inc/main.h`: sets a duty above 0 and up to 1 on any of 4 channels. Needs timers with a period of `PWM_RESOLUTION - 1`.
- `RemoteControl/MDK-ARM/bsp/bsp_uart.c` and `.h`: remote receiver decoding into `rc_info_t`. Needs USART1 with DMA. Source not shown here, so read it before use.
- `SDCard/Src/sd_diskio.c` and `bsp_driver_sd.c`: ST's polling link between FatFs and SDIO. Needs the FatFs library and `hsd` from `sdio.c`.

## Watch out

- PWM demo: all 16 outputs start at 50 % duty at 50 Hz (10 ms pulse), then TIM8 is set to 2 to 8 ms. Change `PWM_DEFAULT_DUTY` and the `PWM_SetDuty()` calls before connecting servos or ESCs. A duty of 0 computes -1 for an unsigned register.
- `Imu/Src/main.c` and `RemoteControl/Src/main.c` test `count` but never increase it there, so the green LED may never blink. Also, `led_off()` writes the LED pins high in five demos but low in `SDCard` and `UWB`.
- The Imu, RemoteControl and UWB loops send the whole text buffer (299 or 199 bytes), not just the text. In the IMU demo this blocks for about 26 ms, so attitude updates run at only about 28 Hz.
- `oled.c` bugs: `oled_drawline()` draws one point for a sloped line given right to left. `oled_set_pos()` masks the low column with `0xf0`, not `0x0f`, so its 2-column offset is lost. `oled_printf()` rejects column 0, though its comment allows it.
- `RM_OLED/Src/main.c` uses `PLLM = 8`, the other demos use 6. With the same 12 MHz crystal the chip runs at 126 MHz, not 168 MHz. Do not copy this clock setup.
- SD card: `BSP_SD_IsDetected()` always reports a card, `main.c` ignores the result of `BSP_SD_Init()`, and `SD_read()` and `SD_write()` wait for the card with no time limit. `get_fattime()` returns 0, so files get no valid date.
- USB demo: DMA restarts on the same `UART_RxBuffer` before the callback runs, so new bytes can overwrite unsent data. A comment says UART errors are not handled. In all demos `_Error_Handler()` is a silent endless loop.
- No repository license is stated. ST's files in `SDCard` and `USB` limit use to ST chips; those in the other five demos carry BSD-style terms. `oled.c` is marked copyright DJI with no terms.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
