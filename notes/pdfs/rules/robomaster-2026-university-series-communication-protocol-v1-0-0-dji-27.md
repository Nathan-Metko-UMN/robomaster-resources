# RoboMaster 2026 University Series Communication Protocol V1.0.0 (DJI, 27 Nov 2025)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811363 -->
<!-- section: rules/referee-system -->
<!-- about: DJI's official 2026 referee system serial protocol and custom client (MQTT/Protobuf) protocol for RMUC and RMUL, first release. -->

DJI's official protocol for the 2026 season, covering RMUC and RMUL. It defines the referee system serial packets robots send and receive, plus the MQTT/Protobuf interface for team-built custom clients. This is the first release (V1.0), so check for a later revision before freezing code.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/be708495d31c4737b3c80b832b701f161764246686747/RoboMaster%202026%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E7%B3%BB%E5%88%97%E8%B5%9B%E9%80%9A%E4%BF%A1%E5%8D%8F%E8%AE%AE%20V1.0.0%EF%BC%8820251127%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811363) · 85 pages · DJI RoboMaster (organizer) · 2026

## Key points

- Serial setup: 8 data bits, 1 stop bit, no parity or flow control. The normal link (User port on the power management module) runs at 115200 baud; the video link module's port runs at 921600.
- Frame layout: 5-byte header (start byte 0xA5, data length, sequence number, CRC8), 2-byte command ID, data, then a CRC16 over the whole packet. C code and lookup tables for both checksums are in Appendix 1.
- Plan for delay: DJI quotes about 130 ms latency with under 1% packet loss normally, and about 200 ms with about 3% loss on a bad venue network.
- Main control inputs: 0x0201 (10 Hz) gives HP, heat limit, cooling and chassis power limit; 0x0202 (10 Hz) gives buffer energy and barrel heat; 0x0207 reports muzzle speed after each shot; 0x0208 (10 Hz) gives the projectile allowance.
- In 0x0202 the first three fields (8 bytes) are reserved, so the packet carries no live chassis power reading. Use buffer energy, or your own sensor, for power control.
- Robot-to-robot and operator UI data share 0x0301: up to 112 bytes of content, 30 Hz at most across all sub-IDs. Receive caps per second are 3720 bytes for most robots and 5120 for sentry and radar station.
- Operator UI drawing supports 1, 2, 5 or 7 shapes per packet, or one 30-character text item, on layers 0-9. The canvas is 1920x1080 with the origin at bottom left.
- Sentry command 0x0120 handles revival, ammo and HP purchases, posture (attack, defense, move) and power rune activation. Purchase counters may only increase, and the remote ones by exactly 1 each time, or the command is invalid.
- Radar command 0x0121 triggers double vulnerability and sets or submits the 6-character encryption keys. After submitting a guess at the opponent's key, further attempts are ignored for 10 seconds.
- Map commands (0x0303) are sent 5 times at 100 ms spacing, then the latest one repeats at 1 Hz. Robot code must tolerate duplicates.
- Custom client: Protobuf v3 over MQTT at 192.168.12.1 port 3333, with the message name as the topic. HEVC video arrives on UDP port 3334 with an 8-byte header per packet (frame number, slice number, frame size).
- Custom controller data: 30 bytes to the robot at up to 30 Hz (0x0302) and 30 bytes back at up to 10 Hz (0x0309, not yet in RMUL). A robot can also send its custom client 150 bytes at up to 50 Hz (0x0310).

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Serial settings, frame format, link diagrams, latency |
| 6-8 | Command ID list with lengths, rates and links |
| 8-13 | Match status, HP, field events, penalties, dart info |
| 13-18 | Robot status, heat, position, buffs, damage, shooting, allowance |
| 18-24 | RFID, dart, ally positions, radar and sentry status |
| 24-31 | Robot interaction data and operator UI drawing |
| 31-34 | Sentry and radar decision commands, video channel setting |
| 35-39 | Minimap commands, radar positions, paths, custom text |
| 40-44 | Custom controller, keyboard and mouse data |
| 45-47 | Custom client: MQTT setup, video stream, message list |
| 47-72 | Protobuf definition of every custom client message |
| 73-78 | CRC8 and CRC16 tables and C code |
| 79-80 | Robot and operator client ID numbers |
| 81-84 | C# (Unity) MQTT client example |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
