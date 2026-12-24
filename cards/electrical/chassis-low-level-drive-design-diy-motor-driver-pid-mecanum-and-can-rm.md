# Chassis low-level drive design: DIY motor driver, PID, mecanum and CAN (RM2015 report)

<!-- source: https://bbs.robomaster.com/article/1059 -->
<!-- section: electrical/motor-drivers -->
<!-- about: RM2015 report on a self-made 24 V brushed motor driver board, with wheel speed PID, mecanum kinematics, and fixes for burnt MCUs and CAN faults. -->

Technical report from an unnamed RM2015 team, shared by the organizers in October 2015. It covers a self-made brushed motor driver board, wheel speed PID, mecanum kinematics and CAN debugging. It is old: check motor, power and voltage choices against current rules.

[Chinese Word file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/09/114817x040wzp92x0u552c.attach/1%EF%BC%8C%E6%88%98%E8%BD%A6%E5%BA%95%E5%B1%82%E9%A9%B1%E5%8A%A8%E8%AE%BE%E8%AE%A1.docx) · [Forum post](https://bbs.robomaster.com/article/1059) · 2015

## Key points

- The board drives a Maxon RE35 brushed motor (24 V, 0.169 A no-load, 41.1 A stall, 7000 rpm rated). It uses an STM32F103 with PWM, encoder timer inputs, CAN, UART, SWD and one ADC channel for current.
- H-bridge choice: two BTN7971 half-bridge chips are simple, but the team cites about 10 mOhm internal resistance and thermal shutdown under PID. They chose PSMN1R8 N-MOSFETs (1.5 mOhm, 100 A) with IRS21867S gate drivers.
- Current sensing uses a 0.01 Ohm shunt and an LMV611 op-amp with a gain of 60. The assumed fault level is 5 A, or 50 mV. Op-amp offset of 1-4 mV means the MCU can read up to about 0.3 V at zero current.
- Power tree: two MP2451 switching converters make 18 V for the gate drivers and 5 V for the encoder from 24 V. An SPX5205 regulator then makes 3.3 V from the 5 V rail, which avoids the heat of a direct 24 V to 3.3 V linear drop.
- Main failure: boards worked with an unloaded motor but kept burning MCUs once mounted on the robot. Replacing MCUs by hand did not help. They measured periodic pulses up to 60 V at the motor output, and soldering discharge tubes (surge protectors) there fixed it.
- Very small parts made hand soldering slow and unreliable, and a finer iron tip helped only a little. Solder paste through a stencil plus a reflow oven was several times faster and gave cleaner boards.
- Without wheel speed control the robot would not drive straight, because each motor saw a different load. They tune for quick acceleration without large current spikes, and for speed recovery under load.
- Treat the PID code sample with care. The text says incremental PID, but the code sums the error like a positional controller and never declares that sum. The D term multiplies an old error, not a difference. Gains are P 3.0, I 0, D 0.05.
- CAN debugging: loopback mode passed, which pointed to hardware outside the MCU. Error code 0x30 meant no acknowledge and 0x50 a bit error. Missing termination resistors were one fault found, but fitting them was not enough.
- CAN only became mostly reliable after they reversed the transceiver chip on the board and cut the bit rate to 100 kbit/s. The root cause is not explained, so read this as a workaround, not a design to copy.
- The mecanum section derives the inverse kinematics for 45 degree rollers. The team saw real speed differ from theory, blamed roller angle error, and suggests calibrating that angle.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
