# DJI RoboMaster Development Board Type B User Guide, V1.0 (April 2018)

<!-- source: https://bbs.robomaster.com/wiki/20204847/814345 -->
<!-- section: electrical/main-boards -->
<!-- about: DJI's 2018 leaflet for the STM32F105-based Development Board Type B, with ports, power limits, mounting size and pin diagrams, including an English section. -->

DJI's quick-start leaflet for the RoboMaster Development Board Type B, an STM32F105 board for sensors, motors and actuators. It has full English, Chinese and Japanese sections. It dates from 2018, so check that the board is still sold and suits current robots.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/4c947e611f654f0d8caa860a6e50c2261760801897603/RoboMaster%20%E5%BC%80%E5%8F%91%E6%9D%BFB%E5%9E%8B%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/814345) · 24 pages · DJI RoboMaster (official) · 2018

## Key points

- No translation needed: pages 3-9 are in English and cover the same material as the Chinese and Japanese parts.
- The main controller is an STM32F105R8T6. DJI positions the board as a companion to Development Board Type A for more complex robots.
- Interfaces: CAN1 and CAN2, UART, D-Bus, SWD, 4 PWM ports, 4 GPIO ports, an OLED port, a reset button and 2 user LEDs.
- It has four opto-isolated sensor ports with indicator lights, plus controllable power outputs that can switch loads such as solenoid valves.
- Electrical limits: 26 V maximum, 3S to 6S LiPo. The 20 A continuous rating is a lab figure given for reference only; the Chinese section specifies 25 C with good ventilation.
- The power diagram shows a reverse-polarity protector on the 24 V input, 24 V output up to 16 A, a TPS54540 supply for 5 V at 5 A, and an LP5907 regulator for 3.3 V at 250 mA.
- Mounting: the board is 60 x 46 mm and weighs 24 g. The drawing shows four 3.5 mm holes and 56 and 40 mm dimensions, apparently the hole spacing. Operating range is 0 to 55 C.
- The leaflet has no wiring steps or sample code. It sends readers to the separate RoboMaster Development Boards User Manual on the RoboMaster website and says to read that before connecting anything.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | English: disclaimer, warnings, introduction, box contents |
| 5 | English: numbered port overview |
| 6 | English: power block diagram and mounting dimensions |
| 7 | English: manual download link and specifications |
| 8-9 | Pin diagrams, front and rear |
| 10-16 | Chinese version |
| 17-23 | Japanese version |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
