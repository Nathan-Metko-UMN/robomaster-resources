# DJI Referee System Serial Port Protocol Appendix V1.6.2 (April 2024)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811363 -->
<!-- section: rules/referee-system -->
<!-- about: DJI's 2024 referee system serial protocol: frame format, command IDs, data fields, custom UI, sentry and radar commands, and CRC code. -->

DJI's official spec for serial data between the referee system and team robots, dated 2024-04-26 (2024 season). It predates the 2025 and 2026 seasons, so check IDs, lengths and bit fields against the current protocol before writing code.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/4076a3cab42e4718b304f5e8b114c9bf1764044421877/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E4%B8%B2%E5%8F%A3%E5%8D%8F%E8%AE%AE%E9%99%84%E5%BD%95%20V1.6.2%EF%BC%8820240426%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811363) · 51 pages · DJI RoboMaster (organizer) · 2024

## Key points

- Serial setup is 115200 baud, 8 data bits, 1 stop bit, no parity, no flow control. A frame is a 5-byte header (0xA5 start byte, 2-byte data length, sequence number, CRC8), a 2-byte command ID, the data, then a CRC16 over the whole frame.
- There are two links. The normal link runs through the User serial port of the power management module; the video link comes out of the serial port on the video transmitter module and carries custom controller and keyboard/mouse data.
- DJI quotes about 130 ms delay with under 1% packet loss in normal conditions, and about 200 ms with about 3% loss on a bad venue network. It says these figures are for reference only.
- For power and heat control, 0x0202 arrives at 50 Hz with chassis voltage, current, power, buffer energy and barrel heat. 0x0201 arrives at 10 Hz with HP, heat limit, cooling rate, chassis power limit and the on/off state of the 24 V outputs.
- 0x0206 is sent on damage and gives the cause (projectile hit, module offline, muzzle speed, heat, power or collision) plus the ID of the armor plate or speed module involved, if any. 0x0207 is sent per shot with fire rate and measured muzzle speed.
- Robot-to-robot messages use 0x0301 with sub-IDs 0x0200-0x02FF and at most 112 bytes of content. Receive caps per second are 3720 bytes for most robots and 5120 bytes for radar station and sentry.
- The text conflicts with itself. The 0x0301 rate cap is 30 Hz on pages 7 and 24 but 10 Hz on page 25. The command table gives 0x0303 as 15 bytes and 0x0307 as 103, but their field tables (pages 34-36) add up to 12 and 105. Check real frames.
- Custom operator UI is drawn through 0x0301: 1, 2, 5 or 7 shapes per message or a 30-byte text string, on layers 0-9. The screen is 1920x1080 with the origin at bottom left, and floats are sent as the value times 1000.
- Sentry decisions (0x0120) cover revival, buying projectiles and remote ammo or HP exchange. Counters may only go up, and remote requests go up by exactly 1. The server works from low bits to high and ignores the rest once one cannot be done.
- The radar station triggers double vulnerability by raising a counter in 0x0121 by 1, if it holds a chance (2 at most). A request made while one is active takes effect after the first ends.
- Minimap data: radar sends enemy positions in meters at up to 10 Hz (0x0305). Sentry or semi-automatic robots send a path in decimeters at up to 1 Hz (0x0307), as a start point plus 49 x/y increments.
- RFID buff point bits in 0x0209 only work during a match. Outside a match they read 0 even when a card is detected, so a 0 there does not mean the reader has failed.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Change log, V1.0 to V1.6.2 |
| 4-5 | Frame format, the two data links, delay and packet loss |
| 6-8 | Table of all command IDs with length, rate, sender and receiver |
| 8-13 | Match status, robot HP, field events, supply station, penalties |
| 13-18 | Dart, robot status, power and heat, position, buffs, damage, shots |
| 19-23 | Projectile allowance, RFID, dart commands, ground positions, radar and sentry info |
| 23-25 | Robot interaction data: header, sub-IDs, bandwidth limits |
| 25-30 | Drawing custom UI shapes and text |
| 31-33 | Sentry and radar decision commands |
| 34-37 | Minimap commands, radar points, sentry paths, custom messages |
| 38-39 | Video link: custom controller and keyboard/mouse data |
| 41-42 | Custom controller acting as keyboard and mouse on the operator client |
| 43-48 | CRC8 and CRC16 tables and C code |
| 49-50 | Robot, operator client and server ID numbers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
