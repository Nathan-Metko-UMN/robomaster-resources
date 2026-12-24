# DJI HG900 ESC CAN protocol guide (driver for the EC60 gimbal motor)

<!-- source: https://bbs.robomaster.com/article/9622 -->
<!-- section: embedded/drivers -->
<!-- about: CAN command and feedback frame layout, IDs and value ranges for DJI's HG900 driver board, used with the EC60 gimbal motor. -->

Two-page DJI RoboMaster sheet giving the CAN message layout of the HG900 driver board, shared in a post about the EC60 brushless gimbal motor. Posted 2024-03-06; the sheet itself is undated.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202403/06/080906kuu2g4w77ugwun5y.attach/HG900%E7%94%B5%E8%B0%83%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/article/9622) · 2 pages · DJI RoboMaster

## Key points

- The board closes only the current loop. Your main controller must run the speed or position loop and send its output over CAN as a torque (current) command.
- On a two-axis gimbal the pitch board has ID 0x201 and the yaw board 0x203. ID 0x202 also has a slot in the command frame, but the sheet gives it no axis.
- Command frame: standard data frame, ID 0x200, 8 bytes. Bytes 0-1 drive 0x201, bytes 2-3 drive 0x202, bytes 4-5 drive 0x203, high byte first; bytes 6-7 are unused. Command range is -5000 to +5000.
- Feedback frame: each board sends a standard 8-byte frame under its own ID (0x201 to 0x203) at 1 kHz.
- Feedback bytes, high byte first: 0-1 mechanical angle (0 to 8191), 2-3 measured torque current (-13000 to 13000), 4-5 commanded torque current, 6 Hall state (1 to 6), 7 unused.
- Not covered: physical units for the current values, CAN bit rate, wiring and ID setup. For the connectors it points to the separate gimbal brushless motor manual.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Axis IDs, control split and command frame 0x200 |
| 2 | Feedback frame layout, 1 kHz rate and value ranges |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
