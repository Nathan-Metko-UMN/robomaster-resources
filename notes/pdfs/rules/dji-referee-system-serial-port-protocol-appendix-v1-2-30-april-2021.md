# DJI Referee System Serial Port Protocol Appendix V1.2 (30 April 2021)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811363 -->
<!-- section: rules/referee-system -->
<!-- about: DJI's 2021 referee system serial protocol V1.2, with packet format, command IDs, C structs, client drawing and CRC code; outdated for current seasons. -->

DJI's official 2021 specification of the serial data between the referee system and a robot's main controller: packet format, command list, C structs, client drawing and CRC code. It is old; later seasons changed the protocol, so use the current version for new firmware.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/34889770dc784a0eb18d289ab998cc9a1764044256885/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E4%B8%B2%E5%8F%A3%E5%8D%8F%E8%AE%AE%E9%99%84%E5%BD%95%20V1.2%EF%BC%8820210430%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811363) · 34 pages · DJI RoboMaster (official) · 2021

## Key points

- Serial settings: 115200 baud, 8 data bits, 1 stop bit, no parity, no hardware flow control.
- Each packet is a 5-byte header (start byte 0xA5, 2-byte data length, sequence number, CRC8), a 2-byte command ID, the data, and a 2-byte CRC16 over the whole packet.
- Data for control loops: 0x0202 sends chassis voltage, current, power, power buffer and barrel heat at 50 Hz. 0x0201 sends robot ID, level, HP, cooling, heat and speed limits, chassis power limit and power output states at 10 Hz.
- Event-driven packets: 0x0206 gives the armor plate hit and the cause of HP loss (hit, module offline, overspeed, overheat, over power, collision). 0x0207 gives projectile type, shooter, fire rate and muzzle speed after each shot.
- Robot-to-robot data uses 0x0301 with content IDs 0x0200 to 0x02FF, whose meaning each team defines. A packet is at most 128 bytes, leaving 113 for content. Sender and receiver IDs must be valid, and enemy robots cannot be addressed.
- The rate limits for 0x0301 conflict: the command table and the content ID table say 10 Hz, while the section 4 text says up to 30 Hz each way. The text also caps combined robot and custom controller traffic at 5000 bytes.
- Custom operator screen: each shape takes 15 bytes, and one packet can draw 1, 2, 5 or 7 shapes or a 30-character text. There are 10 layers (0-9). DJI suggests a font size to line width ratio of 10:1. A robot can only draw on its own operator's client.
- Custom controller data (0x0302) carries up to 30 bytes at up to 30 Hz. Keyboard and mouse data (0x0304) is 12 bytes at 30 Hz and comes from the video link module's own serial port, not the normal referee port.
- Minimap: 0x0303 sends a target position or robot ID, plus the key pressed by the drone operator. The radar station sends coordinates with 0x0305 at up to 10 Hz, and all friendly operators see them on their minimap.
- The document has errors to watch for: some struct fields contain typos, 0x0208 is listed at 1 Hz in one table and 10 Hz in another, and page 34 holds a leftover struct with a different robot ID scheme.
- Full C code and lookup tables are included to calculate, check and append CRC8 (initial value 0xFF) and CRC16 (initial value 0xFFFF).

## Where to look

| Pages | Topic |
|---|---|
| 2 | Revision history |
| 4-5 | Serial settings, packet format, command ID list |
| 6-11 | Match status, HP, field events, supply and warnings |
| 11-14 | Robot status, live power and heat, position |
| 14-18 | Buffs, damage, shots, ammo left, RFID and dart data |
| 18-19 | Robot-to-robot packet format and content IDs |
| 19 | Robot and client IDs |
| 20-26 | Drawing shapes and text on the operator client |
| 26 | Custom controller data |
| 26-27 | Minimap data and radar station coordinates |
| 27-29 | Keyboard and mouse data over the video link, port wiring figure |
| 30-33 | CRC8 and CRC16 tables and C code |
| 34 | Leftover struct with a different robot ID scheme |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
