# STM32H723 main controller board user manual (Critical HIT, HIT Shenzhen)

<!-- source: https://bbs.robomaster.com/article/1659023 -->
<!-- section: electrical/main-boards -->
<!-- about: User manual for a compact STM32H723 controller board with 3 FDCAN, 5 UART, Ethernet and a BMI088 IMU, including wiring and pin tables. -->

An 8-page user manual for a small STM32H723VGH6 main controller made by Critical HIT of HIT Shenzhen. The manual is dated 12 March 2025 and was shared with the team's RM2026 H7 board open-source release in March 2026. It covers ports, connector wiring, power and pin assignments.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/65ab92a2044447d28fe8935024b40b011772788920975/%E6%96%B0H723BGA%E4%B8%BB%E6%8E%A7%E6%9D%BF%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/article/1659023) · 8 pages · Critical HIT (Nangong Xiaoying), Harbin Institute of Technology, Shenzhen · 2026

## Key points

- The board is 41 x 60 mm with M2.5 threaded holes on a 36 x 36 mm pattern. The holes match the DJI C board, and a RoboMaster center board can be mounted directly on top.
- Ports: 3 FDCAN, 5 UART (one is a 3-pin port for the referee system), 2 PWM, DBUS, Ethernet, USB and SWD. A BMI088 IMU, RGB LED, buzzer and user button are also on board.
- Input is listed as 9-27 V, but the protection section says the step-down converter will not start below 11 V. Plan on at least 11 V. Overvoltage protection cuts off above 28 V, and there is a soft start.
- Power chain: an MP9943 makes 5 V, then two TLV62569A converters make 3.3 V and 1.38 V. There is only one 5 V rail, so USB-C power alone runs every function on the board.
- The 1.38 V rail feeds the H7 core directly to cut chip heating. You must select external supply in the RCC menu of STM32CubeMX.
- The DBUS receiver port goes straight to UART3 RX (PD9) with no inverter circuit. Turn on the chip's hardware signal inversion or the remote will not work.
- Each FDCAN bus has both a 2-pin and a 4-pin GH1.25 connector; the 4-pin one also carries 5 V. TX/RX pins: CAN1 PD1/PD0, CAN2 PB6/PB5, CAN3 PD13/PD12.
- The two PWM outputs (TIM1 CH1 on PE9, CH2 on PE11) have no 5 V on the connector by default. Bridge the reserved solder pad if the device needs power.
- The BMI088 is on SPI3, and its heater is driven by TIM16 CH1 on PB8. That heater pin appears in the IMU section but is missing from the pin table at the end.
- Ethernet uses a LAN8742A chip over RMII. Input voltage is read on PA0 through a 200k/22k divider with a clamp diode, and the external crystal is 25 MHz.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Feature summary and numbered list of connectors |
| 4 | Board size, mounting holes, power chain, input protection, LED, button, buzzer |
| 5-6 | Connector wiring order and pins for USB, SWD, UART, FDCAN, DBUS, Ethernet, PWM |
| 7 | Voltage sensing, IMU pins and heater, crystal |
| 7-8 | Full pin assignment table, useful for STM32CubeMX setup |

*Short notes in our own words, written and checked by AI. The original is under CC BY-NC-ND 4.0, which does not allow sharing changed versions, so these are notes instead of a full translation.*
