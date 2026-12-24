# DJI RoboMaster Development Board User Manual V1.0 (Type A, Type B, OLED), April 2018

<!-- source: https://bbs.robomaster.com/wiki/20204847/814345 -->
<!-- section: electrical/main-boards -->
<!-- about: DJI's 2018 manual for the RoboMaster Type A and Type B controller boards and OLED module, with ports, ratings, schematics and pinouts. -->

DJI's official hardware manual for three 2018 boards: the Type A main controller, the smaller Type B sensor and actuator board, and the OLED display module. It covers ports, ratings and partial schematics. It is an old document, so check current rules and stock before designing around these boards.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/c08a953a794c452ea842674db68066a71760802029651/RoboMaster%E5%BC%80%E5%8F%91%E7%89%88%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8C.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/814345) · 35 pages · DJI RoboMaster (official) · 2018

## Key points

- Type A uses an STM32F427IIH6 with onboard IMU. It takes 4-6S LiPo, 26 V maximum and 20 A continuous input, weighs 48 g and measures 85 x 58 mm. The input has reverse-polarity, soft-start and overvoltage protection (trips at about 30 V, +/-2 V).
- Type B uses an STM32F105R8T6 and is meant to sit beside Type A for sensors and actuators such as solenoid valves. It takes 3-6S LiPo, 26 V maximum and 20 A continuous, weighs 24 g and measures 60 x 46 mm.
- Type A has four switched battery-voltage outputs on PH2-PH5: 10 A maximum each, 20 A total. Type B has four switched outputs on XH2.54 connectors, 2 A maximum each.
- The Type A 12 V output is rated for 10 A, with overcurrent protection at 22 A. Motors that accelerate or brake hard can trip it, so the manual says to start them gently.
- Type A has 16 PWM channels on a shared 5 A supply. A 3-bit DIP switch sets its voltage from about 5 V (all off, the default) to about 12.2 V (all on). Check it before plugging in servos.
- The Type A IMU is an MPU6500 gyro plus an IST8310 magnetometer (address 0x0E). Ten heater resistors driven from PB5 limit temperature drift: hold 15-20 C above the board's normal running temperature. Heating from 25 to 50 C takes about 1 s.
- Connector trap: on Type A, CAN2 port J3 and the USART3 port are wired for the DJI Onboard SDK, and their pin order differs from the other CAN2 and UART ports. UART ports accept only 3.3 V or 5 V levels.
- The DBUS receiver input is an inverted UART signal. A transistor on the board flips it before it reaches UART1 on Type A or UART4 on Type B. The baud rate is normally 100 kbps.
- Type B has four opto-isolated switch-sensor inputs for signals above 5 V, up to 2 A per connector. The manual conflicts on polarity: it says two are active high and two active low, then that the default is active low. Test each input first; 0 ohm resistors set the polarity.
- The OLED module is a 0.96 inch, 128 x 64 SPI screen with an SH1106G driver. Its five-way button uses one ADC pin; 12-bit readings are about 0 center, 848 left, 1731 right, 2458 up and 3280 down. C init code is included.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | Type A port layout and silkscreen labels |
| 7 | Type A power tree and ratings |
| 8-9 | Type A input protection, DBUS, SWD and UART |
| 10-12 | Type A LEDs, buttons, boot modes, USB, buzzer, 5 V output |
| 13-14 | Type A CAN2 ports, IMU and heater circuit |
| 15 | Type A TF card and 18 user I/O pins |
| 16 | Type A PWM outputs and voltage switch table |
| 17 | Type A OLED port and sync signal |
| 18-19 | Type A switched outputs, 12 V supply, Bluetooth port |
| 20-22 | Type B ports, power tree and ratings |
| 22-26 | Type B protection, DBUS, SWD, UART, boot, CAN and PWM |
| 27-28 | Type B OLED port, isolated sensor inputs, switched outputs |
| 29-30 | OLED module specs and button ADC values |
| 31 | OLED init code in C |
| 32-34 | Type A and Type B silkscreen and pinout drawings |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
