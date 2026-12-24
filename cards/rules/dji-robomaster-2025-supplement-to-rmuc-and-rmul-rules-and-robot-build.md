# DJI RoboMaster 2025: supplement to RMUC and RMUL rules and robot build specs

<!-- source: https://github.com/SUT-DTS/DJI-database -->
<!-- section: rules/robot-spec -->
<!-- about: Official 2025 amendments to RMUC, RMUL and build specs: wireless charging limits, battery energy, chassis power, speed modules and engineer challenge field. -->

Official DJI organizer supplement that amends the V1.0.0 2025 RMUC rules, RMUL rules and robot build specs. Its main addition is wireless charging. It applies to the 2025 season only, so check the current manuals before designing to any number here.

[Chinese PDF](https://raw.githubusercontent.com/SUT-DTS/DJI-database/main/%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99/2025/RMUC/RoboMaster%202025%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E8%B6%85%E7%BA%A7%E5%AF%B9%E6%8A%97%E8%B5%9B%E5%8F%8A%E9%AB%98%E6%A0%A1%E8%81%94%E7%9B%9F%E8%B5%9B%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99%E5%8F%8A%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%88%B6%E4%BD%9C%E8%A7%84%E8%8C%83%E5%A2%9E%E8%A1%A5%E8%AF%B4%E6%98%8E.pdf) · [Repo](https://github.com/SUT-DTS/DJI-database) · 16 pages · DJI RoboMaster Organizing Committee · 2025

## Key points

- Wireless charging is new and allowed in RMUC only. Power transfer between transmitter and receiver is capped at 80 W, and the two sides must complete a protocol match before any energy is released.
- Transmitter limits: 100-148.5 kHz operating frequency, sensing distance of 30 mm or less, and under 10 W while idle. The energy exchange face may be at most 100 x 100 mm.
- Transmitters may sit only on the engineer or in the supply zone, at most one in each place; both can be used together. Receivers may go only on hero, infantry and sentry, one per robot.
- Engineer transmitter: the exchange face must point straight up, all other sides need electromagnetic shielding, and it must sit at least 50 mm inside the outer edge of the chassis. Above 160 W its power is cut for that round.
- Supply zone transmitter: 500 x 500 x 300 mm at most, installed during the three-minute setup period. It must use the organizer's 220 V outlet; drawing over 200 W cuts the supply for that round.
- The receiver may connect only to the power control board of the supercapacitor system, not to any other circuit. A diagram shows the required wiring and connectors, including XT30 and CAN.
- Maximum total battery energy becomes 300 Wh for hero, engineer, infantry, sentry and dart launcher, and 900 Wh for the drone.
- Chassis power now covers every actuator tied to horizontal motion, including motors that steer drive wheels or load springs and pneumatics. Power for special tasks, such as leg joint motors or step climbing, is excluded.
- Muzzle speed modules: the decorative blocks must stay on. Drawings give 17 mm and 42 mm barrel dimensions, with a suggested wall of at least 1 mm. Two mounting methods are described; the barrel must never shift and block the photo sensors.
- Onboard referee system parts may not be taken apart or modified, except as the build manual's own mounting methods allow (S102).
- The power management module port table is revised. The engineer's wireless transmitter runs from the Chassis port, while its chassis and gimbal both run from the Gimbal port.
- The RMUL engineer challenge gets drawings for its 5 x 5 m field. The exchange station has three separate slots: A has a fixed pose, B varies in y, z and one angle, and C varies in y, z and two angles.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | RMUC: wireless charging area in the supply zone, 160 W engineer limit, small power rune figure |
| 4 | RMUC: revised small resource island figure |
| 4-8 | RMUL engineer challenge: field drawings, exchange station and slot pose ranges |
| 8-9 | Chassis power definition and battery energy limits |
| 9-12 | Speed modules, barrel dimensions and two mounting methods |
| 12-14 | Wireless charging build rules S57-S73 and receiver wiring diagram |
| 15 | Power management module port table by robot |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
