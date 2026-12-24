# DJI RoboMaster M3508 Brushless DC Motor User Guide, v1.0 (October 2025)

<!-- source: https://bbs.robomaster.com/wiki/20204847/817322 -->
<!-- section: parts/motors -->
<!-- about: Official DJI bilingual manual for the M3508 motor with C620 ESC: wiring, mounting drawing, load curves, motor constants and output gear data. -->

DJI's official 12-page manual for the M3508 motor used with the C620 ESC. It is bilingual: the full English text is on pages 4-7, so no translation is needed. It covers wiring, mounting dimensions, performance curves, electrical constants and output gear data.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/049ed37ac59a4dd4a2ef16876a9dae761764130946066/RoboMaster%20M3508%20%E7%9B%B4%E6%B5%81%E6%97%A0%E5%88%B7%E7%94%B5%E6%9C%BA_%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E%EF%BC%88%E4%B8%AD%E8%8B%B1%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/817322) · 12 pages · DJI RoboMaster (manufacturer)

## Key points

- The specs describe a 120 g motor with a 17-tooth output gear, and no reduction ratio is listed. Read the speed and torque figures as values at that gear, and apply your own gearbox ratio.
- With the C620 at 24 V: no-load speed 9400 rpm at 0.6 A, rated speed 9085 rpm, maximum continuous torque 0.16 N·m at 10 A, peak torque 0.33 N·m, and best efficiency 83%.
- Currents in the motor-plus-C620 table are measured at the ESC input, not in the motor phases, and efficiency covers motor and ESC together. The table lists a peak current of 2.5 A, below the 10 A rated current, and does not explain why, so do not size wiring or fuses from it.
- Constants for modelling and control: torque constant 0.02 N·m/A, speed constant 390 rpm/V, speed-torque gradient 260 rpm/N·m, phase resistance 0.194 ohm, phase inductance 0.097 mH, 7 pole pairs, mechanical time constant 49 ms.
- Output gear data for designing a custom gearbox: 17 teeth, module 0.6, 20° pressure angle, pitch diameter 10.2, tip diameter 11.38, root diameter 8.68, profile shift -0.01. The motor's rated dynamic load is 276 N.
- The M3 mounting holes are only 4 mm deep. Longer screws can reach the circuit board inside and damage the motor.
- Wiring: join the 7-pin data ports of motor and C620 with the supplied cable, then match the three phase wires by color. The C620 is sold separately and provides sine-wave drive.
- Thermal limits: windings 125 °C maximum, ambient 0 to 50 °C. The curves were taken at 24 V and 25 °C with normal cooling, so shorten run time in hotter or poorly cooled robots.
- Separate load curves are given for closed-loop speed control and closed-loop current control, each plotting efficiency, speed, current and output power against torque. A third chart shows the continuous operating range.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Introduction, box contents and C620 wiring (English) |
| 5 | Mounting dimensions and precautions (English) |
| 6 | Load curves and continuous operating range (English) |
| 7 | Motor constants, rated values and output gear data (English) |
| 8-11 | The same content in Chinese |
| 12 | Trademark notice and DJI document contact |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
