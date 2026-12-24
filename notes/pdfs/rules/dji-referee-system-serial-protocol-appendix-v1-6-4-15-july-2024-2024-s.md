# DJI Referee System Serial Protocol Appendix V1.6.4 (15 July 2024, 2024 season)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811363 -->
<!-- section: rules/referee-system -->
<!-- about: Official 2024 referee system serial protocol V1.6.4: frame format, command IDs, custom UI drawing, sentry and radar commands, and CRC code. -->

DJI's official definition of the serial messages between the referee system and team robots, for the 2024 season. It is an old version: IDs, lengths and bit fields change between versions, so use it for 2024-era code and check the current protocol for a new robot.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/1ea05b38d0974cb2a8cfe17ce278a9c51764044447819/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E4%B8%B2%E5%8F%A3%E5%8D%8F%E8%AE%AE%E9%99%84%E5%BD%95%20V1.6.4%EF%BC%8820240715%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811363) · 53 pages · DJI RoboMaster (organizer) · 2024

## Key points

- Serial setup is 115200 baud, 8 data bits, 1 stop bit, no parity, no flow control. A frame is a 5-byte header (start byte 0xA5, 2-byte data length, sequence number, CRC8), a 2-byte command ID, the data, then a CRC16 over the whole frame.
- There are two links. The normal link uses the User port on the power management module; the video link comes out of the serial port on the robot's video transmitter and carries custom controller data (0x0302) and keyboard/mouse data (0x0304, 30 Hz).
- Expect about 130 ms delay and under 1% packet loss normally, and about 200 ms and 3% on a bad arena network. DJI gives these as reference values only.
- Main control inputs: 0x0201 at 10 Hz gives HP, heat limit, cooling rate and chassis power limit. 0x0202 at 50 Hz gives chassis voltage, current, power, buffer energy and barrel heat. 0x0207 reports muzzle speed after each shot.
- The damage message 0x0206 is judged locally on the robot and sent at once. The rules may still cancel that damage, so the server's result is the one that counts.
- Robot-to-robot and custom UI data share 0x0301: at most 30 Hz in total and 112 content bytes per packet. Receive limits per second are 3720 bytes for hero, engineer, infantry, drone and dart, and 5120 bytes for sentry and radar station.
- Custom UI packets draw 1, 2, 5 or 7 shapes, or one text item, on layers 0-9. The screen is 1920x1080 with the origin at bottom left, angles run clockwise from 12 o'clock, and a float is sent as an integer of 1000 times its value.
- Sentry decisions (0x0120) cover revival, ammo and HP purchases. Ammo is a running total that may only rise; remote-purchase counters must rise by exactly 1. The server works from low bits to high and stops at the first request it cannot fulfil.
- The radar station triggers double vulnerability by raising a counter by 1 (0x0121), and can hold up to 2 chances. A request made while one is active takes effect after it ends.
- One map click (0x0303) arrives 5 times at 100 ms spacing, then repeats at 1 Hz until the next click. Robot code must handle duplicates.
- Position units differ by message: metres in 0x0203, 0x020B and 0x0303, centimetres for radar map data (0x0305), and decimetres for the sentry path (0x0307), which is a start point plus 49 increments.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Revision history from V1.0 to V1.6.4 |
| 5-6 | Serial settings, frame format, the two links, delay and loss |
| 7-9 | Overview of all command IDs: length, rate, sender, receiver |
| 9-15 | Match status, HP, field events, penalties, dart data |
| 15-20 | Robot status, power and heat, position, buffs, damage, shots, ammo allowance |
| 20-25 | RFID zones, dart commands, ally positions, radar marking, sentry and radar status |
| 25-27 | Robot interaction message 0x0301: limits and sub-IDs |
| 27-32 | Custom UI drawing: shapes, colors, layers, text |
| 32-34 | Sentry and radar decision commands |
| 35-39 | Map messages: operator clicks, radar positions, sentry path, custom text |
| 40-41 | Video link: custom controller and keyboard/mouse data |
| 43-44 | Custom controller simulating keyboard and mouse on the operator client |
| 45-50 | CRC8 and CRC16 tables and C sample code |
| 51-52 | Robot, operator client and server ID numbers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
