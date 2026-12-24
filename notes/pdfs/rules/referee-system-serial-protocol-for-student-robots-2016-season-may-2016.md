# Referee system serial protocol for student robots, 2016 season (May 2016)

<!-- source: https://bbs.robomaster.com/article/2559 -->
<!-- section: rules/referee-system -->
<!-- about: Outdated 2016 referee system serial protocol: frame format, three data packets, UART settings and CRC8/CRC16 C code. -->

A 9-page protocol sheet dated 2016-05-19, posted as a notice, describing the data the referee system sends to student controllers. It is old: later seasons changed the frame header, command IDs and data layouts, so use it only for history or for reading 2016 code.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201605/19/094332jil6kkljqjtlo9jg.attach/%E8%A3%81%E5%88%A4_%E7%B3%BB%E7%BB%9F%E5%8D%8F%E8%AE%AE%E6%95%B4%E7%90%86%28%E5%AD%A6%E7%94%9F%E6%8E%A5%E5%8F%A3%29.pdf) · [Forum post](https://bbs.robomaster.com/article/2559) · 9 pages · 2016

## Key points

- Frame layout: 4-byte header, 2-byte command ID, n-byte data, 2-byte CRC16. The header is a fixed 0xA5 start byte, a 2-byte data length and a CRC8. No sequence number is listed.
- Serial settings are in a note on the last page: UART4, 115200 baud, 8 data bits, 1 stop bit, no parity, no flow control.
- Only three commands exist: 0x0001 match status, 0x0002 health change and 0x0003 live shooting data. All three carry information from the referee system to the robot.
- 0x0001 is sent at 50 Hz. It holds seconds left (counted from the three-minute countdown), remaining health, chassis output voltage and current as floats, small and large rune states, conveyor and landing pad states, and a 17-byte position block.
- 0x0002 packs two fields in one byte: the low 4 bits give the armor plate hit (front, left, back, right, two on top) and the high 4 bits give the cause. A 2-byte health change follows.
- Health change causes include armor hits, excess muzzle speed, excess fire rate, exceeding the power limit, an offline module, a foul and picking up a healing rune.
- 0x0003 holds four floats: speed (m/s) and fire rate (rounds/s) for the small projectile, then the same pair for the hero's golf ball projectile.
- The appendix has C code with lookup tables to compute, verify and append both checksums. CRC8 starts at 0xFF and CRC16 at 0xFFFF; the CRC16 is stored low byte first.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Frame layout, header fields and command list |
| 2-4 | 0x0001 match status fields and C structs |
| 4 | 0x0002 health change: plate IDs and causes |
| 4-5 | 0x0003 live shooting data |
| 6-7 | CRC8 table and functions |
| 7-9 | CRC16 table and functions |
| 9 | UART settings |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
