# DJI RoboMaster Referee System Serial Protocol Appendix V1.4 (August 5, 2022)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811363 -->
<!-- section: rules/referee-system -->
<!-- about: DJI's 2022 referee system serial protocol V1.4: frame format, command IDs, C structs, custom UI drawing and CRC code; superseded by later versions. -->

DJI's official 2022 specification of the serial link between the referee system and a robot's main controller, with packet layouts, C structs and CRC code. It is old: later seasons revised the protocol, so check IDs, lengths and rates against the current version before writing code.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7db83d5ef110498c8e1db8fc3431717c1764044320827/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E4%B8%B2%E5%8F%A3%E5%8D%8F%E8%AE%AE%E9%99%84%E5%BD%95%20V1.4%EF%BC%8820220805%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811363) · 34 pages · DJI RoboMaster (official) · 2022

## Key points

- Serial settings: 115200 baud, 8 data bits, 1 stop bit, no parity, no hardware flow control.
- Each frame is a 5-byte header (start byte 0xA5, 2-byte data length, sequence number, CRC8), a 2-byte command ID, the data, then a CRC16 over the whole frame. That is 9 bytes of overhead.
- Most useful for control loops: 0x0202 sends chassis power, power buffer and barrel heat at 50 Hz. 0x0201 sends HP, barrel cooling rate, the limits for heat, muzzle speed and chassis power, and power management module output states, at 10 Hz.
- Event-driven packets: 0x0206 reports damage with the armor plate number and cause, and 0x0207 reports each shot with projectile type, shooter ID, firing rate and measured muzzle speed in m/s.
- V1.4 changed the send rate and trigger of 0x0001, 0x0003, 0x0101, 0x0105, 0x0204, 0x0208 and 0x0209. Code written for V1.3 may assume the wrong timing.
- Robot-to-robot data uses 0x0301 with content IDs 0x0200-0x02FF. A packet is at most 128 bytes, leaving 113 for content. Sender and receiver IDs are checked, and messages to enemy robots are not allowed.
- The document disagrees with itself on the 0x0301 rate: the command table and content ID notes say 10 Hz, while section 4 allows 30 Hz each way. Combined robot and custom controller traffic is capped at 5000 bytes, with no time unit printed.
- Custom operator UI drawing also uses 0x0301: 1, 2, 5 or 7 shapes per packet at 15 bytes each, or one text string of up to 30 characters. There are 10 layers, and the suggested font size to line width ratio is 10:1.
- Custom controller data (0x0302) carries up to 30 bytes at up to 30 Hz. Keyboard and mouse data (0x0304) arrives at 30 Hz through the video link module's own serial port, not the main referee port.
- The radar station can send a target robot's ID and x, y position with 0x0305 at up to 10 Hz, and all friendly operators see it on the first-person minimap. Out-of-range coordinates are not shown.
- Check data lengths and code before use. The command table lists 28, 15 and 14 bytes for 0x0003, 0x0201 and 0x0202, but their structs add up to 32, 27 and 16. The code has typos such as uint16_6, and a leftover struct on page 34 starts blue robot IDs at 11, not 101.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Version history, V1.0 to V1.4 |
| 4-5 | Serial settings, frame format, command ID table |
| 6-8 | Match status, result and robot HP |
| 8-9 | AI Challenge zones and ammo |
| 9-12 | Field events, ammo supply, warnings, dart countdown |
| 12-15 | Robot status, power and heat, position, buffs |
| 15-18 | Damage, shots, remaining ammo, RFID, dart commands |
| 18-20 | Robot-to-robot data, size limits, robot and client IDs |
| 20-26 | Custom operator UI: delete, shapes, text |
| 26 | Custom controller data |
| 26-27 | Minimap commands and radar station positions |
| 27-29 | Keyboard and mouse data over the video link |
| 30-33 | CRC8 and CRC16 tables and C code |
| 34 | Leftover struct with conflicting robot IDs |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
