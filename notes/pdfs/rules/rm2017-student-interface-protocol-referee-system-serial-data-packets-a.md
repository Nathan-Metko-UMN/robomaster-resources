# RM2017 student interface protocol: referee system serial data packets (April 2017)

<!-- source: https://bbs.robomaster.com/article/3222 -->
<!-- section: rules/referee-system -->
<!-- about: Layouts of the four 2017 referee system data packets: match progress, HP changes, shooting data and field status. -->

Byte layouts and C structs for four data packets the referee system sent to team robots in the 2017 season, from the RM2017 software update post. It is old: later seasons changed the protocol and the rules, so use it only to read 2017-era code or logs.

[Chinese Word file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201710/26/175402geturlct4xvtjo5z.attach/%E5%AD%A6%E7%94%9F%E6%8E%A5%E5%8F%A3%E5%8D%8F%E8%AE%AE.docx) · [Forum post](https://bbs.robomaster.com/article/3222) · 2017

## Key points

- Packet 0x0001, match progress, is sent at 50 Hz and is 35 bytes: time left in seconds (counted from the start of the 3-minute preparation), robot HP, chassis voltage (V) and current (A), a 17-byte position block, and remaining energy.
- Remaining energy is a float with a full value of 60 J, at offset 31 of packet 0x0001. Chassis voltage is at offset 6 and current at offset 10. There is no power field, so power has to be calculated from those two.
- The position block is one flag byte plus four floats: x, y, z and compass heading. The document gives no units or coordinate frame for them.
- Packet 0x0002 is sent after each HP change. The high 4 bits of the first byte give the cause, and a uint16 gives the amount. If the cause is armor damage, the low 4 bits give the plate hit: 0 front, 1 left, 2 rear, 3 right, 4 and 5 top.
- HP change codes: 0x0 small projectile, 0x1 golf ball, 0x2 collision, 0x3 excess muzzle speed, 0x4 excess fire rate, 0x5 power over limit, 0x6 module offline, 0x7 ordinary foul. Healing codes: 0xA landing pad, 0xB engineer self-recovery, 0xC healing card.
- Packet 0x0003 is sent after each shot and holds four floats: muzzle speed (m/s) and fire rate (rounds/s) for the small projectile, then the same pair for the hero's golf ball.
- Packet 0x0004, field status, is sent at 2 Hz and packs into 12 bytes: own color (0 red, 1 blue), base invincibility, heroes on the resource island, landing pads, six capture pillars, ammo loading state and amounts, two power runes, and defense buff percent.
- Watch for slips in the text: the 0x0001 struct uses a type named tStudentGpsData, but the defined type is tStudentLocData. The second power rune is listed as bits 3 to 7, while the struct gives each rune 4 bits.
- The file covers only these four payloads. It does not give the frame header, checksum, baud rate or any robot-to-referee upload packet, so it is not enough on its own to write a parser.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
