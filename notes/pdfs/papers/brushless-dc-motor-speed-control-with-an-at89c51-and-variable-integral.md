# Brushless DC motor speed control with an AT89C51 and variable-integral PID (Hebei UT, 2007)

<!-- source: https://bbs.robomaster.com/article/168 -->
<!-- section: papers/control -->
<!-- about: Four-page 2007 paper on brushless motor speed control with an 8051-type chip, useful mainly for its simple variable-integral PID method against windup. -->

A short 2007 journal paper from Hebei University of Technology, printed in Modern Electronics Technique. It describes a digital speed controller for a 24 V brushless motor and a PID change that limits integral windup. It is not a RoboMaster document, and its 8051-era hardware is dated.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201503/04/200529mch148wofvz7cwfn.attach/%E5%9F%BA%E4%BA%8E%E5%8D%95%E7%89%87%E6%9C%BAPID%E7%AE%97%E6%B3%95%E7%9A%84%E6%97%A0%E5%88%B7%E7%9B%B4%E6%B5%81%E7%94%B5%E6%9C%BA%E6%8E%A7%E5%88%B6%E7%B3%BB%E7%BB%9F%E7%9A%84%E7%A0%94%E7%A9%B6.pdf) · [Forum post](https://bbs.robomaster.com/article/168) · 4 pages · Hebei University of Technology (authors' school, not a RoboMaster team)

## Key points

- Most reusable idea: scale each integral step by a factor f between 0 and 1 that depends on the error size. Large errors then add little or nothing to the integral, and small errors add the full amount.
- Rule for f: it is 1 when the absolute error is at or below B, falls as the error grows from B to A+B, and is 0 above A+B. Suggested start values are A = 30% and B = 20% of the maximum absolute error; exact tuning is said not to matter much.
- Why it is needed: after a sudden setpoint or speed change, the output hits its limit while the integral keeps growing. The controller then stays saturated for some time after the motor passes its target speed.
- The control layout is a double loop: an outer speed PID sets the current reference, and an inner current PID tracks it.
- Power stage: three-phase full bridge with IRF9540 P-channel MOSFETs on the high side and IRF540 on the low side, driven through an IR2130. The P-channel parts avoid a separate high-side gate supply.
- The motor is rated 24 V, 120 W. The authors estimate 36 V peak across a switch at turn-off, against a 100 V rating. They also state a working current of at most 0.7 A, which does not fit 120 W at 24 V, so check the numbers before reusing them.
- Speed feedback comes from timing the period of one Hall sensor signal on an interrupt pin. The speed command is the period of a pulse train from an SE555 timer, adjusted with a potentiometer, or a value sent over serial.
- Evidence is thin: the results shown are Matlab step responses comparing normal and variable-integral PID. The authors report much less overshoot and almost no windup, but the text gives no overshoot or settling-time figures and no bench data.

## Where to look

| Pages | Topic |
|---|---|
| 1 | System layout, double-loop control, speed command input |
| 2 | Circuit: AT89C51 pins, IR2130 driver, MOSFET choice, protection |
| 2-3 | Integral windup and the variable-integral PID formula |
| 3 | Matlab step-response comparison and references |
| 4 | Database page with citation details |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
