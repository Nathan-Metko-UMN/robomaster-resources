# DJI Referee System Serial Protocol Appendix V1.6 (November 2023, 2024 season)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811363 -->
<!-- section: rules/referee-system -->
<!-- about: DJI's V1.6 referee system serial protocol from November 2023: frame format, command IDs, send rates, operator screen drawing, sentry and radar commands, and CRC code. -->

DJI's official definition of the serial messages exchanged between the referee system and a team's robot, version 1.6 of 22 Nov 2023. It is an old version: command lengths, fields and rates change between seasons, so check the current protocol before you write firmware.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7c6d1ba0bab34dcc98a96fa6fb9c22571764044396808/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E4%B8%B2%E5%8F%A3%E5%8D%8F%E8%AE%AE%E9%99%84%E5%BD%95%20V1.6%EF%BC%8820231122%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811363) · 41 pages · DJI RoboMaster (official) · 2024

## Key points

- Serial settings are 115200 baud, 8 data bits, 1 stop bit, no parity, no flow control. A frame is a 5-byte header (starts with 0xA5, ends with CRC8), a 2-byte command ID, the data, then a CRC16 over the whole frame.
- There are two links. The normal link uses the User serial port on the power management module; the video link comes out of the serial port on the video transmitter and carries custom controller data (0x0302) and keyboard/mouse data (0x0304).
- DJI quotes about 130 ms delay and under 1% packet loss in normal conditions, and about 200 ms and 3% on a bad arena network. It calls these figures reference values only.
- Power and barrel heat (0x0202) arrive at 50 Hz with chassis voltage in mV, current in mA, power in W and buffer energy in J. Robot status (0x0201) and projectile allowance (0x0208) arrive at 10 Hz.
- Each shot triggers 0x0207 with projectile type, shooter number, fire rate in Hz and muzzle speed in m/s. Damage triggers 0x0206 with the armor plate ID and the cause, such as a projectile hit, overspeed, overheating or excess chassis power.
- Robot-to-robot messages and operator screen drawing share 0x0301, capped at 10 Hz in total and 113 bytes of content per message. Receive limits are 3720 bytes per second for most robots and 5120 for radar station and sentry.
- The operator screen is 1920x1080 with the origin at bottom left. One message can draw 1, 2, 5 or 7 shapes, or one text string of up to 30 bytes, on layers 0 to 9. Floats are sent as integers and displayed divided by 1000.
- The sentry requests revival, ammo and health purchases through sub-command 0x0120. The ammo total may only increase, and remote request counters must rise by exactly 1. Bits are handled from low to high, and one unaffordable request blocks those after it.
- The radar station triggers double damage on opponents through sub-command 0x0121 by raising a counter by 1. It can hold at most two chances, reported in 0x020E, and a request made while the effect is active runs after the first one ends.
- Minimap messages: operators send targets with 0x0303 at least 0.5 s apart, radar sends enemy positions with 0x0305 at up to 10 Hz, and the sentry sends a path of a start point plus 49 increments in decimeters with 0x0307 at up to 1 Hz.
- V1.6 added 0x020D (sentry decision data), 0x020E (radar decision data) and 0x0308 (custom text to an operator screen, UTF-16). It also revised ten existing commands and changed several send rates, so V1.5 parsers need checking.
- Red robots use IDs 1 to 11 and blue robots 101 to 111. Operator screens have separate IDs, from 0x0101 for red and 0x0165 for blue, and sentry and radar decision commands go to the server at 0x8080.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Change log, V1.0 to V1.6 |
| 4-5 | Serial settings, frame format, the two links, delay and packet loss |
| 5-7 | Overview of all command IDs with length, rate, sender and receiver |
| 8-13 | Match state, robot health, field events, penalties and dart data |
| 13-16 | Robot status, power and heat, position, buffs, damage, shots, ammo allowance |
| 17-20 | RFID buff points, dart commands, robot positions, radar marking, sentry and radar data |
| 20-22 | Robot-to-robot messages: size limits and sub-command list |
| 22-26 | Drawing shapes and text on the operator screen |
| 27-28 | Sentry and radar decision commands |
| 29-31 | Minimap messages and custom text |
| 31-33 | Video link: custom controller and keyboard/mouse data |
| 33-34 | Custom controller simulating keyboard and mouse on the operator screen |
| 35-38 | CRC8 and CRC16 tables and C sample code |
| 39-41 | Robot, operator screen and server IDs |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
