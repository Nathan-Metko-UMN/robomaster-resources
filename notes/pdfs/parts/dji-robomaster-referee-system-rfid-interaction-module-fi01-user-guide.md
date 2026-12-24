# DJI RoboMaster Referee System RFID Interaction Module FI01 User Guide (V1.0, Feb 2018)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811837 -->
<!-- section: parts/referee-parts -->
<!-- about: DJI guide to the FI01 RFID module: wiring, chassis mounting, metal clearance, LED status codes and basic specifications. -->

DJI's short user guide for the FI01, the chassis-mounted referee system module that reads and writes field IC cards. It is version 1.0 from February 2018, so check the current season's rules and referee system manual before relying on it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/ff145b8481a44b45ab42d6845c075ee81758944312877/RoboMaster%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E5%9C%BA%E5%9C%B0%E4%BA%A4%E4%BA%92%E6%A8%A1%E5%9D%97FI01%20%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811837) · 6 pages · DJI RoboMaster (official) · 2018

## Key points

- The module combines an IC card reader/writer, CAN communication and status lights. It works at 13.56 MHz with ISO 15693 cards and only functions together with the referee system main control module, not alone.
- Key ratings: 100 mm detection range (±5%), 5 V supply, 100 mA rated current, 138 g weight.
- Wiring: the included 4-pin cable runs from the module to the RFID port on the panel of the referee system main control module. The CAN port needs external 5 V power.
- Mounting: fix it to the chassis with M3 screws, do not pinch the cable, and leave a suitable gap to the ground. The guide gives no exact gap, so test the real range once installed.
- Keep metal away from the side with the RoboMaster logo and from both faces of the IC card. Metal there shortens the range or stops detection completely.
- Normal lights: solid red or blue means working, blinking red or blue means a valid card is detected, solid white means a card was written successfully.
- Fault lights: solid or blinking yellow means radio interference or an invalid card. No light after power-on means a supply fault or a damaged module.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Safety notes, metal clearance and introduction |
| 3 | Box contents, ports and dimensions, LED strips |
| 4 | LED status meanings and installation steps |
| 5 | Specifications |
| 6 | Official contact details |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
