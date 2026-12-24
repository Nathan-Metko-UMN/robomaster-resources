# RoboMaster 2026 University Series Communication Protocol V1.3.1 (DJI, 2026-05-19)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811363 -->
<!-- section: rules/referee-system -->
<!-- about: Official 2026 protocol for referee system serial data, radar station wireless data and custom operator clients, version 1.3.1. -->

DJI's official protocol for the 2026 season, covering RMUC and RMUL. It defines the referee system serial packets, the radar station's wireless data and the MQTT/Protobuf interface for custom operator clients. V1.3.1 (19 May 2026) follows V1.0.0 of 27 Nov 2025.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/f59957ca86a144488dc4ae3d56d997091779197086036/RoboMaster%202026%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E7%B3%BB%E5%88%97%E8%B5%9B%E9%80%9A%E4%BF%A1%E5%8D%8F%E8%AE%AE%20V1.3.1%EF%BC%8820260519%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811363) · 84 pages · DJI RoboMaster (organizer) · 2026

## Key points

- Serial is 8 data bits, 1 stop bit, no parity, no flow control. Baud is 115200 for the power management module and for custom controller to operator PC, but 921600 between the robot and the video link transmitter.
- Each frame has a 5-byte header (0xA5, 2-byte data length, sequence number, CRC8), a 2-byte command ID, the data, then a CRC16 over the whole packet. Appendix 1 gives C code and lookup tables for both checksums.
- Expect about 130 ms referee data delay with under 1% packet loss normally, and about 200 ms with about 3% loss when the venue network is bad.
- Key feeds for control code: 0x0201 robot status and limits at 10 Hz, 0x0202 buffer energy and barrel heat at 10 Hz, 0x0207 muzzle speed after each shot, 0x0208 projectile allowance at 10 Hz.
- Robot-to-robot messages and operator UI drawing share 0x0301: 30 Hz maximum and 112 bytes of content. Receive caps per second are 3720 bytes for most robots and 5120 for radar station and sentry. UI coordinates are 1920x1080 with the origin at bottom left.
- Sentry decisions go through sub-command 0x0120: revive, buy ammo or health, change posture, start the power rune. Purchase counters may only increase, and remote-purchase counters by 1 at a time; anything else is invalid.
- Map clicks (0x0303) are sent 5 times at 100 ms spacing, then the last one repeats at 1 Hz until the next click. Robot code must handle duplicates.
- The radar station receives opponent positions, health, ammo, gold, buffs and the jamming key over the air at 10 Hz (0x0A01 to 0x0A06). It submits a cracked key through 0x0121, with a 10-second lockout between attempts.
- Custom clients use Protobuf v3 over MQTT. The server is 192.168.12.1 port 3333 and the client must be 192.168.12.2. The topic is the message name, and the MQTT client ID is the connected robot's ID.
- The custom client can read raw HEVC video on UDP port 3334. Each packet starts with 8 bytes: frame number (2), slice number (2) and total frame bytes (4).
- Custom data over the video link: robot to client 300 bytes at up to 50 Hz (0x0310), client to robot 30 bytes at up to 75 Hz (0x0311). The 0x0310/0x0311 link does not retransmit lost data.
- Check older parsers against the change log: V1.2.0 removed 0x0304 and changed 0x0105, 0x0204, 0x0209, 0x020C, 0x020D, 0x0309 and 0x0310; V1.3.0 changed 0x0101 and 0x0305; V1.3.1 split the client map-click message in two.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Change log by version |
| 5-6 | Serial settings, frame format, three data links, delay |
| 7-10 | Table of all command IDs, lengths and rates |
| 10-23 | Regular link: match, robot, buff, RFID, sentry and radar data |
| 23-29 | 0x0301 robot messages and operator UI drawing |
| 29-32 | Sentry and radar station decision commands |
| 32-37 | Mini-map clicks, radar positions, paths, text messages |
| 37-39 | Video link data and custom controller keyboard/mouse input |
| 39-43 | Radar station wireless data |
| 44-48 | Custom client: network setup and message overview |
| 48-74 | Protobuf definition of each custom client message |
| 75-78 | CRC8 and CRC16 example code |
| 79-80 | Robot and operator client ID numbers |
| 81-83 | C# (Unity) MQTT client example |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
