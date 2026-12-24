# RoboMaster Development Board Type C User Manual (DJI, v1.0, January 2020)

<!-- source: https://bbs.robomaster.com/wiki/20204847/809947 -->
<!-- section: electrical/main-boards -->
<!-- about: DJI's manual for the STM32F407 Type C board: connector pinouts, power limits, IMU heater, DFU flashing and the full pin table. -->

DJI's official 21-page manual for the Type C development board, an STM32F407 main controller with a built-in IMU. It covers connectors, wire order, power, partial schematics and a full pin table. This is v1.0 from January 2020, so check DJI's site for later revisions.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/b7beb8e2bcee4f97a60955446c08fb0e1760799046394/RoboMaster%20%20%E5%BC%80%E5%8F%91%E6%9D%BF%20C%20%E5%9E%8B%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8C.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/809947) · 21 pages · DJI RoboMaster (official)

## Key points

- Basic limits: 8-28 V input, 0.01 A standby at 24 V, 38 g, 60 x 41 x 16.3 mm, 0-55 C. The XT30 input has reverse-polarity protection, soft start and an overvoltage cutoff above 28 V.
- UART label trap: the case marking UART1 is really STM32 UART6 (3-pin), and the marking UART2 is really STM32 UART1 (4-pin). Set up firmware by the STM32 number, not the label.
- The 3-pin UART6 has the same pin order as the referee system power management module, so the cable between them must swap TX and RX. UART pins accept 3.3 V or 5 V levels only; RS485 or RS232 needs an external converter.
- Two separate 5 V rails: one gives up to 5 A total for the 7 PWM ports, the other gives 1 A for onboard parts. USB feeds only the 1 A rail, so servos on the PWM ports do not run from USB power.
- CAN1 is the 2-pin connector and CAN2 the 4-pin one, which also carries 5 V and GND. Both run up to 1 Mbps. CAN1 uses PD0 (RX) and PD1 (TX); CAN2 uses PB5 (RX) and PB6 (TX).
- The BMI088 six-axis IMU is on SPI at up to 10 MHz, with shock-damped mounting. A 0.58 W heater driven by TIM10_CH1 (PF6) limits thermal drift; DJI suggests holding it 15-20 C above the board's normal running temperature.
- The IST8310 magnetometer is on I2C3 (PA8 clock, PC9 data) at up to 400 kHz, default address 0x0E.
- The DBUS remote receiver input goes through an inverter to UART3 RX (PC11), usually at 100 kbps. It shares one 24-pin connector block with the PWM outputs.
- PWM outputs: TIM1 channels 1-4 on PE9, PE11, PE13, PE14, and TIM8 channels 1-3 on PC6, PI6, PI7.
- Flash over SWD with a J-Link or ST-Link, or over USB in DFU mode: jumper BOOT0 high and BOOT1 low, connect USB, press reset, convert the BIN to a DFU file, then load it with DfuSe Demo.
- The 8-pin I2C2/SPI2 header supplies 3.3 V by default. For a 5 V device you must solder on R210 and remove R209.
- Other I/O: RGB LED on PH10 blue, PH11 green, PH12 red (high turns it on); user key PA0 (low when pressed); switched 5 V laser port PC8; buzzer PD14 (rated 4000 Hz); input voltage sensing PF10.

## Where to look

| Pages | Topic |
|---|---|
| 5 | Labeled connector overview |
| 5-6 | Cable wire order and colors: XT30, SWD, CAN |
| 6-7 | Dimensions, mounting holes, stacking on the ESC center board |
| 7-8 | Power block diagram, 5 V rails, input protection |
| 8-9 | RGB LED and 5 V laser port |
| 9-10 | BOOT jumper settings, USB, DFU flashing steps |
| 11 | SWD port and buttons |
| 12-13 | I2C/SPI header, UART pin order and label warning |
| 13-14 | CAN connectors and pin order |
| 14-15 | PWM and DBUS connector |
| 16-17 | Camera connector, buzzer, voltage sensing |
| 17-18 | BMI088 IMU, heater circuit, IST8310 magnetometer |
| 19 | Firmware download link and specifications |
| 19-20 | Full signal-to-STM32-pin table |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
