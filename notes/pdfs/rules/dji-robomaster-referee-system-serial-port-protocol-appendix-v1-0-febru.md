# DJI RoboMaster Referee System Serial Port Protocol Appendix V1.0 (February 2021)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811363 -->
<!-- section: rules/referee-system -->
<!-- about: DJI's 2021 referee system serial protocol: frame format, command IDs, data structures, client drawing and CRC code; superseded by later versions. -->

DJI's official spec for the serial link between the referee system and a robot's main controller, first issued 3 Feb 2021 for the 2021 season. It is old: later seasons changed commands and field layouts, so use the current protocol for a new robot and this one only to read 2021-era code.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/dc69c1b030b042ecb4948f440feb4c341764044222833/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E4%B8%B2%E5%8F%A3%E5%8D%8F%E8%AE%AE%E9%99%84%E5%BD%95%20V1.0%EF%BC%8820210203%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811363) · 34 pages · DJI RoboMaster (official) · 2021

## Key points

- Serial settings are 115200 baud, 8 data bits, 1 stop bit, no parity and no flow control.
- Each frame is a 5-byte header (start byte 0xA5, 2-byte data length, 1-byte sequence number, CRC8), a 2-byte command ID, the data, then a CRC16 over the whole frame. Fixed overhead is 9 bytes.
- For power and heat control, 0x0202 arrives at 50 Hz with chassis voltage (mV), current (mA), power (W), buffer energy (J) and heat for two 17 mm barrels and one 42 mm barrel. The buffer rises to 250 J for a ramp jump.
- 0x0201 arrives at 10 Hz with robot ID, level, HP, barrel cooling rates, heat and speed limits, chassis power limit, and whether the gimbal, chassis and shooter 24 V outputs are on.
- Event messages: 0x0206 gives the armor plate hit (0-4) and the cause of HP loss, such as overspeed, overheating or excess chassis power. 0x0207 gives projectile type, shooter ID, fire rate in Hz and muzzle speed in m/s after each shot.
- Robot-to-robot data uses 0x0301 with content IDs 0x0200-0x02FF, whose meaning teams define. A packet is at most 128 bytes, leaving 113 for content. Combined with custom controller data, each robot is capped at 5000 bytes of bandwidth.
- Operator screen drawing also uses 0x0301: 1, 2, 5 or 7 shapes per packet, or one text string of up to 30 bytes. Each shape takes 15 bytes, with layers 0-9 and nine color options. A robot can draw only on its own operator's client.
- Custom controller data (0x0302) allows 30 bytes of content at up to 30 Hz. Keyboard and mouse state (0x0304) comes through the video link module's own serial port at 30 Hz.
- The document contradicts itself in places. The 0x0301 limit is given as 10 Hz and as 30 Hz, 0x0208 as 1 Hz and as 10 Hz, and some byte offsets in the 0x0201 table do not add up. Check against real packets.
- Blue robot IDs are the red ID plus 100 (hero 1 and 101, sentry 7 and 107). The minimap structure on the last page uses a different list, with blue robots starting at 11, so do not mix the two.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Serial settings, frame format, command ID list |
| 6-9 | Match status, result, robot HP, dart and AI Challenge messages |
| 9-12 | Field events, supply station, referee warnings, dart countdown |
| 12-15 | Robot status, power and heat, position, buffs |
| 15-19 | Damage, shooting, remaining projectiles, RFID, dart client data |
| 19-21 | Robot-to-robot data, bandwidth limits, robot and client IDs |
| 21-26 | Drawing shapes and text on the operator client |
| 26-27 | Custom controller data |
| 27-28 | Minimap messages |
| 28-30 | Keyboard and mouse data over the video link |
| 30-33 | CRC8 and CRC16 example code in C |
| 34 | Minimap receive structure and its separate ID list |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
