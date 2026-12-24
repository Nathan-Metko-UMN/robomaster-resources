# DJI RoboMaster M3508 P19 Brushless DC Gear Motor User Guide, V1.0 (August 2017)

<!-- source: https://github.com/Thuha77/CANBot-UDP-RoboMaster-M3508 -->
<!-- section: parts/motors -->
<!-- about: Official DJI manual for the M3508 gear motor with ratings, load curves, motor constants, mounting dimensions and C620 wiring, in English and Chinese. -->

DJI's official manual for the M3508 gear motor, version 1.0 from August 2017. It gives wiring, mounting dimensions, load curves and motor constants. English and Chinese sections carry nearly the same content, so an English reader can use the PDF directly.

[Chinese PDF](https://raw.githubusercontent.com/Thuha77/CANBot-UDP-RoboMaster-M3508/main/RoboMaster%20M3508%20P19%20Brushless%20DC%20Gear%20Motor.pdf) · [Repo](https://github.com/Thuha77/CANBot-UDP-RoboMaster-M3508) · 16 pages · DJI (manufacturer)

## Key points

- With the C620 ESC at 24 V: 482 rpm and 0.78 A at no load, and 469 rpm at the rated 3 N·m and 10 A. Peak efficiency is 70 %. Speeds and torques are at the gearbox output.
- Stall figures with the C620 are 4.5 N·m at 2.5 A. All listed currents are measured at the ESC input, so do not read 2.5 A as the phase current at stall.
- The exact reduction ratio is 3591/187, about 19.2:1. Use the fraction in firmware when converting rotor speed or angle to the output shaft, not the nominal 19:1.
- Constants for modeling: 0.3 N·m/A torque constant, 24.48 rpm/V, 72 rpm per N·m, 49 ms mechanical time constant, 0.194 ohm phase resistance, 0.097 mH phase inductance, 7 pole pairs.
- Mounting is by four M4 threaded holes, 10 mm deep. The Chinese section adds a reason to check screw length: a screw that is too long can press on the gearbox ring gear and damage the motor.
- The English table lists 2700 N only as "KN". The Chinese table explains it as the maximum radial load (dynamic). The motor weighs 365 g.
- The winding limit is 125 °C and the ambient range is 0 to 50 °C. The curves were taken in a 25 °C lab with normal cooling, so DJI says to limit run time to suit real conditions.
- Wiring to the C620 takes two connections: the 7-pin data cable and the three phase leads, matched color to color. The motor stores its own calibration data, so it can be swapped quickly.
- It also runs on DJI Takyon Z650 and Z660 ESCs, but without position feedback, temperature sensing or stored calibration. With the Z650 it is listed at 589 rpm no load and 4.6 N·m rated at 15.7 A.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Safety warnings (English) |
| 3 | Features, box contents and wiring to the C620 |
| 4 | Mounting dimensions; load curves with C620 speed control |
| 5 | Load curves with Z650 and with C620 current control; continuous operating range |
| 6 | Test conditions; ratings with the C620 and Z650 |
| 7 | Motor constants, temperature limits, weight, exact reduction ratio |
| 8-13 | Chinese version of the same content |
| 10 | Chinese mounting page with the screw length warning |
| 14 | FCC, EU and Canadian compliance; disposal |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
