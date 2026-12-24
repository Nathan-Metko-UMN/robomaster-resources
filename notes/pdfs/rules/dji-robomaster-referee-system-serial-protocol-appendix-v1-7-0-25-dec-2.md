# DJI RoboMaster Referee System Serial Protocol Appendix V1.7.0 (25 Dec 2024, 2025 season)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811363 -->
<!-- section: rules/referee-system -->
<!-- about: Official DJI serial protocol V1.7.0 for the referee system: frame format, command IDs, operator UI drawing, sentry and radar commands, and CRC code. -->

DJI's official specification of the serial data that robots, radar station and custom controllers exchange with the referee system. V1.7.0 dates from 25 December 2024, for the 2025 season. Later seasons may change commands and field bits, so check for a newer version before you write a parser.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/2ec66b1ab29347cab0eb7452b9377e7a1764044461859/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E4%B8%B2%E5%8F%A3%E5%8D%8F%E8%AE%AE%E9%99%84%E5%BD%95%20V1.7.0%EF%BC%8820241225%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811363) · 52 pages · DJI RoboMaster (organizer) · 2025

## Key points

- Serial settings: 115200 baud, 8 data bits, 1 stop bit, no parity, no flow control. A frame is a 5-byte header (0xA5, 2-byte length, sequence number, CRC8), a 2-byte command ID, the data, then a CRC16 over the whole frame.
- There are two links. The regular link uses the User port of the power management module; the video link uses the serial port of the video transmitter and carries only 0x0302, 0x0304 and 0x0309.
- Expect about 130 ms delay and under 1% packet loss in normal conditions, or about 200 ms and 3% on a bad venue network. DJI gives these as reference values only.
- Changes in V1.7.0: commands 0x0102 and 0x0205 are gone, 0x0309 (robot to custom controller, 30 bytes, 10 Hz maximum, not for RMUL) is new, and 0x0003, 0x0101, 0x0105, 0x0201, 0x0202, 0x0204, 0x0209, 0x020B and 0x020C were revised.
- For power and heat control, read 0x0201 (HP, cooling rate, heat limit, chassis power limit) and 0x0202 (buffer energy in J, barrel heat for two 17 mm and one 42 mm shooter). Both arrive at 10 Hz. The other fields in 0x0202 are now reserved.
- 0x0204 reports remaining chassis energy only as threshold bits at 50, 30, 15, 5 and 1%. 0x0207 gives fire rate in Hz and muzzle speed in m/s after each shot, and 0x0208 gives projectile allowance and remaining coins at 10 Hz.
- Robot-to-robot messages and operator UI drawing share 0x0301: 30 Hz maximum and 112 bytes of content per packet. Receive limits per second are 3720 bytes for most robots and 5120 bytes for sentry and radar station.
- UI drawing sends 1, 2, 5 or 7 shapes per packet, or one text string of up to 30 bytes, on layers 0-9. The screen is 1920x1080 with the origin at bottom left, and floats are sent as integers multiplied by 1000.
- Sentry command 0x0120, sent to server ID 0x8080, handles revival, ammo purchase and remote ammo or HP purchase. Purchase values may only increase, and remote requests only by 1 at a time. The server works from low bits to high and stops at the first request it cannot fulfil.
- Map commands from the operator (0x0303) are sent 5 times at 100 ms intervals, then repeated at 1 Hz until the next command. Your code must handle duplicates.
- Units differ between map messages: radar positions (0x0305) use cm, sentry paths (0x0307) use dm with 49 step offsets, and robot positions (0x0203, 0x020B) use m.
- Check sizes against the structs. The overview lists 103 bytes for 0x0307, but its fields add up to 105. It lists 16 for 0x0203, but the three floats shown make 12. In 0x0204 the energy byte is listed at offset 5, but the struct puts it at 6.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Revision history, V1.0 to V1.7.0 |
| 5-6 | Serial settings, frame format, the two data links, delay |
| 7-9 | Overview of all command IDs: length, rate, sender, receiver |
| 9-13 | Match status, result, robot HP, field events |
| 13-18 | Penalties, dart data, robot status, power and heat, position, buffs, damage |
| 18-22 | Shooting data, ammo allowance, RFID, dart station, ground robot positions, radar marks |
| 23-24 | Sentry and radar status (0x020D, 0x020E) |
| 24-25 | Robot interaction format, bandwidth limits, sub-content IDs |
| 25-31 | Operator UI drawing: shapes, colors, layers, text |
| 31-33 | Sentry and radar decision commands |
| 34-38 | Mini-map commands, radar positions, sentry path, custom text |
| 39-41 | Video link: custom controller data, mouse and keyboard |
| 42-43 | Custom controller that simulates mouse and keyboard |
| 44-49 | CRC8 and CRC16 tables and C example code |
| 50-51 | Robot IDs and operator client IDs |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
