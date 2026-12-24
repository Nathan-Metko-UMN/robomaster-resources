# Robot Wiring Standard, Triple i (Civil Aviation University of China), 2025-11

<!-- source: https://bbs.robomaster.com/wiki/24969388/997969 -->
<!-- section: electrical/wiring -->
<!-- about: Short team wiring standard with wire gauges, heat shrink sizes, XT plug color code, PCB current assumptions and C board connector types. -->

A 9-page internal wiring guide from the hardware group of Triple i, Civil Aviation University of China, dated 2025-11-27. It covers power wire, connector and PCB trace choices, plus signal connectors on the DJI C board and a DAMIAO H7 board.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7dcffe1aaea0442c9fdad4a4da2e8b951764226035127/%E8%B5%B0%E7%BA%BF%E8%A7%84%E8%8C%83.pdf) · [Forum post](https://bbs.robomaster.com/wiki/24969388/997969) · 9 pages · Triple i, Civil Aviation University of China · 2026

## Key points

- Power sizing starts from current: divide the device's power, or its power limit, by the 24 V battery voltage. Then pick connector, wire and PCB copper to match, so that no single part from battery to load is the weak link.
- Wire sizes: 22 AWG for CAN (1.2 mm outside diameter), 18 AWG for XT30 (2.02 mm) and 14 AWG for XT60 (3.32 mm). The PDF writes the last two as TX30 and TX60.
- Heat shrink (2:1): 1.5 mm for the 22 AWG CAN wire, 2.5 mm for 18 AWG, 4 mm for 14 AWG, and 12 mm to cover a 10 mm wide XT30 plug.
- XT30 plug colors show what each power output feeds: blue for shooter, green for gimbal, red for chassis, white for computer.
- Connectors are Amass XT series, mainly XT30 and XT60. Female is the supply side and male is the powered side. Choose vertical or horizontal board-mount parts by where the PCB sits, leaving room for the wire to bend.
- PCB copper is sized for continuous current at 25 °C ambient with a 30 °C rise. For a copper pour, the narrowest point on that layer counts as the trace width. Short current peaks are said to stress mainly the XT connectors.
- For high current, the guide suggests opening the solder mask and adding solder or a copper bar. It warns beginners not to attempt high-current designs because of the danger.
- Never exceed the maximum output currents set for the official motors and referee system. The authors say real motor current is usually well below the manual's maximum, so measure it or estimate it from the power limit.
- C board connectors: SWD uses MX1.25 mm 4-pin, UART uses GH1.25 mm 3-pin or 4-pin, CAN uses GH1.25 mm 2-pin (buy cables with both ends in the same direction), and DBUS uses a 3-pin servo-style Dupont lead.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Sizing by current, XT connectors |
| 2 | PCB trace width, wire gauge and heat shrink sizes |
| 3 | Plug color code, suppliers, wire selection for XT90 and XT120 |
| 4 | Current limits, start of signal wiring and C board SWD |
| 5-7 | C board connectors: SWD, UART, CAN, DBUS |
| 7-9 | DAMIAO H7 board: interface picture, schematic, linked PDF name |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
