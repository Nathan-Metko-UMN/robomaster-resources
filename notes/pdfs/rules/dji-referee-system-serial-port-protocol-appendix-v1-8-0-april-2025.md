# DJI Referee System Serial Port Protocol Appendix V1.8.0 (April 2025)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811363 -->
<!-- section: rules/referee-system -->
<!-- about: Official DJI spec of referee system serial data: frame format, all command IDs, custom UI drawing, sentry and radar station commands, and CRC code. -->

DJI's official spec for the serial data that robots exchange with the referee system, dated 2025-04-18, for the 2025 season. It covers frame format, every command ID, custom UI drawing and CRC code. Later seasons may change commands, so check for a newer version before coding.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/ac9ea0bb2550481fa6b9090fbe0597501764044473591/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E4%B8%B2%E5%8F%A3%E5%8D%8F%E8%AE%AE%E9%99%84%E5%BD%95%20V1.8.0%EF%BC%8820250418%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811363) · 52 pages · DJI RoboMaster (organizer) · 2025

## Key points

- Two serial links, both 8 data bits, 1 stop bit, no parity, no flow control. The normal link uses the User port of the power management module at 115200 baud; the video link uses the serial port of the video transmitter module at 921600 baud.
- Frame layout: 5-byte header (start byte 0xA5, 2-byte data length, 1-byte sequence, CRC8), 2-byte command ID, data, then a CRC16 over the whole frame. Appendix 1 has C code and lookup tables for both checks.
- Expect about 130 ms delay and under 1% packet loss normally, and about 200 ms and 3% loss when the arena network is poor.
- Main control inputs: 0x0201 (10 Hz) gives HP, barrel heat limit, cooling and chassis power limit; 0x0202 (10 Hz) gives buffer energy in joules and barrel heat; 0x0207 arrives after each shot with muzzle speed in m/s; 0x0208 (10 Hz) gives projectile allowance.
- Robot-to-robot and UI data share 0x0301: at most 30 Hz in total and 112 bytes of content per packet. Receive caps per second are 3720 bytes for hero, engineer, infantry, drone and dart, and 5120 bytes for radar station and sentry.
- Custom UI: one packet can draw 1, 2, 5 or 7 shapes, or one 30-character text, on layers 0-9. The screen is 1920x1080 with the origin at bottom left. Floats are sent as integers times 1000, and a font size to line width ratio of 10:1 is advised.
- Sentry decisions (0x0120) cover revival and buying ammo or HP. Purchase values may only increase, and remote requests only by 1 each time. The server handles fields from low bit to high and stops at the first one it cannot fulfil, such as when gold is short.
- Radar station: 0x020C reports which enemy robots are fully marked (progress 100 or more). 0x0121 triggers double vulnerability by raising a counter by 1; a request made while one is active queues after it.
- Map commands from the operator (0x0303) are sent 5 times at 100 ms spacing, then the latest one repeats at 1 Hz until the next command. Robot code must handle duplicates.
- Units differ between map messages: 0x0303 targets are in metres, radar station positions (0x0305) in centimetres, and sentry paths (0x0307) in decimetres, as a start point plus 49 increments.
- Custom controller: 0x0302 sends 30 bytes to the robot at up to 30 Hz over the video link. 0x0309, added in V1.7.0, returns 30 bytes at up to 10 Hz but is not available in RMUL. 0x0306 lets the controller imitate keyboard and mouse.
- V1.8.0 changed the serial baud rate and commands 0x0307 and 0x0204. V1.7.0 (2024-12-25) removed 0x0102 and 0x0205 and revised nine others, so older parsers need checking.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Revision history by command ID |
| 5-6 | Serial settings, frame format, link diagrams, delay |
| 7-9 | Table of all command IDs, sizes, rates and directions |
| 9-13 | Match status, robot HP, field events, penalties |
| 13-16 | Dart info, robot status, power and heat, position |
| 16-19 | Buffs, damage, shots, projectile allowance |
| 19-22 | RFID buff points, dart commands, ground robot positions |
| 22-24 | Radar station marking, sentry and radar station status |
| 24-31 | Robot interaction data and custom UI drawing |
| 31-33 | Sentry and radar station decision commands |
| 34-38 | Minimap commands, radar station data, paths, custom messages |
| 39-41 | Video link: custom controller, keyboard and mouse |
| 42-43 | Custom controller imitating keyboard and mouse |
| 44-49 | CRC8 and CRC16 example code |
| 50-51 | Robot and operator client ID numbers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
