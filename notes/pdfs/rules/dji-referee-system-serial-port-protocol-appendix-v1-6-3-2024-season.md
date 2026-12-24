# DJI Referee System Serial Port Protocol Appendix V1.6.3 (2024 season)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811363 -->
<!-- section: rules/referee-system -->
<!-- about: Official DJI spec (V1.6.3, May 2024) for referee system serial data: frame format, command IDs, custom UI drawing, robot messaging and CRC code. -->

DJI's official spec for serial data between the referee system and a robot, dated 27 May 2024, covering the RMUC and RMUL of that season. It is an old version: IDs, lengths and bit fields change between revisions, so use the current protocol for new code.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/0748702385f2433bad7c4a161de169de1764044435688/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E4%B8%B2%E5%8F%A3%E5%8D%8F%E8%AE%AE%E9%99%84%E5%BD%95%20V1.6.3%EF%BC%8820240527%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811363) · 52 pages · DJI (RoboMaster organizer) · 2024

## Key points

- Serial settings are 115200 baud, 8 data bits, 1 stop bit, no parity, no flow control. A frame is a 5-byte header (0xA5, 2-byte data length, sequence number, CRC8), a 2-byte command ID, the data, then a CRC16 over the whole frame.
- There are two links. The normal link uses the User port on the power management module. The video link comes out of the serial port on the video transmitter and carries custom controller data (0x0302) and keyboard and mouse data (0x0304, 12 bytes at 30 Hz).
- DJI quotes about 130 ms delay with under 1% packet loss in normal conditions, and about 200 ms with about 3% loss on a bad venue network. Do not close fast control loops on this data.
- For power and heat control, 0x0202 arrives at 50 Hz with chassis voltage, current, power, buffer energy and barrel heat. 0x0201 arrives at 10 Hz with HP, heat limit, cooling rate, chassis power limit and the on/off state of the gimbal, chassis and shooter outputs.
- 0x0207 is sent after each shot with projectile type, shooter ID, fire rate in Hz and muzzle speed in m/s. 0x0206 is sent on damage and gives the armor plate ID and the cause, such as a hit, a collision, an offline module, or excess speed, heat or power.
- Robot-to-robot messages use 0x0301: 127 bytes per frame at most, 112 of them payload. Receive caps per second are 3720 bytes for most robots and 5120 for radar station and sentry. The text gives the uplink limit as 30 Hz in one place and 10 Hz in another.
- Custom operator UI is drawn through 0x0301 sub-IDs: 1, 2, 5 or 7 shapes per message, or a 30-character string, on layers 0 to 9. The screen is 1920x1080 with the origin at bottom left, and arcs start at 12 o'clock and run clockwise.
- The sentry sends sub-ID 0x0120 inside 0x0301 to confirm revival, buy an instant revival, or exchange coins for ammo or HP. Exchange counters may only increase, and remote requests must step by exactly 1. Commands run from low bits to high, and one that cannot be met blocks the rest.
- The radar station sends sub-ID 0x0121 inside 0x0301 to trigger double vulnerability on the enemy, stepping the value up by 1 each time. It can hold up to 2 chances, reported in 0x020E. A request made while one is active takes effect after it ends.
- Minimap messages: the radar station sends enemy positions at up to 10 Hz (0x0305), the sentry sends a path of a start point plus 49 steps in decimeters at up to 1 Hz (0x0307), and robots send 30 bytes of UTF-16 text at up to 3 Hz (0x0308).
- Red IDs run from 1 to 11 and blue IDs from 101 to 111; the last two on each side are the outpost and base. Operator clients have separate IDs starting at 0x0101 for red and 0x0165 for blue. Sentry and radar station decision commands go to the server at 0x8080.
- Check struct sizes against the tables before copying code. The 0x0307 table adds up to 105 bytes while the command list says 103, and the 0x0303 source ID is 2 bytes in the table but 1 byte in the struct.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Revision history, V1.0 to V1.6.3 |
| 5-6 | Serial settings, frame format, the two links, delay and loss |
| 7-9 | List of all command IDs with length, rate and direction |
| 9-15 | Match status, HP, field events, penalties, dart data |
| 15-19 | Robot status, power and heat, position, buffs, damage, shots |
| 20-24 | Ammo allowance, RFID, dart, ally positions, radar and sentry status |
| 24-26 | Robot-to-robot message format, limits and sub-IDs |
| 26-31 | Drawing custom UI shapes and text |
| 32-34 | Sentry and radar station decision commands |
| 35-38 | Minimap commands, enemy positions, paths, text messages |
| 39-40 | Video link: custom controller, keyboard and mouse |
| 42-43 | Custom controller acting as keyboard and mouse on the client |
| 44-49 | CRC8 and CRC16 tables and sample C code |
| 50-51 | Robot, client and server IDs |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
