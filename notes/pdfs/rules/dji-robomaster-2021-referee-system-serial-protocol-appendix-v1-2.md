# DJI RoboMaster 2021 Referee System Serial Protocol Appendix, V1.2

<!-- source: https://bbs.robomaster.com/article/8280 -->
<!-- section: rules/referee-system -->
<!-- about: Official 2021 referee system serial protocol: frame format, command IDs, data structs, custom UI drawing, minimap data and CRC code. -->

DJI's official 2021 season spec for the serial link between the referee system and a robot's main controller, revised 30 April 2021. It is old: later seasons changed the protocol, so use it to read 2021-era firmware and take IDs and structs for new code from the current version.

[Chinese PDF](https://rm-static.djicdn.com/tem/17348/RoboMaster%202021%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E4%B8%B2%E5%8F%A3%E5%8D%8F%E8%AE%AE%E9%99%84%E5%BD%95%20V1.2%EF%BC%8820210430%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/article/8280) · 34 pages · DJI RoboMaster (official) · 2021

## Key points

- Link settings: UART at 115200 baud, 8 data bits, 1 stop bit, no parity, no flow control.
- Each frame is a 5-byte header (0xA5 start byte, 2-byte data length, sequence number, CRC8), a 2-byte command ID, the data, then a CRC16 over the whole frame. That is 9 bytes of overhead.
- For power and heat control, 0x0202 arrives at 50 Hz with chassis voltage (mV), current (mA), power (W), buffer energy (J) and heat for each barrel. The buffer rises to 250 J after a ramp jump.
- 0x0201 at 10 Hz gives robot ID, level, HP, barrel cooling rate, heat limit, muzzle speed limit, chassis power limit, and whether the gimbal, chassis and shooter 24 V outputs are on.
- 0x0207 reports projectile type, shooter ID, firing rate (Hz) and measured muzzle speed (m/s) after each shot. 0x0206 reports which armor plate was hit or why HP was lost, such as overheating or excess chassis power.
- Robot-to-robot messages and custom operator UI share 0x0301: at most 113 bytes of content and 10 Hz in total across all content IDs. Teams may define their own IDs from 0x0200 to 0x02FF for messages between their robots.
- Custom UI drawing sends 1, 2, 5 or 7 shapes per packet, or one text string of up to 30 bytes. Each shape takes 15 bytes, with 10 layers (0-9) and 9 color options. DJI suggests a font size to line width ratio of 10:1.
- A robot can only draw on its own operator's client, and the sender and receiver IDs are checked. Client IDs are 0x0101-0x0106 for red and 0x0165-0x016A for blue.
- Custom controller data uses 0x0302, up to 30 bytes at 30 Hz. Keyboard and mouse state uses 0x0304 at 30 Hz and comes out of the video link module's serial port, not the referee system's usual one.
- Radar stations send target robot ID and x, y in meters on 0x0305 at up to 10 Hz. All friendly operators see the point on their minimap; out-of-range coordinates are not shown.
- Check the text before copying code. Struct listings contain typos, 0x0208 is listed at 1 Hz in one table and 10 Hz in another, and page 34 has a leftover struct with robot IDs that conflict with the main list.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Serial settings and frame format |
| 4-5 | Command ID list with lengths and rates |
| 6-8 | Match status, result and robot HP |
| 8-9 | AI Challenge zone status |
| 9-11 | Field events, supply station, warnings, dart countdown |
| 11-14 | Robot status, power and heat, position |
| 14-17 | Buffs, damage, shooting, remaining projectiles, RFID |
| 17-18 | Dart client commands |
| 18-20 | Robot-to-robot messages, robot and client IDs |
| 20-26 | Custom UI drawing: shapes, layers, colors, text |
| 26 | Custom controller data |
| 26-27 | Minimap commands and radar station data |
| 27-29 | Keyboard and mouse data over the video link, UART wiring figure |
| 30-33 | CRC8 and CRC16 example code with tables |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
