# Hardware wiring standard, Tiangong University (Triple i), 2026 season

<!-- source: https://bbs.robomaster.com/wiki/24969388/931709 -->
<!-- section: electrical/wiring -->
<!-- about: Short team wiring standard with wire gauges, XT connector rules, soldering steps, cable routing by robot section and referee system hookup. -->

An 11-page internal wiring standard from Tiangong University's RoboMaster team, dated November 2025. It covers wire and connector choice, soldering, routing on each part of the robot, and referee system hookup. For referee parts it defers to the official manuals of the current season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/6bb6435aee53452fa707ebe890e14aa91764219740723/%E7%A1%AC%E4%BB%B6%E5%B8%83%E7%BA%BF%E8%A7%84%E8%8C%83%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/wiki/24969388/931709) · 11 pages · Triple i, Tiangong University · 2026

## Key points

- Wire sizes (silicone wire): 22 AWG for CAN and other signal lines, 18 AWG for XT30 power leads, 14 AWG for XT60 power leads. XT60 is kept for high-current paths such as the battery.
- Connector rule: the female XT connector goes on the supply side and the male on the powered side.
- Soldering: slide heat shrink on first, extend or repair wires through a small adapter board with filed edges, trim and file off solder spikes, then check continuity and shorts with a multimeter.
- Mate the male and female XT connectors before soldering. Long heating can otherwise melt and deform the plastic housing.
- CAN wiring follows the DJI pin order by default. Any cable that must be reversed for another board gets a label. If a CAN connector housing comes off, cut and re-solder it instead of pushing it back on.
- Before routing: fix the main controller and power distribution board positions from the wiring topology, measure lengths, leave slack, and agree on paths with the other groups. Use spiral wrap on cables and tape over carbon fiber plate edges.
- Gimbal and shooter: use a slip ring adapter board if yaw has a slip ring. Secure friction wheel ESC wires away from the wheels, and keep wires away from the feeder wheel. With a bottom-feed design, check the feeder for stray zip ties after wiring.
- Referee system: put no other referee module between the main control module and the power management module. Split armor plates evenly over the two 6-pin ports, ideally as a loop, to share the current.
- Power rules: on robots with a chassis power limit, mechanisms that count toward it must not bypass the power management module. The referee system must be able to switch every device on its power output on and off.
- Mount the power management module on heat-resistant material with good cooling. Keep conductors out of the 145-degree zone above the positioning module, and high-current paths away from the top of the RFID module.
- Habits: check for a power short with a multimeter before powering up the whole robot, inspect wire insulation after every mechanical repair, tape the back of homemade power distribution boards, and look up the pin order in the datasheet before wiring DAMIAO motors.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Wire gauges, XT connectors, soldering steps, CAN pin order |
| 2 | Preparation before routing, general routing rules, chassis |
| 2-3 | Gimbal, slip ring and shooter wiring |
| 3-4 | Referee system: main control and power management modules |
| 5-6 | Light bar, armor, speed, RFID and video link modules |
| 7 | Positioning module and supercapacitor placement |
| 10 | Practical tips list |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
