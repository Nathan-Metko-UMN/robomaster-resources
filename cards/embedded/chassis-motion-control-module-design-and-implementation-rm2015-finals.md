# Chassis Motion Control Module: Design and Implementation (RM2015 Finals Report, Issue 10)

<!-- source: https://bbs.robomaster.com/article/1059 -->
<!-- section: embedded/chassis-control -->
<!-- about: RM2015 student report on a mecanum chassis controller: main board circuits, DBUS decoding, yaw rate PID, Kalman filter and six debugging cases. -->

Student technical report from the RM2015 finals showcase (team not named) on a mecanum chassis: STM32F405 main board, remote decoding, PID and Kalman filtering. The authors say some parts were still only designs when they wrote it. It is from 2015, so check hardware, protocol and rules against current documents.

[Chinese Word file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/09/114836c9h7x3a23uhf2iae.attach/2%EF%BC%8C%E6%88%98%E8%BD%A6%E8%BF%90%E5%8A%A8%E6%8E%A7%E5%88%B6%E6%A8%A1%E5%9D%97%E7%9A%84%E8%AE%BE%E8%AE%A1%E4%B8%8E%E5%AE%9E%E7%8E%B0.docx) · [Forum post](https://bbs.robomaster.com/article/1059) · 2015

## Key points

- Control chain: remote command gives Vx, Vy and Wz; a gyro PID corrects Wz; inverse kinematics turns the three into four wheel speeds; each wheel then runs its own encoder speed PID, with motor commands sent over CAN.
- The robot would not drive straight because the ideal mecanum model ignores an off-center mass and uneven wheel loads from the gimbal and battery. The chosen fix was closed-loop yaw rate control with the gyro.
- Chassis-follow design: the gimbal yaws first and the chassis turns to match. Since yaw motor angle equals gimbal angle minus chassis angle, the gimbal must counter-rotate while the chassis catches up.
- Power: an MP2482 buck converter (up to 5 A) makes 5 V from 24 V, with a 7.68k lower feedback resistor against 40.2k. An SPX5205 regulator then makes 3.3 V.
- MCUs kept shorting internally after some use. An oscilloscope showed tall spikes on the MCU supply; the existing 3.3 V decoupling capacitors were not enough, and adding tantalum capacitors stopped the failures.
- CAN worked with wheels in the air but hung on the ground, stuck at CAN_TxStatus_NoMailBox. They blamed high motor current and re-initialize CAN when it happens, which is a workaround and not a root-cause fix.
- New boards with no CAN link were mostly fixed by resoldering the MCU and the crystal, since a bad crystal shifts the baud rate. Some boards still failed and needed parts replaced. The report names two CAN chips, TJA1040 in one section and SN65HVD232 in another, so check the schematics.
- Remote link: DBUS at 100 kbps, 8 data bits, even parity, an 18-byte frame about every 7 ms. The signal is inverted relative to normal UART, so a transistor inverter sits before the MCU pin. DMA receive code is included; it decodes the first 16 bytes.
- Updating the remote's firmware when the PC tool prompted for it stopped it sending correct data. It had to go back to DJI to be reflashed.
- The appendix has two main board schematics and short C code for remote decoding, an incremental PID and a two-state angle and gyro-bias Kalman filter that uses the accelerometer angle as its measurement.
- The team admits that unstable hardware used up most of its software time. Wheel speed decomposition came just before the match, and angle PID, Kalman filtering and fuzzy PID are listed as ideas that lost out, so treat those sections as design, not proven results. Their lesson is to fix hardware first.
- They wrote a C# PC program that sends PID gains to the main board over Wi-Fi, so gains can be tuned while the robot is driving.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
