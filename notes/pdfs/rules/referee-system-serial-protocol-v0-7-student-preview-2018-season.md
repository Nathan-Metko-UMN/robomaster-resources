# Referee System Serial Protocol v0.7, student preview (2018 season)

<!-- source: https://bbs.robomaster.com/article/4419 -->
<!-- section: rules/referee-system -->
<!-- about: Preview v0.7 of the 2018 referee system serial protocol: frame format, command IDs, data fields and send rates. -->

Preview of the 2018 referee system serial protocol, v0.7, posted for student teams in April 2018. It lists frame format, command IDs, C structs and who sends each packet. It is old: later seasons changed the protocol, so use it only to read 2018-era firmware.

[Chinese Word file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201804/03/171245y0x00hsx9370vf73.attach/%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E8%BE%93%E5%87%BA%E6%95%B0%E6%8D%AE%E6%A0%BC%E5%BC%8F%E5%8F%8A%E7%AD%96%E7%95%A5v0.7.docx) · [Forum post](https://bbs.robomaster.com/article/4419) · 2018

## Key points

- Frame layout: 5-byte header, 2-byte command ID, n-byte data, then a 2-byte CRC16 over the whole frame. The header holds start byte 0xA5, a 2-byte data length, a 1-byte sequence number and a CRC8 of the header.
- 0x0001 (8 bytes, 10 Hz) carries stage time left in seconds, match stage 0-5, robot level, current HP and maximum HP. Stage 4 means the match is running.
- 0x0002 (1 byte, sent on damage) packs the armor plate ID in the low 4 bits and the cause in the high 4 bits. Since v0.5 the only causes are armor hits and a module going offline.
- 0x0003 (6 bytes, sent per shot) gives projectile type (1 = 17 mm, 2 = 42 mm), fire rate in rounds per second and muzzle speed in m/s as a float.
- 0x0004 (20 bytes, 50 Hz, standard matches only) gives chassis voltage, current, power and power buffer as floats, then 17 mm and 42 mm barrel heat as 16-bit integers. The buffer's unit is printed as watts.
- 0x0005 (2 bytes, 10 Hz while an RFID card is detected) reports card type and index, covering buff, healing, cooling, bunker and resource island cards. 0x0006 sends the result once: 0 draw, 1 red win, 2 blue win.
- 0x0007 (2 bytes, sent when any buff changes) is a bit mask covering healing, power rune status for both sides, faster cooling and several defense buffs. v0.7 corrected 0x0005 and 0x0007 to match the rules.
- 0x0008 (16 bytes, 50 Hz) gives x, y and z in meters and barrel yaw in degrees as four floats. v0.6 added it and removed position from 0x0001, so parsers written for earlier drafts will not match.
- 0x0100 lets a team show three floats and one mask byte on the operator screen, limited to 10 Hz. 0x0101 (64 bytes up) and 0x0102 (32 bytes down) pass custom data to and from the AI control side at up to 50 Hz, for ICRA only.
- A source table shows that the match server sends 0x0006, 0x0007 and 0x0102, teams send 0x0100 and 0x0101, and the main controller sends the rest. The closing section on data volume has no readable content in the extracted text.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
