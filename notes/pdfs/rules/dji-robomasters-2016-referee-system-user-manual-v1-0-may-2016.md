# DJI RoboMasters 2016 Referee System User Manual V1.0 (May 2016)

<!-- source: https://bbs.robomaster.com/article/2575 -->
<!-- section: rules/referee-system -->
<!-- about: Official 2016 DJI referee system manual with module dimensions, mounting rules, wiring ports, menu settings and firmware updates; now mainly of historical use. -->

DJI's official V1.0 manual for the 2016 referee system: module mounting, wiring, on-robot menu, testing and firmware updates. It is old: later seasons changed the hardware and rules, so treat it as history or as help with 2016-era modules, not as a current spec.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201605/23/114255bea7qfyff5rhb9va.attach/%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F.pdf) · [Forum post](https://bbs.robomaster.com/article/2575) · 22 pages · DJI (RoboMaster organizer) · 2016

## Key points

- The robot side has six parts: main control light column, armor modules, muzzle speed modules (17 mm and 42 mm), RFID field interaction module, camera video link and battery rack. When HP reaches zero the main control board cuts drive power.
- Armor mounting: brackets sit level on the chassis and join rigidly to the armor, chassis and light column. A 145° zone outside each plate must stay clear. Team-made protective armor may not be connected to the official modules, either rigidly or through a cushion.
- Hero and base armor must have its lowest edge 400-500 mm above the ground. The two large plates on top of the base must be level and coplanar with a gap of 1 cm or less.
- Armor modules are daisy-chained with 6-pin cables. The main panel's two armor ports are equivalent, so split the modules evenly between them to share the current.
- The speed module slides over the barrel. It computes average muzzle speed from the time between two photoelectric sensors at the muzzle, and fire rate from the interval between shots. Its U-shaped step fits a groove in the barrel and two M3×25 screws clamp it.
- The 13.56 MHz RFID reader detects field tags at about 80 mm (±5%). Mount it level, with its lowest edge no more than 80 mm above the ground and no metal covering its top or bottom face.
- Power comes from an RM_TB47 or RM_TB47D battery (4500 mAh) through an XT60 connector on the rack. The main panel has separate outputs for the chassis, other loads and a Mini PC, plus a USB port for referee data and a UART for match information.
- Video link channels follow robot ID: Red 1-5 use channels 1-5 and Blue 1-5 use 6-10. Transmitter and receiver IDs must match. The receiver is set from a PC over Mini USB, and the client PC needs its own HD capture card.
- The OLED menu can switch off HP deductions for power, muzzle speed and fire rate, or armor hits during testing. Changes are temporary unless you hold the confirm key to save them; saved settings survive a power cycle.
- Bench check: the system is ready about 2 s after power-on and the speed module laser flashes once. Hitting armor should flash the lights and shorten the HP bar; at zero HP the column and armor lights go out and the RFID light turns steady white.

## Where to look

| Pages | Topic |
|---|---|
| 5 | Parts list |
| 6-8 | System overview, light column and mounting dimensions |
| 9-12 | Armor module dimensions, mounting and wiring rules |
| 12-13 | 17 mm and 42 mm muzzle speed modules |
| 14 | RFID field interaction module |
| 15 | Camera video link transmitter |
| 16 | Battery rack and main panel port list |
| 17-18 | Software installation and video link channel IDs |
| 18-19 | OLED screen, buttons and debug options |
| 19-20 | Power-on test procedure |
| 20 | Firmware update tool |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
