# How motors turn: beginner guide to brushed, brushless and FOC drive (RoboMaster, April 2019)

<!-- source: https://bbs.robomaster.com/wiki/697214/5818 -->
<!-- section: learning/electrical-courses -->
<!-- about: Beginner article on how brushed and brushless motors work, how ESCs drive them, and why FOC runs smoother than square-wave drive. -->

Illustrated beginner article from the RoboMaster Technical Think Tank, dated April 2019. The author was in the embedded control group of the UESTC 2017 team. It covers motor and ESC principles only, with no code, wiring or motor models, and does not depend on any season's rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/20/112501pg8wq22dzdwqdg8d.attach/%E8%BD%AE%E5%AD%90%E9%83%BD%E6%98%AF%E6%80%8E%E4%B9%88%E8%BD%AC%E8%B5%B7%E6%9D%A5%E7%9A%84%EF%BC%9F%E4%B8%80%E7%AF%87%E6%96%87%E7%AB%A0%E5%B8%A6%E4%BD%A0%E6%8F%AD%E5%BC%80%E7%94%B5%E6%9C%BA%E7%9A%84%E4%B8%96%E7%95%8C.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/5818) · 19 pages · RoboMaster Technical Think Tank (author from UESTC, University of Electronic Science and Technology of China) · 2019

## Key points

- Brushed motors reverse coil current mechanically through a commutator. They are cheap and simple, but brush wear brings noise, short life and regular maintenance. The article suggests them for low-cost wheeled chassis.
- Brushless motors switch phases electronically. Energizing two of the three terminals at a time gives 6 combinations, and stepping through them in order makes a rotating stator field that the permanent-magnet rotor follows.
- Outer-rotor motors spin the outer shell while the windings stay still. The article describes them as slower with higher torque, and common in model aircraft.
- An ESC uses a full bridge of six switches, two per phase. In square-wave drive two switches close at a time, and PWM changes the average voltage to set speed.
- Square-wave drive moves the field in 60 degree jumps, which causes torque ripple and noise. It is simple to control, and the article places it in multirotor drone propulsion.
- Sine-wave drive cuts torque ripple but costs more and is harder to control. It needs a motor with sinusoidal back-EMF. The three methods named are SPWM, FOC and direct torque control.
- FOC uses the Clarke and Park transforms to split stator current into a magnetizing part and a torque part, then controls each separately. The price is a heavy math load on the microcontroller.
- Rotor position is needed both to time phase switching and to close the speed loop. Sensored designs use encoders or Hall sensors; sensorless designs commonly read back-EMF, which saves cost.
- Sensorless FOC is called difficult because FOC needs accurate rotor position. The article lists high-frequency injection, sliding mode and model reference adaptive methods as the traditional answers.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Robot drive types: hydraulic, pneumatic, electric |
| 3-4 | Brushed motor and mechanical commutation |
| 5-7 | Brushless motor, six-step phase order, pole pairs |
| 7-8 | Outer-rotor motors |
| 8-10 | What an ESC does; back-EMF waveforms |
| 11-13 | Square-wave drive, full bridge, PWM, torque ripple |
| 13-15 | Sine-wave drive and FOC |
| 15-17 | Rotor position sensing, sensored and sensorless |
| 17 | Summary and which motor suits which use |
| 18 | Recommended book on brushless DC motor control |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
