# RoboMaster 2026 University Series Communication Protocol V1.1.0 (DJI, December 2025)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811363 -->
<!-- section: rules/referee-system -->
<!-- about: Official 2026 RMUC and RMUL protocol: referee system serial commands, UI drawing, sentry and radar commands, radar wireless data and the custom client interface. -->

DJI's official protocol for the 2026 season, covering RMUC and RMUL. It defines the referee system serial frames, the radar station's wireless data and the MQTT/Protobuf interface for custom clients. V1.1.0 adds radar wireless link details to V1.0.0 of November 2025.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/502f6389eb64439c942327f56c8289cc1766051819355/RoboMaster%202026%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E7%B3%BB%E5%88%97%E8%B5%9B%E9%80%9A%E4%BF%A1%E5%8D%8F%E8%AE%AE%20V1.1.0%EF%BC%8820251217%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811363) · 89 pages · DJI · 2026

## Key points

- Serial setup is 8 data bits, 1 stop bit, no parity, no flow control. The regular link runs at 115200 baud from the User port of the power management module; the video link runs at 921600 baud from the video transmitter.
- Each frame has a 5-byte header (start byte 0xA5, data length, sequence number, CRC8), a 2-byte command ID, the data, then a CRC16 over the whole frame. Appendix 1 has C code and lookup tables for both checksums.
- Plan for about 130 ms of delay and under 1% packet loss normally, or about 200 ms and 3% on a bad field network. DJI says the measured data is for reference only.
- Robot status (0x0201), buffer energy and barrel heat (0x0202) and projectile allowance (0x0208) arrive at 10 Hz. Robot HP and buffs come at 3 Hz; match status, field events and robot position at 1 Hz.
- Damage reports (0x0206) are judged locally on the robot and sent at once. The server decides whether the damage really counts, so do not treat this message as final.
- Robot-to-robot messages and operator UI drawing share command 0x0301: at most 30 Hz in total and 112 bytes of content per packet. Receive limits are 3720 bytes/s for most robots and 5120 bytes/s for the sentry and radar station.
- UI drawing sends 1, 2, 5 or 7 shapes per packet, or one text string of up to 30 bytes, on layers 0 to 9. The screen is 1920x1080 with the origin at the bottom left; floats are sent as integers multiplied by 1000.
- The sentry uses 0x0120 to revive, buy ammo or HP, change posture (attack, defense, move) and start the power rune. Purchase values may only increase; remote purchase counters must rise by exactly 1 each time.
- The radar station can receive enemy positions, HP, ammo, gold, buffs and a jamming key over the air (0x0A01 to 0x0A06, up to 10 Hz). It submits cracked keys and triggers double vulnerability with 0x0121; key checks need 10 s between tries.
- Map clicks (0x0303) are sent 5 times at 100 ms spacing, then repeated at 1 Hz until the next click. Robot code must handle duplicates.
- Custom clients connect by MQTT to 192.168.12.1 port 3333 and exchange Protobuf v3 messages, with the message name as the topic. HEVC video arrives on UDP port 3334, with an 8-byte header on each packet.
- Custom controller data to the robot (0x0302) is 30 bytes at up to 30 Hz. Robots can return 30 bytes at 10 Hz to the controller (0x0309, not available in RMUL) or 150 bytes at 50 Hz to a custom client (0x0310).

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Serial settings, frame format, link types, delay and packet loss |
| 6-9 | List of all command IDs with length, rate, sender and receiver |
| 9-18 | Match status, HP, field events, robot status, heat, buffs, damage and shooting data |
| 18-24 | Projectile allowance, RFID, dart, robot positions, sentry and radar status |
| 25-31 | Robot-to-robot messages and operator UI drawing |
| 32-35 | Sentry and radar decision commands, video channel setting |
| 36-40 | Minimap: operator clicks, radar positions, sentry path, text messages |
| 41-45 | Custom controller, keyboard and mouse data |
| 45-48 | Radar wireless link data |
| 49-51 | Custom client: MQTT, video stream, message list |
| 51-76 | Protobuf definition of each custom client message |
| 77-82 | CRC8 and CRC16 C code |
| 83-84 | Robot and operator client ID numbers |
| 85-88 | Example MQTT client in C# for Unity |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
