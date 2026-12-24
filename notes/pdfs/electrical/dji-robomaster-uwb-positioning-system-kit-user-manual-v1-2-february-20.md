# DJI RoboMaster UWB Positioning System Kit: user manual V1.2 (February 2022)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811028 -->
<!-- section: electrical/sensors -->
<!-- about: DJI manual for the RoboMaster UWB positioning kit: station setup, tag mounting, CAN and USB data format, status lights and accuracy specs. -->

DJI's official manual for its ultra-wideband indoor positioning kit: 4 fixed base stations plus 2 tags that ride on robots. Covers setup, mounting, LED codes and the data output format. It dates from February 2022, so check current rules before relying on it in a match.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/879c58ed94b34cce922700035a6c1d4a1760866638713/RoboMaster_UWB%E5%9F%BA%E7%AB%99%E5%AE%9A%E4%BD%8D%E5%A5%97%E8%A3%85%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811028) · 12 pages · DJI RoboMaster (official) · 2022

## Key points

- Rated accuracy is ±10 cm in the open and ±30 cm with ordinary obstruction. Data comes out at 50 Hz with 80 ms delay, and effective range is 40 m.
- Flat (x, y) setup: spread 4 stations evenly around the area, 2 to 5 m high and at about equal height, with clear line of sight. Give them IDs 0 to 3 in the RoboMaster Assistant PC program.
- Measure each station's x, y, z to centimeter level with a laser rangefinder or tape, in a right-handed frame such as one starting at a room corner. Errors here directly limit tag accuracy.
- Height (z) output needs at least 4 stations with at least one at a different height. DJI calls 4 stations poor for this and recommends 6; the ±10 cm 3D figure assumes 6. Keep the tag between the lowest and highest station.
- One system takes up to 6 tags, each with its own ID from 0 to 5. ID limits mean only one system can run on a field.
- Tag CAN output: standard data frame, ID 0x259, 1 Mbit/s. The USB virtual serial port runs at 115200 baud, 8 data bits, 1 stop bit, no parity.
- Payload order: x and y (int16, cm), yaw (uint16, 0 to 36000 for 0 to 360 degrees, counterclockwise from magnetic south), six station distances (int16), a status word, then z (int16, cm).
- Status word: bits 0 to 3 flag ranging failure (0 to 2 ranges), ranging risk (3 ranges), magnetometer needing calibration, and self-test failure. Bits 14 and 15 give signal strength in four levels.
- Tag SYS light: green is normal (more than 3 stations seen), alternating red and green warns of large error (3 stations), solid red means no fix (fewer than 3). The ID light blinks ID+1 times per cycle.
- Mount the tag level, logo up, front matching the robot's front, at least 20 cm from motors, magnets and radios. The text asks for M3 screws 4 mm deep, but the drawing says M2.5, so check the holes first.
- Yaw is only usable after compass calibration: start it in RoboMaster Assistant, then turn the tag a full level circle at steady speed.
- Power the tag by CAN (5 to 12 V) or Micro-USB (5 V); stations use 5 V USB. Some power banks shut off at low current, so DJI advises against them. Position can be wrong directly below a station.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Kit contents |
| 3-4 | Station and tag parts, ports, CAN wire colors |
| 5-7 | Flat positioning setup, step by step |
| 7 | 3D positioning setup and station layouts |
| 8 | Dimensions, mounting holes, installation limits |
| 9 | Status light codes and troubleshooting |
| 10-11 | CAN and USB protocol, data frame, status bits |
| 11 | Compass calibration |
| 11-12 | RoboMaster Assistant functions and firmware updates |
| 12 | Specifications |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
