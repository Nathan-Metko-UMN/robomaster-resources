# DJI RM35 Brushed DC Chassis Gear Motor: User Manual V1.0 (December 2014)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811034 -->
<!-- section: parts/motors -->
<!-- about: DJI manual for the 2014 RM35 24 V brushed chassis gear motor, with pinout, mounting holes, performance data and motor constants. -->

DJI's 6-page user manual for the RM35, a 24 V brushed DC gear motor with encoder, sold as a chassis drive for 5 to 20 kg wheeled robots. It dates from December 2014, so check the current rules before using this motor on a competition robot.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/b6bc87965279452ba141598dd2cf5c1e1760867921726/RoboMaster%20RM35%E7%9B%B4%E6%B5%81%E6%9C%89%E5%88%B7%E5%87%8F%E9%80%9F%E7%94%B5%E6%9C%BA.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811034) · 6 pages · DJI (manufacturer)

## Key points

- Rated voltage is 24 V and the gearbox ratio is 1:16. The manual warns against stalling the motor, because it can burn out.
- No load: 6539 rpm at 69 mA. Stall: 5625.5 g·cm (about 0.55 N·m) at 16 A.
- Peak efficiency is 86.6% at 346.66 g·cm, 6136 rpm and 1.05 A, giving 21.8 W out. Peak output is 94.4 W at 2812.75 g·cm, 3270 rpm and 8.03 A, where efficiency drops to 48.9%.
- Our reading: the listed speeds and torques look like motor-side values before the gearbox, since 274 rpm/V at 24 V gives about 6580 rpm. Dividing by 16 gives roughly 410 rpm no-load at the output. The manual does not state this.
- Constants for modeling: torque 353.117 g·cm/A, speed 274 rpm/V, speed/torque slope 1.2 rpm per g·cm.
- Wiring: the two outer terminals are 24 V positive and negative. The five middle encoder pins, left to right in the bottom view, are B, Vcc 5 V, A, Z, GND.
- Mounting uses four M4 threaded holes only 6 mm deep. A longer screw can push into the gearbox gears and damage the motor.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Intended robot weight, usage warnings, bottom view for wiring |
| 4 | Power and encoder pinout, mounting hole drawing, screw depth warning |
| 5 | Performance curves, operating points, motor constants, gear ratio |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
