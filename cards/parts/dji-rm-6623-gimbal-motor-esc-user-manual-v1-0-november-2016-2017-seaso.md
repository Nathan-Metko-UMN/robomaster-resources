# DJI RM 6623 Gimbal Motor ESC User Manual V1.0 (November 2016, 2017 season)

<!-- source: https://bbs.robomaster.com/article/346276 -->
<!-- section: parts/escs-boards -->
<!-- about: DJI manual for the RM 6623 gimbal motor ESC: wiring, DIP switch IDs, CAN command and feedback frames, and calibration. -->

DJI's short manual for the RM 6623 ESC, the board that mounts on the RM 6623 brushless gimbal motor. It covers wiring, ID switches, the CAN protocol and calibration. It dates from November 2016, so check that this motor is still allowed under current rules before designing around it.

[Chinese PDF](https://bbs-web-static.robomaster.com/bbs-prod/8adb0609dba84c90974e29bdcb4f2cc2/RM2017_%206623%E4%BA%91%E5%8F%B0%E7%94%B5%E6%9C%BA%E7%94%B5%E8%B0%83%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E%E4%B9%A6%28V1.0%29%20.pdf) · [Forum post](https://bbs.robomaster.com/article/346276) · 10 pages · DJI RoboMaster (manufacturer) · 2017

## Key points

- The ESC runs field-oriented control on a 32-bit MCU and works with an absolute encoder. It closes only the current loop, so your main controller must run the speed and position loops and send a torque current command.
- Supply range is 15 to 26 V. The 8-pin cable carries both power and CAN: red is positive, black is negative, yellow is CANH, gray is CANL. A separate 14-pin cable carries the motor phases and Hall signals.
- DIP switch 1 connects the 120 ohm CAN termination resistor when ON. The bus needs two such resistors in total.
- DIP switches 2 to 4 set a binary number x from 0 to 7, with switch 2 as the highest bit and up meaning 1. The feedback CAN ID is 0x205 + x: yaw 0x205, pitch 0x206, roll 0x207, then 0x208 to 0x20C for the spare and four extra motors.
- Current commands use standard 8-byte frames, two bytes per motor, range -5000 to +5000. ID 0x1FF drives yaw, pitch, roll and the spare; ID 0x2FF drives the four extra motors. The first two motors take the high byte first. The page 8 table appears to list the low byte first for the last two, so test this.
- Feedback arrives at 1 kHz, high byte first: bytes 0-1 are rotor angle (0 to 8191), bytes 2-3 measured torque current (-13000 to 13000), bytes 4-5 the commanded current. Bytes 6-7 are empty.
- To calibrate, send an 8-byte frame to ID 0x3F0 with the character 'c' in byte 0; the other bytes do not matter. Do it with no load. The motor draws about 2 A and stalls for about 6 s before finishing.
- Motors are calibrated at the factory. The manual is inconsistent on when to repeat this: page 8 says after changing the motor or the ESC, page 9 says only after changing the motor. If repeated calibration does not help, it advises replacing the motor.
- The green LED shows the ID, but the manual gives two different rules: N blinks per second for ID N (page 4), or x + 1 quick blinks every 1.5 s (page 6). Confirm the ID from the CAN feedback instead.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Connectors, cable colors, supply voltage and LED |
| 4-5 | Wiring steps and connection diagram |
| 6 | DIP switch ID settings and feedback CAN IDs |
| 7-8 | Current command frames |
| 8-9 | Calibration command and advice |
| 9 | Feedback frame format and value ranges |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
