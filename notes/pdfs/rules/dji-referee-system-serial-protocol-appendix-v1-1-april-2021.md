# DJI Referee System Serial Protocol Appendix V1.1 (April 2021)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811363 -->
<!-- section: rules/referee-system -->
<!-- about: DJI's 2021 referee system serial protocol: frame format, command IDs, data structs, operator graphics, minimap, video link input and CRC code. -->

DJI's official 2021 appendix defining the serial packets robots exchange with the referee system, operator client, custom controller and video link. It is old: use it to read 2021-era firmware, and take the current season's protocol for new code, since command IDs and layouts may differ.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/20aa69433e6144309500a81e6397fb971764044245055/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E4%B8%B2%E5%8F%A3%E5%8D%8F%E8%AE%AE%E9%99%84%E5%BD%95%20V1.1%EF%BC%8820210419%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811363) · 35 pages · DJI · 2021

## Key points

- Serial settings are 115200 baud, 8 data bits, 1 stop bit, no parity, no flow control.
- Each frame is a 5-byte header (start byte 0xA5, 2-byte data length, sequence number, CRC8), a 2-byte command ID, the data, then a CRC16 over the whole packet. That makes 9 bytes of overhead.
- For power and heat control, 0x0202 arrives at 50 Hz with chassis voltage (mV), current (mA), power (W), buffer energy (J) and heat for each barrel. The buffer rises to 250 J for a ramp jump.
- 0x0201 arrives at 10 Hz with robot ID, level, HP, cooling rate, heat limit and muzzle speed limit per barrel, the chassis power limit, and whether the gimbal, chassis and shooter outputs have 24 V.
- Event packets: 0x0206 reports which armor plate was hit or why HP was lost (module offline, muzzle speed, barrel heat or chassis power over the limit, collision). 0x0207 reports projectile type, shooter ID, fire rate in Hz and muzzle speed in m/s after each shot.
- Robot-to-robot data uses 0x0301 with content IDs 0x0200-0x02FF, which teams define themselves. A packet is at most 128 bytes, leaving 113 for content, and sender and receiver IDs must be valid.
- Robot IDs are 1-9 for red and 101-109 for blue. Operator client IDs are 0x0101-0x0106 for red and 0x0165-0x016A for blue. A robot can only draw graphics on its own operator's client.
- The 0x0301 rate limit is inconsistent: the command table and the content ID notes say 10 Hz, while the section 4 text says up to 30 Hz each way. Combined traffic with custom controller data is capped at 5000 bytes. 10 Hz is the safer design limit.
- Custom operator graphics also go through 0x0301: draw 1, 2, 5 or 7 shapes per packet, or a text string of up to 30 bytes. Each shape takes 15 bytes, there are 10 layers (0-9), and the suggested font size to line width ratio is 10:1.
- Custom controller data (0x0302) allows 30 bytes of content at up to 30 Hz. Keyboard and mouse state (0x0304) is 12 bytes at 30 Hz and comes out of the video link module's own serial port.
- The radar station can put robot positions on teammates' minimap with 0x0305, at up to 10 Hz. Targets with x or y out of bounds are not shown.
- The C listings include full CRC8 and CRC16 tables with check and append functions. Struct code has typos such as 'uint16_6' and stray spaces in names, so it will not compile as pasted.
- Other conflicts to watch: 0x0205 is listed as 3 bytes but its struct holds 1, and 0x0208 is given as both 1 Hz and 10 Hz. Page 35 has a stray struct with a different ID list (blue robots 11-17), which disagrees with the main text.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Serial settings, frame format, command ID list with lengths and rates |
| 6-8 | Match status, result, robot HP, dart launch status |
| 8-9 | AI Challenge zone status |
| 9-12 | Field events, supply station, referee warnings, dart countdown |
| 12-14 | Robot status, power and heat |
| 14-18 | Position, buffs, damage, shooting, projectiles left, RFID |
| 18-19 | Dart client commands |
| 19-20 | Robot-to-robot data limits, robot and client IDs |
| 21-26 | Custom operator graphics and text |
| 26-27 | Custom controller data |
| 27-28 | Minimap commands and radar positions |
| 28-30 | Keyboard and mouse data over the video link, connector pin order |
| 30-34 | CRC8 and CRC16 tables and C code |
| 35 | Stray minimap struct and conflicting robot ID list |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
