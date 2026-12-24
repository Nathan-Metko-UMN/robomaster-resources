# DJI RoboMaster Referee System Serial Protocol Appendix V1.3 (December 31, 2021)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811363 -->
<!-- section: rules/referee-system -->
<!-- about: DJI's official referee system serial protocol V1.3 from December 2021: frame format, command IDs, custom UI drawing, robot-to-robot data and CRC code. -->

DJI's official serial protocol for reading referee system data and sending custom UI, robot-to-robot and controller data. V1.3 dates from 2021-12-31. It is old: later seasons changed commands, fields and rules, so use the current protocol for new code and this one for reading 2021-2022 firmware.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/abb289f80e8240fb902cc02c862d10281764044306250/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E4%B8%B2%E5%8F%A3%E5%8D%8F%E8%AE%AE%E9%99%84%E5%BD%95%20V1.3%EF%BC%8820211231%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811363) · 34 pages · DJI RoboMaster (official) · 2022

## Key points

- Serial settings are 115200 baud, 8 data bits, 1 stop bit, no parity and no flow control.
- Each frame has a 5-byte header (start byte 0xA5, 2-byte data length, sequence number, CRC8), a 2-byte command ID, the data, then a CRC16 over the whole frame. Overhead is 9 bytes.
- For power and heat control, 0x0202 arrives at 50 Hz with chassis voltage (mV), current (mA), power (W), buffer energy (J) and heat for each barrel. The buffer rises to 250 J after a ramp jump.
- 0x0201 arrives at 10 Hz with robot ID, level, HP, chassis power limit, and the cooling rate, heat limit and speed limit of each barrel. It also shows whether the gimbal, chassis and shooter 24 V outputs are on.
- Shooting feedback: 0x0207 comes after each shot with projectile type, shooter ID, fire rate (Hz) and muzzle speed (m/s). 0x0206 reports damage with its cause and the armor plate hit.
- Robot-to-robot data uses 0x0301 with content IDs 0x0200-0x02FF, which teams define themselves. Packets are at most 128 bytes, leaving 113 for content. Sender and receiver IDs must be valid, and enemy robots cannot be addressed.
- Custom operator UI also uses 0x0301: draw 1, 2, 5 or 7 shapes or a 30-character string per packet, 15 bytes per shape, on layers 0-9. A robot can only draw on its own operator's client. Suggested font size to line width is 10:1.
- The text conflicts on the 0x0301 rate: the command table and content ID note say 10 Hz, while section 4 says up to 30 Hz each way within 5000 bytes of total bandwidth. Plan for 10 Hz unless you have tested more.
- Custom controller data (0x0302) carries up to 30 bytes at up to 30 Hz. Keyboard and mouse data (0x0304) comes at 30 Hz from the video link module's UART, not the main referee port.
- Radar stations send target ID and x, y in meters with 0x0305, at most 10 Hz, and all friendly operators see it on the minimap. Points outside the map are not shown.
- Do not paste the structs blindly. The document has typos such as a "uint16_6" type and spaces inside field names, and it reuses the name ext_robot_command_t for different structs.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Change log, V1.0 to V1.3 |
| 4-5 | Serial settings, frame format, command ID list with rates |
| 6-8 | Match status, result and robot HP |
| 8-9 | AI Challenge zones and lurk mode |
| 9-12 | Field events, supply station, warnings, dart countdown |
| 12-14 | Robot status, limits, power and barrel heat |
| 14-18 | Position, buffs, damage, shots, ammo, RFID, dart commands |
| 18-20 | Robot-to-robot data, robot and client IDs |
| 20-26 | Custom UI: delete, shapes, colors, text |
| 26 | Custom controller data |
| 26-27 | Minimap data, sent and received |
| 27-29 | Keyboard and mouse data over the video link, UART wiring |
| 30-33 | CRC8 and CRC16 tables and C code |
| 34 | Leftover struct with a different robot ID list |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
