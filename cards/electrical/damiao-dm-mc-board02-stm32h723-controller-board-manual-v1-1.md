# Damiao DM-MC-Board02 (STM32H723) controller board manual, V1.1

<!-- source: https://github.com/yssickjgd/damiao_mc02_bsp -->
<!-- section: electrical/main-boards -->
<!-- about: Vendor manual for Damiao's STM32H723 robot controller board, with specs, power limits and connector pinouts. -->

User manual V1.1 (23 July 2025) by the motor maker Damiao for its DM-MC-Board02 robot main controller, found in a third-party GitHub board support repo for the DM-MC02-H7. It is a vendor hardware reference, not a team report, and is not tied to a season.

[Chinese PDF](https://raw.githubusercontent.com/yssickjgd/damiao_mc02_bsp/main/ref/dmmc02_%E4%B8%BB%E6%96%87%E6%A1%A3.pdf) · [Repo](https://github.com/yssickjgd/damiao_mc02_bsp) · 17 pages · 2025

## Key points

- The MCU is an STM32H723VGT6: Cortex-M7 at 550 MHz with FPU and DSP, 1 MB flash and 564 KB RAM. The board is 56 x 40 mm and weighs 19.5 g.
- Input is 12-24 V, with 6S battery packs listed as supported. Reverse-polarity protection and a soft-start circuit sit ahead of the system supply.
- Two XT30 (2+2) motor ports are switched by PMOS, each on its own control pin and rated for 5 A continuous. Firmware can therefore cut motor power per port.
- The external 5 V rail gives 2 A continuous, shared by the 4 PWM outputs, one UART and one CAN port. It is off until firmware enables it, so check this first if a servo or sensor looks dead.
- There are three CAN FD ports at up to 5 Mbps and two RS485 ports at up to 10 Mbps. The CAN transceivers run on 5 V, so CAN needs USB or main power connected.
- The remote receiver port (SBUS) is on PC02 with the signal inversion SBUS needs. Serial settings are 100000 baud, 8 data bits, even parity, 2 stop bits.
- Serial pins: USART1 on PA09/PA10, UART7 on PE08/PE07 and UART10 on PE03/PE02 (TX/RX). The manual's text says two user UARTs, but its spec table and pin tables show three.
- The onboard BMI088 IMU connects over SPI. A heating resistor on the board and the IMU's own temperature sensor let firmware hold it at constant temperature.
- The 24-pin expansion connector carries input power, 5 V, 3.3 V, SPI3, I2C, UART8, UART9, CAN3 and both RS485 pairs. Its I2C pins (PB08/PB09) are shared with the camera port.
- Extras: 8 MB QSPI flash (W25Q64JV), a connector for a 1.69 inch 240 x 280 LCD, a camera port suggested for the OV5640, a WS2812 LED driven from SPI, a buzzer, and input voltage sensing.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Spec table: power, size, weight, interface counts |
| 5 | Power tree and MCU summary |
| 6-7 | CAN, RS485 and USB ports |
| 8-9 | SBUS, PWM, UART and SWD pinouts |
| 10 | LED, buzzer, buttons and BMI088 IMU |
| 11-12 | LCD connector pinout and QSPI flash |
| 12-13 | Camera (DCMI) connector pinout |
| 13-14 | 24-pin expansion connector pinout |
| 14-15 | Voltage sensing, switched motor power ports and 5 V output port |
| 17 | Appendix: pin configuration diagram |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
