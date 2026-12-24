# RoboMaster 2026 Communication Protocol V1.3.1 (referee serial link and custom client)

<!-- source: https://github.com/Zsdhak1/robomaster-custom-client -->
<!-- section: rules/referee-system -->
<!-- about: Official 2026 referee system serial protocol and custom client MQTT/Protobuf interface, V1.3.1, with command IDs, rates and CRC code. -->

DJI's official protocol for the 2026 university series (RMUC and RMUL), V1.3.1 dated 2026-05-19. It defines the referee system serial frames and the MQTT/Protobuf interface for team-built custom clients. Check for a newer version before using it for a later season.

[Chinese PDF](https://raw.githubusercontent.com/Zsdhak1/robomaster-custom-client/master/RoboMaster%202026%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E7%B3%BB%E5%88%97%E8%B5%9B%E9%80%9A%E4%BF%A1%E5%8D%8F%E8%AE%AE%20V1.3.1%EF%BC%8820260519%EF%BC%89_decrypted.pdf) · [Repo](https://github.com/Zsdhak1/robomaster-custom-client) · 84 pages · DJI RoboMaster (organizer) · 2026

## Key points

- Serial format is 8 data bits, 1 stop bit, no parity, no flow control. The power management module and the custom controller run at 115200 baud; the video link transmitter to robot port runs at 921600.
- Each frame is a 5-byte header (0xA5, 2-byte data length, sequence number, CRC8), a 2-byte command ID, the data, then a CRC16 over the whole packet. The appendix has C code and tables for both checksums.
- Expect about 130 ms of referee data delay with under 1% packet loss normally, and about 200 ms with about 3% loss on a bad venue network. DJI says measured values are for reference only.
- Main robot-side rates: robot status (0x0201), buffer energy and barrel heat (0x0202) and projectile allowance (0x0208) at 10 Hz; buffs (0x0204) and RFID (0x0209) at 3 Hz; position (0x0203) at 1 Hz.
- Robot-to-robot messages and operator UI drawing share 0x0301, capped at 30 Hz with 112 bytes of content. Per second, most robots can receive 3720 bytes; the sentry and radar station can receive 5120.
- UI drawing uses a 1920x1080 canvas with the origin at the bottom left, layers 0 to 9, and packets of 1, 2, 5 or 7 shapes or one text string. Simulated mouse input (0x0306) instead puts the origin at the top left.
- Sentry decisions (sub-ID 0x0120) cover revival, buying ammo or health, posture and power rune activation. Purchase counters may only go up, remote purchases by one at a time, and the server stops at the first command it cannot carry out.
- A map click (0x0303) is sent 5 times at 100 ms spacing, then the last one repeats at 1 Hz until the next click. Robot code must handle duplicates.
- The radar wireless link (0x0A01 to 0x0A06) broadcasts opponent positions, health, ammo, coins and zone status, buffs and the jamming key at 10 Hz. The radar station submits a cracked 6-character key through sub-ID 0x0121, at most once every 10 s.
- The custom client uses Protobuf v3 (3.15 or later) over MQTT, with the message name as the topic. The server is 192.168.12.1 port 3333 and the client must be 192.168.12.2; the MQTT client ID is the connected robot's ID.
- Custom client video arrives on UDP port 3334 as HEVC. Each packet starts with 8 bytes: frame number (2), slice number (2) and total frame size in bytes (4).
- Custom data over the video link: robot to client is 300 bytes at up to 50 Hz (0x0310), with no retransmission; client to robot is 30 bytes at up to 75 Hz (0x0311). Keyboard and mouse input is also 75 Hz.
- V1.3.1 only splits the old map click message into MapClickInfo and MapClickCmd. V1.3.0 changed 0x0101, 0x0305, many client messages and the client IP setup; V1.2.0 removed 0x0304, so older parsers need checking.
- Watch for errors: the sample C# client defaults to 127.0.0.1, not the real server. The last page has a leftover, different robot ID list; use Appendix 2. Even so, client Event 2 gives the outposts as 11 and 111, which Appendix 2 lists as the bases (outposts are 10 and 110), so test this.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Change log, V1.0.0 to V1.3.1 |
| 5-6 | Baud rates, frame format, link types, delay and packet loss |
| 7-10 | Table of all command IDs with length, rate, sender and receiver |
| 10-23 | Regular link data: match, health, events, status, heat, buffs, RFID, dart, sentry, radar |
| 23-29 | Robot interaction (0x0301) and operator UI drawing |
| 29-32 | Sentry and radar station decision commands |
| 32-37 | Minimap: operator clicks, radar positions, sentry path, custom text |
| 37-39 | Video link custom data and simulated keyboard and mouse |
| 39-43 | Radar wireless link data |
| 44-48 | Custom client: network setup, video stream, message overview with rates |
| 48-74 | Protobuf definitions of all 36 custom client messages |
| 75-78 | CRC8 and CRC16 C code |
| 79-80 | Robot, operator client and server IDs |
| 81-83 | Sample C# MQTT client (Unity, MQTTnet) |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
