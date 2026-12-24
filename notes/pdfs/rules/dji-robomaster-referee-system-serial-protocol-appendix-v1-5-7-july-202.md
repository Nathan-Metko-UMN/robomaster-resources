# DJI RoboMaster Referee System Serial Protocol Appendix V1.5 (7 July 2023)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811363 -->
<!-- section: rules/referee-system -->
<!-- about: Official 2023 referee system serial protocol (V1.5): frame format, command IDs, data structs, screen drawing, minimap data and CRC code. -->

DJI's official spec for the serial data robots exchange with the referee system, 2023 season, with C structs and CRC sample code. It is old: command IDs, lengths and field meanings are revised between versions, so use the current season's protocol for a competition robot and this one for 2023-era code.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/629f1abe19174a219801d891dbc00d1a1764044382882/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E4%B8%B2%E5%8F%A3%E5%8D%8F%E8%AE%AE%E9%99%84%E5%BD%95%20V1.5%EF%BC%8820230707%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811363) · 36 pages · DJI · 2023

## Key points

- Serial settings: 115200 baud, 8 data bits, 1 stop bit, no parity, no flow control. A frame is a 5-byte header (start byte 0xA5, 2-byte data length, sequence number, CRC8), a 2-byte command ID, the data, then a CRC16 over the whole frame.
- There are two links. The normal link runs through the User serial port on the power management module. The video link comes out of the video transmitter's serial port and carries custom controller data (0x0302) and keyboard/mouse data (0x0304, 12 bytes at 30 Hz).
- V1.5 added 0x020B, 0x020C, 0x0306 and 0x0307, removed 0x0004, 0x0005 and 0x0103, and revised 0x0101, 0x0204, 0x0205, 0x0208 and 0x0209. Check these first when porting older code.
- For power and heat control: 0x0202 arrives at 50 Hz with chassis voltage (mV), current (mA), power (W), buffer energy (J) and barrel heat. 0x0201 arrives at 10 Hz with HP, heat limits, cooling rates, muzzle speed limits and the chassis power limit.
- For shooting: 0x0207 is sent after each shot with projectile type, shooter ID, fire rate (Hz) and measured muzzle speed (m/s). 0x0208 gives the remaining 17 mm and 42 mm projectile allowance and gold coins at 10 Hz.
- Robot-to-robot messages use 0x0301, only within your own team: at most 113 bytes of content and 10 Hz for the whole command. Receive caps are 3720 bytes per second for most robots and 5120 for the radar station and sentry.
- Operator screen drawings share that 10 Hz limit. One message can hold 1, 2, 5 or 7 shapes, or one 30-character string, on layers 0-9. The origin is the lower left of a 1920x1080 screen, and floats are sent as the value times 1000.
- Sentry and radar data: 0x020B sends the sentry its ground teammates' positions at 1 Hz. 0x020C sends the radar station its marking progress (0-120) on each enemy robot. 0x0305 lets the radar station put enemy positions on teammates' minimaps at up to 10 Hz.
- The sentry can draw its planned path on the drone operator's minimap with 0x0307: an intent code, a start point and 49 x/y steps in decimeters, at most 1 Hz.
- A custom controller can imitate keyboard and mouse in the operator client with 0x0306, up to 30 Hz and two keys at once. A click takes three frames: move with the button up, press at the same spot, release at the same spot. Here the origin is the upper left.
- RFID buff-point bits in 0x0209 only work during a match and read 0 outside one, even on a valid card. DJI also warns that referee data can be delayed or inaccurate and is for reference only.
- The document has slips, so do not paste blindly. The command table lists 0x0204 and 0x0205 as 1 byte, but their structs are longer. Some struct field names are garbled. The last page has a leftover robot ID list (blue = 11-19) that conflicts with the main list (blue = 101-111).

## Where to look

| Pages | Topic |
|---|---|
| 2 | Change log, V1.0 to V1.5 |
| 4-5 | Frame format, serial settings, the two data links |
| 5-7 | Table of all command IDs: length, rate, sender and receiver |
| 7-11 | Match status, robot HP, field events, supply, penalties, dart timer |
| 11-13 | Robot status and limits; live power and heat |
| 14-16 | Position, buffs, air support, damage, shots, projectile allowance |
| 16-18 | RFID buff points and dart launcher commands |
| 18-19 | Ground robot positions for the sentry; radar marking progress |
| 19-25 | Robot-to-robot messages and operator screen drawing |
| 25-27 | Minimap commands, radar positions, sentry path |
| 27-29 | Video link: custom controller and keyboard/mouse data |
| 29-30 | Custom controller imitating keyboard and mouse |
| 31-34 | CRC8 and CRC16 tables and C code |
| 35-36 | Robot IDs and operator client IDs |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
