# DJI RoboMaster 6623 ESC User Manual, V1.2 (September 2017)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811044 -->
<!-- section: parts/escs-boards -->
<!-- about: Official DJI manual for the 6623 gimbal motor ESC, with wiring, DIP switch IDs, CAN command and feedback frames, and calibration. -->

DJI's official short manual for the 6623 ESC, the driver board that mounts on the 6623 brushless gimbal motor. It covers ports, ID switches, CAN messages and calibration. The document dates from 2017, so check current season rules and parts lists before planning a robot around it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/b12a47e445be413a9c2fd3ff8863376c1760882344836/RoboMaster%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%206623%20%E7%94%B5%E8%B0%83%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8C.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811044) · 10 pages · DJI RoboMaster (official)

## Key points

- The ESC uses a 32-bit MCU with field-oriented control (FOC) and a high-precision absolute encoder. It is built specifically for the 6623 motor in robot gimbals.
- Supply range is 15 to 26 V. Power and CAN share one 8-pin cable: red is positive, black negative, yellow CANH, gray CANL. A separate 14-pin port carries the motor phases and Hall lines.
- DIP switch 1 connects the 120 ohm CAN terminator when ON; the bus needs two terminators in total. Switches 2 to 4 set a binary value x from 0 to 7, with switch 2 as the most significant bit and up meaning 1.
- Feedback CAN ID is 0x205 + x: yaw 0x205, pitch 0x206, roll 0x207, reserved 0x208, and four extra drives at 0x209 to 0x20C.
- The ESC closes only the current loop. Your main controller must run the speed and position loops and send the result as a torque current command.
- Send commands in standard 8-byte frames: ID 0x1FF for yaw, pitch, roll and reserved, 0x2FF for the four extra drives. Each drive takes two bytes in that order, high byte first, with a range of -5000 to +5000.
- Feedback arrives at 1 kHz, high byte first: bytes 0-1 mechanical angle (0 to 8191), bytes 2-3 measured torque current (-13000 to 13000), bytes 4-5 commanded torque current. Bytes 6-7 are empty.
- To calibrate, send ID 0x3F0 with the character 'c' in byte 0 and no load on the motor. It draws about 2 A and stalls for about 6 s. If repeated attempts fail, DJI suggests replacing the motor.
- The manual is inconsistent on when to calibrate: one passage says after changing the motor or the ESC board, while a later note says only after changing the motor. Motors ship already calibrated.
- The LED description also conflicts: page 4 says N blinks per second for device ID N, while page 6 says x + 1 quick blinks every 1.5 s. Confirm the ID from the CAN feedback instead.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Ports, wire colors, supply voltage and LED |
| 4-5 | Connecting the ESC to the motor and main controller |
| 6-7 | DIP switches, device IDs and CAN terminator |
| 7-8 | Current command frames |
| 8-9 | Motor calibration command and notes |
| 9 | Feedback frame, value ranges and 1 kHz rate |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
