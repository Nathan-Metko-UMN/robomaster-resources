# Damiao DM-MC-Board02 (STM32H723) controller board manual V1.0, 2024

<!-- source: https://github.com/TGURM304/RM2025_Robot_Engineering -->
<!-- section: electrical/main-boards -->
<!-- about: Manual for Damiao's STM32H723 controller board with three CAN FD buses, two RS485 ports, a BMI088 IMU, switched XT30 outputs and a full pin map. -->

Vendor manual by Damiao, dated 2024-02-06, for its STM32H723VGT6 robot main controller. It covers specs, connector pinouts, schematic excerpts and a full pin map. This copy sits in the TGURM304 RoboMaster 2025 engineer robot repository.

[Chinese PDF](https://raw.githubusercontent.com/TGURM304/RM2025_Robot_Engineering/master/board_manual.pdf) · [Repo](https://github.com/TGURM304/RM2025_Robot_Engineering) · 17 pages

## Key points

- Core: STM32H723VGT6 (Cortex-M7, 550 MHz, 1 MB flash, 564 KB RAM) with a 24 MHz crystal. The board is 56 x 40 mm and weighs 19.5 g.
- Input is 12-24 V, with 6S batteries listed as supported. Reverse-polarity protection and soft start are built in.
- Two XT30 (2+2) ports carry power plus CAN1 or CAN2. Each is switched by a PMOS and rated 5 A continuous, so firmware must enable the output before a motor on it gets power.
- Three CAN FD buses run up to 5 Mbps: CAN1 on PD0/PD1, CAN2 on PB5/PB6, CAN3 on PD12/PD13 (RX/TX). The transceivers need 5 V, so CAN works only with USB or main power connected. The schematic shows a 120 ohm resistor on each bus.
- Two RS485 ports run up to 10 Mbps: USART2 (TX PD5, RX PD6, direction PD4) and USART3 (TX PD8, RX PD9, direction PB14).
- The external 5 V rail gives 2 A in total, shared by the four PWM outputs, one serial port and one CAN port. It is off until firmware enables it, so check this first if a servo is dead. PWM pins are PA0, PA2, PE9 and PE13.
- The manual contradicts itself on the SBUS receiver pin: the table on page 8 says PC2, but the schematics and pin map show UART5 RX on PD2. PC2 is the IMU's SPI2 MISO, so use PD2. Serial settings are 100000 baud, 8 data bits, even parity, 2 stop bits.
- The BMI088 IMU is on SPI2 (SCK PB13, MOSI PC1, MISO PC2, chip selects PC0 and PC3). A heating resistor driven from PB1 (TIM3 CH4) allows constant-temperature control using the IMU's own sensor.
- Battery voltage is read on PC4 (ADC1 channel 4) through a 100 k / 10 k divider, so multiply the pin voltage by about 11.
- Other pins: WS2812 LED data PA7 (SPI6 MOSI), passive buzzer PB15 (TIM12 CH2, about 4 kHz), user key PA15, SWD on PA13/PA14. Serial ports are USART1 (PA9/PA10), UART7 (PE8/PE7) and USART10 (PE3/PE2), TX first.
- Extras: 8 MB W25Q64JV flash, a connector for a 1.69 inch 240 x 280 LCD, and a 24-pin camera connector (OV5640 recommended; check pin order on others). A 24-pin expansion connector adds two UARTs, SPI3, I2C shared with the camera, CAN3 and both RS485 buses.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Safety notes and board overview |
| 4 | Specification table |
| 5 | Power tree and MCU |
| 6 | CAN pinout, MCU schematic with all pin assignments |
| 7 | CAN, RS485 and USB schematics |
| 8 | SBUS, PWM and first serial port |
| 9 | Other serial ports and SWD |
| 10 | LED, buzzer, keys and IMU |
| 11-12 | LCD connector; IMU and heater schematic (page 11) |
| 12-13 | QSPI flash and camera connector |
| 13-14 | 24-pin expansion connector |
| 14 | Battery voltage sensing |
| 14-15 | Switched XT30 outputs and external 5 V supply |
| 16 | System 5 V and 3.3 V supply schematics |
| 17 | Full board pin map |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
