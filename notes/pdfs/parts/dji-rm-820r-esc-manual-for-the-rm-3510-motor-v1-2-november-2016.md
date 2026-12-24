# DJI RM 820R ESC manual for the RM 3510 motor (V1.2, November 2016)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811039 -->
<!-- section: parts/escs-boards -->
<!-- about: DJI manual for the 2016 RM 820R ESC and RM 3510 motor: wiring, calibration, DIP switch IDs, LED codes and CAN frames. -->

DJI's two-page manual for the RM 820R, the FOC ESC paired with the RM 3510 gearmotor for chassis drive. It covers wiring, calibration, DIP switch IDs and the CAN protocol. It dates from November 2016, so check current parts rules before using this ESC in a match.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/decc260c14ef4c25921e88a7e2fee29a1760869175731/RoboMaster%20820R%20%E7%94%B5%E8%B0%83%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811039) · 2 pages · DJI RoboMaster (manufacturer)

## Key points

- Power: 15 to 30 V input through an XT30 plug, normally fed from the center board, which also carries the CAN connection. The red CAN wire is CANH and the black one is CANL.
- Motor wiring: match the red, yellow and black phase leads by color, then connect the separate Hall cable, which powers the motor's Hall sensors and returns their signals.
- Calibrate on first use or after a motor swap: set DIP switches 1 to 3 to OFF and power up with no load. The motor turns both ways by itself. Repeated single beeps mean success; repeated double beeps mean failure, so check the wiring and retry.
- If calibration keeps failing, DJI suggests replacing the motor.
- Device ID: DIP switches 1, 2 and 3 are bits 0, 1 and 2. IDs 1 to 4 are valid and give feedback frames 0x201 to 0x204. ID 0 only triggers calibration, and 5 to 7 are reserved.
- Switch 4 set to ON connects the built-in 120 ohm CAN terminator. The bus needs two terminators in total.
- Command frame: CAN at 1 Mbps, standard data frame 0x200, 8 bytes. Each ESC from 0x201 to 0x204 takes one 16-bit current value in order, high byte first, range -32768 to 32767.
- Feedback frame: sent at 1 kHz. Bytes 0-1 hold the mechanical angle (0 to 8191) and bytes 2-3 the speed in RPM, both high byte first. Bytes 4-7 are empty, so there is no current or temperature reading.
- LEDs: steady red VCC means powered; steady green SYS means normal and fast blinking means an error. RPM blinks faster with speed, and ID blinks N times per second for device N.
- Mounting: foam double-sided tape, or the included bracket with two M3 screws. Firmware is updated over Micro USB with DJI's RM ESC assistant program on a PC.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Ports, LEDs, power input, CAN wiring and DIP switch overview |
| 2 | Mounting, wiring steps, calibration, device IDs and CAN frame formats |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
