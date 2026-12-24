# DJI RoboMaster Development Board Type A User Guide, V1.2 (April 2018)

<!-- source: https://bbs.robomaster.com/wiki/20204847/814345 -->
<!-- section: electrical/main-boards -->
<!-- about: DJI's 2018 trilingual quick guide to the STM32F427-based Type A controller board: ports, power rails, dimensions and limits. -->

DJI's short in-box guide for the RoboMaster Development Board Type A, an STM32F427 robot main controller. It is printed in English, Chinese and Japanese, so no translation is needed. It dates from 2018; check current rules and stock before designing around it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/065570548cef41f18e81b6f7af1299371760801966260/RoboMaster%20%E5%BC%80%E5%8F%91%E6%9D%BFA%E5%9E%8B%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/814345) · 21 pages · DJI RoboMaster (manufacturer) · 2018

## Key points

- English readers can use pages 3 to 8 directly. The Chinese and Japanese parts cover the same material, though the Chinese introduction also calls the board open source and mentions its onboard IMU.
- The main chip is an STM32F427IIH6. DJI lists the board as compatible with M3508 and M2006 gear motors, its UWB locating system, the Onboard SDK and the Manifold computer.
- Power input is through an XT30 connector, 26 V maximum, from a 4S to 6S LiPo. The 20 A continuous rating is a lab figure; the Chinese text gives the conditions as 25 °C with good ventilation.
- Power rails in the block diagram: 24 V output at up to 20 A, 12 V at 10 A, an adjustable 5 to 12 V rail at 5 A, 5 V at 2 A for the communication ports, 5 V at 500 mA, and 3.3 V at 3 A.
- The block diagram shows two separate 3.3 V, 250 mA regulators (LP5907), which appear to feed the IMU and the microcontroller. The input has reverse polarity protection and a soft start.
- Connections include CAN1 and CAN2, a separate SDK CAN2 port, several UARTs, a D-Bus receiver port, USB, SWD, a TF card slot, an OLED port, 18 GPIO pins and PWM ports. The block diagram shows 16 powered PWM channels.
- A DIP switch sets the adjustable output voltage, so check its position before plugging in servos or other 5 V devices.
- The board is 85 x 58 mm and weighs 48 g. The mounting drawing shows four 3.5 mm holes and gives 64 mm and 32 mm as its other dimensions. Operating range is 0 to 55 °C.
- Firmware can be loaded in DFU mode, but the steps are not here. DJI sends readers to the separate RoboMaster Development Boards User Manual on its website for wiring and usage details.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | English: disclaimer, handling warnings, introduction, box contents |
| 5 | English: numbered port overview |
| 6 | English: power block diagram and mounting dimensions |
| 7 | English: usage, DFU note, specifications |
| 8 | English: pin diagram |
| 9-14 | Chinese version |
| 15-20 | Japanese version |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
