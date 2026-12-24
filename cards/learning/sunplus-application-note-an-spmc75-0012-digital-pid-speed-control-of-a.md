# Sunplus application note AN_SPMC75_0012: digital PID speed control of a BLDC motor (v1.1, 2006)

<!-- source: https://bbs.robomaster.com/article/168 -->
<!-- section: learning/embedded-courses -->
<!-- about: Sunplus application note explaining positional and incremental PID, tuning rules and sample C code for brushless motor speed control. -->

A chip vendor's application note by Sunplus (Taiwan), version 1.1 from January 2006, on PID theory, tuning and C code for brushless motor speed control on its SPMC75F2413A microcontroller. It is general background, not a RoboMaster document, and the chip-specific parts are dated.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201503/04/200551tdpfuf4n4v42n7lw.attach/%E5%85%B3%E4%BA%8EPID%E7%AE%97%E6%B3%95%E7%9A%84%E8%B5%84%E6%96%99.pdf) · [Forum post](https://bbs.robomaster.com/article/168) · 30 pages

## Key points

- Positional PID outputs the full control value and must sum all past errors, so a computer fault can make the actuator jump. Incremental PID outputs only the change and needs just the last three errors, which makes it cheaper to compute.
- Trap in the code: in the incremental function, the values set with PIDSetKp, PIDSetKi and PIDSetKd are really the lumped factors on the current, previous and second-previous error. Gains tuned for the positional function cannot be reused there directly.
- Manual tuning order is P, then I, then D. Raise Kp until the response decays to about 1/4 per cycle, cut Kp to 5/6 of that, shorten Ti from a large value, then add Td starting near 1/3 to 1/4 of Ti.
- Critical-gain method: with P only, raise the gain to steady oscillation and record gain Ku and period Tu. For PID use Kp = 0.6 Ku, Ti = 0.5 Tu, Td = 0.12 Tu; for PI use 0.45 Ku and 0.85 Tu; for P alone use 0.5 Ku. Refine by hand afterwards.
- One-gain shortcut: fixing sample time at 0.1 Tu, Ti at 0.5 Tu and Td at 0.125 Tu reduces incremental PID to Kp x (2.45 e[k] - 3.5 e[k-1] + 1.25 e[k-2]), so only Kp is left to tune.
- Gain scheduling advice: with a large error use high Kp and no integral to avoid overshoot; as the error shrinks, lower Kp and bring in a small Ki. Derivative stays off at large error and is switched on at small error.
- Derivative reduces overshoot but amplifies noise, so filter the input first or leave derivative out on noisy systems. Sample faster for quick or disturbed processes; going faster than a slow actuator can follow gains nothing.
- The demo runs its speed loop from a 512 Hz timer interrupt and drives a Hall-sensor BLDC motor with 120-degree square-wave PWM. Step tests from 0 to 2000 rpm, unloaded at 6 kHz PWM, compare Kp = 0.01, 0.105, 0.180 and 0.250.
- The sample C code has no output limit and no integral anti-windup, and it stores errors as integers. Add clamping and consider floating point before using the same structure on a robot motor.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | Analog PID and what each term does |
| 7-8 | Positional and incremental digital PID, with equations |
| 8-10 | Tuning methods, critical-gain table, choice of sample time |
| 10-11 | Gain adjustment rules and the one-gain simplified form |
| 12-19 | Software files and PID function reference |
| 20-22 | Demo program and interrupt handlers |
| 22-23 | C source for incremental and positional PID |
| 23-25 | Program flow and microcontroller resources used |
| 26-29 | Test setup and speed step response plots |
| 30 | References |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
