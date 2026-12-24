# DJI RoboMaster RFID Interaction Module FI02 user guide (v1.0, November 2018)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811837 -->
<!-- section: parts/referee-parts -->
<!-- about: DJI manual for the FI02 referee system RFID module: mounting, wiring, LED codes and specs, with a full English half. -->

DJI's short manual for the FI02 module, the chassis-mounted RFID card reader of the referee system. The file already has a full English half. It is dated 2018 and points to the 2019 referee manual, so check the current season's rules and referee manual before relying on it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/d415f43785264149bcdbba451859b4d41758944248657/RoboMaster%20%E5%9C%BA%E5%9C%B0%E4%BA%A4%E4%BA%92%E6%A8%A1%E5%9D%97%20FI02%202020%20%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811837) · 11 pages · 2019

## Key points

- No translation needed: pages 2-6 are in English and pages 7-10 repeat the same content in Chinese.
- The module reads and writes ISO15693 cards at 13.56 MHz. Rated detection range is 100 mm (±5%), measured in a lab, so test the real range once it is on the robot.
- Electrical load is small: 5 V at 100 mA. Weight is about 138 g. One 4-pin cable to the RFID port of the power management module carries both power and CAN.
- It does not work as a standalone reader. It needs the referee system's main control module and power management module.
- Mount it to the chassis with M3 screws. Keep metal and carbon fiber plate away from the face with the RoboMaster logo, and do not pinch the cable.
- Ground clearance: the English text says to mount it away from the ground, while the Chinese text asks for a suitable distance from the ground. Keep the 100 mm range in mind when choosing the height.
- Metal on either side of the card also cuts the range. This matters when building practice field props with cards in them.
- LED meanings: solid red or blue is normal, flashing red or blue means a valid card is detected, and solid white means a card was written.
- Fault signs: yellow, solid or flashing, means RF interference or an invalid card. No light after power-on means a supply problem or a damaged module.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Precautions, introduction and box contents (English) |
| 4 | Interfaces, dimensions and LED status meanings (English) |
| 5 | Mounting and connection (English) |
| 6 | Specifications (English) |
| 7-10 | Same content in Chinese |
| 11 | DJI contact details |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
