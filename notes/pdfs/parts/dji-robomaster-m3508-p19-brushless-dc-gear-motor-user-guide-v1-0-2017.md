# DJI RoboMaster M3508 P19 Brushless DC Gear Motor User Guide V1.0 (2017)

<!-- source: https://bbs.robomaster.com/wiki/20204847/809954 -->
<!-- section: parts/motors -->
<!-- about: Official DJI manual for the M3508 gear motor, with an English section covering wiring, mounting dimensions, load curves and motor constants. -->

DJI's official manual for the M3508 gear motor, dated August 2017 (V1.0). It is trilingual, and pages 2-7 are already in English, so no translation is needed. It covers wiring, mounting dimensions, load curves and motor constants.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/1197bf4e49044f459f76cd672aab81811760804500171/RoboMaster%20M3508%E7%9B%B4%E6%B5%81%E6%97%A0%E5%88%B7%E5%87%8F%E9%80%9F%E7%94%B5%E6%9C%BA%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8EV1.0%EF%BC%88%E4%B8%AD%E8%8B%B1%E6%97%A5%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/809954) · 21 pages · DJI RoboMaster (manufacturer)

## Key points

- With the C620 ESC at 24 V: 482 rpm at no load (0.78 A), and a rated point of 469 rpm at 3 N·m continuous and 10 A. Peak efficiency is 70%.
- Stall torque with the C620 is 4.5 N·m at 2.5 A. All listed currents are measured at the ESC input, not in the motor phases, and efficiency covers motor plus ESC, so do not use them as phase currents.
- Constants for modeling and control: 0.3 N·m/A torque constant, 24.48 rpm/V speed constant, 72 rpm/(N·m) speed/torque gradient, 49 ms mechanical time constant, 0.194 ohm phase resistance, 0.097 mH phase inductance, 7 pole pairs.
- The exact reduction ratio is 3591/187 (about 19.2:1), although the text rounds it to 19:1. Use the exact fraction for odometry and speed conversion.
- The motor weighs 365 g. The Chinese section gives 210 N as the maximum dynamic radial load; the English table labels the same figure only as "KN".
- Mounting uses M4 x 0.7 threaded holes 10 mm deep. The Chinese section adds a warning missing from the English: a screw that is too long can press on the gearbox ring gear and damage the motor.
- The winding limit is 125 °C and the ambient range is 0-50 °C. Performance data was taken in a lab at 25 °C with normal cooling, so limit run time to suit real temperatures and heat dissipation.
- Wiring to the C620 takes the 7-pin data cable plus the three phase leads, matched by color. The motor provides position feedback and temperature sensing, and stores its own calibration data so motors can be swapped quickly.
- It also runs on DJI Takyon Z650 and Z660 ESCs, but without position feedback, temperature sensing or stored calibration. Z650 figures: 589 rpm no load, 4.6 N·m rated torque at 15.7 A, 67% peak efficiency.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | English: warnings, features, box contents and C620 wiring |
| 4 | English: mounting dimensions and C620 speed-loop load curve |
| 5 | English: Z650 and C620 current-loop load curves, continuous operating range |
| 6 | English: rated, no-load and stall figures with C620 and Z650 |
| 7 | English: motor constants, temperature limits, weight, exact gear ratio |
| 8-13 | Chinese version; page 10 has the screw-length warning, page 13 the radial load label |
| 14-19 | Japanese version |
| 20 | FCC, EU and Canadian compliance, disposal |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
