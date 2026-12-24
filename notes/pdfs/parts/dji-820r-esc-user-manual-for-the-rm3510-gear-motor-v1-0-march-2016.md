# DJI 820R ESC user manual for the RM3510 gear motor (V1.0, March 2016)

<!-- source: https://bbs.robomaster.com/article/2383 -->
<!-- section: parts/escs-boards -->
<!-- about: Official 2016 manual for DJI's 820R ESC and RM3510 motor: wiring, calibration, ID switches, LEDs and CAN protocol. -->

DJI's short official manual for the 820R, a FOC ESC that drives the RM3510 gear motor on a chassis. It covers wiring, calibration, DIP switch IDs and CAN frames. The file name says v1.4 but the cover says V1.0, March 2016. Check current season rules and parts lists before relying on this hardware.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201604/14/111346p68p76fkqt0tbtm6.attach/820R%20%E7%94%B5%E8%B0%83v1.4.pdf) · [Forum post](https://bbs.robomaster.com/article/2383) · 8 pages · DJI (manufacturer) · 2016

## Key points

- Power and wiring: 12-36 V input through an XT30 plug from the center adapter board. Match the red, yellow and black phase leads by color, and connect the separate Hall cable. On the CAN lead, red is CANH and black is CANL.
- DIP switches 1-3 set the device ID in binary, with switch 1 as bit 0 and ON as 1. IDs 1-4 are usable, 5-7 are reserved, and 0 triggers motor calibration.
- DIP switch 4 connects the built-in 120 ohm CAN termination resistor when ON. The bus needs two such resistors in total.
- Calibrate on first use or after changing the motor: set switches 1-3 OFF and power up with no load, since the motor turns both ways by itself. Repeated single beeps mean success, double beeps mean failure. Then set the real ID.
- If calibration fails, check the wiring and repeat. After several failures the manual suggests replacing the motor.
- Command frame: CAN at 1 Mbps, standard data frame, ID 0x200, 8 bytes. Each ESC from ID 1 to 4 takes two bytes in order, high byte first, as a signed current value from -32768 to 32767.
- Feedback frame: ID 0x200 plus the device ID (0x201-0x204), sent at 1 kHz. Bytes 0-1 are mechanical angle (0-8191), bytes 2-3 are speed in RPM, both high byte first. Bytes 4-7 are unused.
- LEDs: VCC solid red is power; SYS solid green is normal and fast flashing is an error; RPM flashes faster with speed; ID flashes N times per second for ID N, and flashes fast for ID 0.
- Mount with foam double-sided tape or the supplied holder, which takes two M3 screws. Firmware updates go through the Micro USB port with DJI's RM ESC assistant program on a PC.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Ports, LEDs and connectors |
| 4 | Disclaimer and product introduction |
| 5 | Mounting, holder dimensions and wiring diagram |
| 6 | Motor calibration and DIP switch settings |
| 7 | CAN command and feedback frames |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
