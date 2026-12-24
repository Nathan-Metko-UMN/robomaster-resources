# Referee System Serial Port Protocol Appendix V1.9.0 (DJI, 3 July 2025)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811363 -->
<!-- section: rules/referee-system -->
<!-- about: DJI's V1.9.0 (July 2025) specification of referee system serial messages: packet format, command IDs, operator screen drawing, sentry and radar station commands, and CRC code. -->

DJI's official specification of the serial messages between the referee system and team robots, dated 3 July 2025 (2025 season). It covers packet format, every command ID, custom client drawing and CRC code. Later versions may change IDs and lengths, so check for a newer one before coding.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/3760caf4c3f6463a981d9dcb58f4fbc71764044485377/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E4%B8%B2%E5%8F%A3%E5%8D%8F%E8%AE%AE%E9%99%84%E5%BD%95%20V1.9.0%EF%BC%8820250703%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811363) · 52 pages · DJI RoboMaster (organizer) · 2025

## Key points

- Two serial links, both 8 data bits, 1 stop bit, no parity: the regular link runs at 115200 baud from the User port of the power management module; the video link runs at 921600 baud from the video transmitter module.
- Packet layout: 5-byte header (0xA5 start byte, 2-byte data length, sequence number, CRC8), 2-byte command ID, data, then a CRC16 over the whole packet. Lookup tables and C functions for both checksums are in the appendix.
- Expect about 130 ms delay and under 1% packet loss in normal conditions, or about 200 ms and 3% on a poor arena network. DJI gives these figures as reference only.
- Key data for control code: 0x0201 (robot status and limits), 0x0202 (buffer energy and barrel heat; its first 8 bytes are reserved) and 0x0208 (projectile allowance) arrive at 10 Hz. 0x0207 reports muzzle speed after each shot.
- Some lengths in the command table (pages 7-9) do not match the detailed field tables: 0x0203 is listed as 16 bytes but its fields total 12, 0x0208 as 6 but 8, 0x0303 as 15 but 12, and 0x0307 as 103 but 105. Check the length in the received header before decoding.
- The damage message 0x0206 is judged locally on the robot and sent at once. The server decides whether damage really counts, so do not treat it as final.
- Robot interaction packets (0x0301) hold at most 112 bytes of content and share a 30 Hz limit across all sub-IDs. Receive limits per second are 3720 bytes for most robots and 5120 bytes for radar station and sentry.
- Operator screen drawing uses 0x0301 sub-IDs: 1, 2, 5 or 7 shapes per packet, or one text item of up to 30 bytes. There are 10 layers, and the origin is the bottom left of a 1920x1080 screen.
- Sentry (0x0120) and radar station (0x0121) decisions use request counters that may only go up. Remote purchases and double-vulnerability requests must rise by exactly 1 each time, or they are invalid.
- Map clicks (0x0303) are sent 5 times at 100 ms spacing, then the last one repeats at 1 Hz until the next click. Robot code must handle duplicates.
- Custom controller data to the robot (0x0302) is 30 bytes at up to 30 Hz over the video link. The return path 0x0309 is 30 bytes at up to 10 Hz and is not available in RMUL.
- Units differ between map messages: robot positions are in m, radar station reports (0x0305) in cm, and sentry paths (0x0307) in dm, with 49 step offsets after the start point.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Change log from V1.0 to V1.9.0 |
| 5-6 | Serial settings, packet format, link diagrams, delay and loss |
| 7-9 | Table of all command IDs, lengths, rates and directions |
| 9-14 | Match status, robot health, field events, penalties, darts |
| 14-19 | Robot status, heat, position, buffs, damage, shots, allowance |
| 19-22 | RFID buff points, dart commands, ground robot positions |
| 22-24 | Radar station marking, sentry and radar station status |
| 24-25 | Robot interaction packets: limits and sub-IDs |
| 25-31 | Drawing shapes and text on the operator screen |
| 31-33 | Sentry and radar station decision commands |
| 34-38 | Map commands, radar station positions, paths, custom messages |
| 39-41 | Video link: custom controller, mouse and keyboard data |
| 42-43 | Custom controller acting as mouse and keyboard |
| 44-49 | CRC8 and CRC16 tables and C code |
| 50-51 | Robot, operator client and server ID numbers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
