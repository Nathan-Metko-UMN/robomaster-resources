# DJI RoboMaster Development Board Type C: Quick Start Guide v1.0 (2019)

<!-- source: https://bbs.robomaster.com/wiki/20204847/809947 -->
<!-- section: electrical/main-boards -->
<!-- about: Official DJI leaflet for the Type C controller board, with port list, mounting dimensions and electrical limits; includes an English section. -->

DJI's printed leaflet for the STM32-based Type C controller board, v1.0 dated November 2019. It already contains a full English section (pages 2-6), next to Chinese and Japanese. It covers ports, mounting size and electrical limits, not programming.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/6b52f637bc4a403b8a5d3b60df114d371760799314718/RoboMaster%20%20%E5%BC%80%E5%8F%91%E6%9D%BF%20C%20%E5%9E%8B%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/809947) · 14 pages · DJI RoboMaster

## Key points

- Input range is 8 to 28 V, with reverse-polarity and overvoltage protection. The board draws about 0.01 A at 24 V; the Chinese text calls this standby current, so do not use it as a full-load figure.
- The board measures 60 x 41 x 16 mm and weighs 38 g. Rated operating temperature is 0 to 55 °C.
- The mounting drawing gives 60.00 and 36.00 mm dimensions, plus four features each marked 2.50 and 5.00 mm. Check the drawing itself before cutting a plate.
- It can stack on the RoboMaster ESC Center Board 2 to add ports. The drawing calls for four M2.5-6 screws and four M2.5-20 copper standoffs, which you must buy separately.
- Ports include CAN1, CAN2, a 3-pin and a 4-pin UART, PWM, DBUS, configurable I/O, Micro USB, SWD, 5 V, 24 V input and output, and an 18-pin digital camera FPC. There is also a user LED, a user button and a reset button.
- Firmware loads over SWD or DFU, and there is a BOOT configuration port. The steps are not here: the leaflet sends you to the separate Type C user manual on the RoboMaster site.
- The box includes 2-pin, 4-pin, SWD and power cables. DJI warns that wrong cabling can badly damage the board, and says to keep the silicone case on so debris cannot get in and cause a short.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | English: box contents, disclaimer, warnings, introduction |
| 4 | English: numbered port diagram |
| 5 | English: mounting dimensions, ESC Center Board 2 stacking |
| 6 | English: firmware update modes and specifications |
| 6-9 | Chinese version |
| 10-13 | Japanese version |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
