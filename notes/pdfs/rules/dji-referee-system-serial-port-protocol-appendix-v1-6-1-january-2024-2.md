# DJI Referee System Serial Port Protocol Appendix V1.6.1 (January 2024, 2024 season)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811363 -->
<!-- section: rules/referee-system -->
<!-- about: Official DJI referee system serial protocol V1.6.1 (January 2024): frame format, command IDs, data structs, custom UI drawing, sentry and radar commands, and CRC code. -->

DJI's official spec for the serial data robots exchange with the referee system, version 1.6.1 dated 2024-01-22. It is an old version: field, buff and command details follow 2024-era rules, so check the current season's protocol before writing code.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7009c599c01441618d1600bbe1115b3c1764044408844/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E4%B8%B2%E5%8F%A3%E5%8D%8F%E8%AE%AE%E9%99%84%E5%BD%95%20V1.6.1%EF%BC%8820240122%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811363) · 43 pages · DJI RoboMaster (official) · 2024

## Key points

- Serial settings are 115200 baud, 8 data bits, 1 stop bit, no parity, no flow control. A frame is a 5-byte header (0xA5, 2-byte length, sequence, CRC8), 2-byte command ID, data, then CRC16 over the whole packet.
- There are two links. The normal link uses the User serial port on the power management module; the video link delivers custom controller and keyboard/mouse data from the serial port of the video transmitter on the robot.
- Expect about 130 ms delay and under 1% packet loss normally, and about 200 ms and 3% loss when the venue network is poor. DJI says measured values may contain errors and are for reference only.
- For power and heat control, 0x0202 arrives at 50 Hz with chassis voltage (mV), current (mA), power (W), buffer energy (J) and barrel heat for two 17 mm and one 42 mm shooter. Limits, cooling rate and HP come in 0x0201 at 10 Hz.
- 0x0207 is sent after each shot with projectile type, shooter ID, fire rate (Hz) and muzzle speed (m/s). 0x0208 gives the remaining 17 mm and 42 mm projectile allowance and gold coins at 10 Hz.
- Robot interaction (0x0301) carries at most 113 bytes of content and 10 Hz in total across all sub-commands. Receive limits per second are 3720 bytes for most robots and 5120 bytes for the radar station and sentry.
- Custom UI drawing also uses 0x0301: 1, 2, 5 or 7 shapes per packet, or one text item of up to 30 bytes, on layers 0-9. The screen is 1920x1080 with the origin at bottom left; a font size to line width ratio of 10:1 is advised.
- Sentry decisions (0x0120) cover revival, paid instant revival, and buying ammo or HP. The ammo total may only increase, and remote-purchase counters must rise by exactly 1. Commands run from low bits to high, and one that cannot be processed blocks the rest.
- The radar station can plot opponents on the team minimap (0x0305, up to 10 Hz) and request double vulnerability (0x0121). It holds at most 2 chances; a request made while one is active takes effect after it ends.
- Custom controllers have two routes: 30 bytes of free data to the robot at up to 30 Hz (0x0302), or simulated keyboard and mouse input to the operator client (0x0306). A simulated click needs three frames: released, pressed, released.
- V1.6.1 revised 0x0101, 0x0201, 0x0203, 0x0209, 0x020A and 0x0303 and fixed wrong data lengths and structs. V1.6 (November 2023) added 0x020D, 0x020E and 0x0308, so older parsers need checking.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Change log, V1.0 to V1.6.1 |
| 4-5 | Serial settings, frame format, the two links, latency |
| 5-7 | Table of all command IDs, rates, senders and receivers |
| 8-13 | Match status, HP, field events, penalties, dart data |
| 13-17 | Robot status, power and heat, position, buffs, damage, shots, ammo |
| 17-21 | RFID, dart commands, ally positions, radar and sentry status |
| 21-22 | Robot interaction format, sub-commands and bandwidth limits |
| 22-27 | Custom UI drawing: shapes, colors, layers, text |
| 27-29 | Sentry and radar decision commands |
| 30-33 | Minimap commands, radar plots, sentry paths, custom messages |
| 34-35 | Video link: custom controller and keyboard/mouse data |
| 36 | Simulated keyboard and mouse input to the client |
| 37-40 | CRC8 and CRC16 sample C code |
| 41-42 | Robot, client and server ID numbers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
