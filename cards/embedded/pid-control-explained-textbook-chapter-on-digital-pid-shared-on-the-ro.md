# PID Control Explained: textbook chapter on digital PID, shared on the RoboMaster forum (2015)

<!-- source: https://bbs.robomaster.com/article/1271 -->
<!-- section: embedded/tutorials -->
<!-- about: Textbook chapter on digital PID: positional and incremental forms, anti-windup, derivative fixes, sample period choice and tuning methods. -->

A 13-page textbook chapter (Chapter 5) on digital PID, shared as a forum post and dated November 2015; the author is not stated. It is general process-control theory with temperature and valve examples, with no robot code or motor tuning values. It does not depend on any season's rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201511/05/180544aui4q7bqvu3kq4nb.attach/PID%E8%AF%A6%E7%BB%86%E8%AE%B2%E8%A7%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/1271) · 13 pages

## Key points

- Covers both digital forms: positional PID outputs the absolute actuator position (valve example), incremental PID outputs only the change (stepper motor example). Positional output is just the increment added to the last output, so one routine can serve both.
- Worked example: setpoint 450 °C, Kp = 4, Ti = 60 s, sample period 5 s, readings 452, 449, then 448 °C. The increment is about -19, moving the output from 1860 to 1841. The problem text gives Td = 5 s and an oldest reading of 442 °C, but the solution uses 15 s and 452 °C, so use those to check your code.
- Integral windup: a long-lasting error builds up too much integral, so the output stays saturated after the error reverses and the system overshoots. Three fixes are given: stop integrating at the output limit, integrate only below an error threshold, or integrate more slowly when error is large.
- Derivative kick: differentiate the measured value instead of the error, so a setpoint step does not cause an output jump. Other options are a low-pass (incomplete) derivative or a derivative built from the average of four error samples.
- Integral dead zone: with short word length, a short sample period and a long Ti, small integral steps round to zero. In the 8-bit example (0 to 1275 °C, Ti = 10 s) the integral does nothing until the error passes 50 °C. Fix: use more bits, or accumulate the small terms until they count.
- One-knob tuning: fixing the ratios T = 0.1, Ti = 0.5 and Td = 0.125 of the critical oscillation period reduces incremental PID to du = Kp x [2.45 e(n) - 3.5 e(n-1) + 1.25 e(n-2)]. You then adjust only Kp.
- Critical-gain tuning: set the sample period below one tenth of the plant's dead time, turn off I and D, and raise Kp until a step input gives sustained oscillation. Record that gain and period, then look up the settings in a table. A step-response curve method is also described.
- Sample period is a trade-off: fast plants and disturbances need a short one, but too short weakens the I and D terms through limited numeric precision and can outrun a slow actuator. It must also be long enough for all control loops to finish.
- Manual-to-auto switching without a jump: while in manual, make the setpoint follow the measured value, clear the stored past errors, and make the last output follow the manual output. The same idea could apply when re-enabling a robot's motors.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Analog and computer control loops |
| 2-3 | PID equations, role of each term, digital form |
| 3-4 | Positional and incremental PID, worked example |
| 4-5 | Program flow and output limits |
| 5-6 | Derivative improvements and input filtering |
| 6-7 | Anti-windup: clamping, separation, variable-speed integral |
| 7-8 | Integral dead zone and fixes |
| 8-9 | Choosing the sample period |
| 9-10 | Tuning methods, including one-parameter tuning |
| 10-12 | Setpoint, measurement, error and output handling |
| 13 | Auto/manual switching without a jump |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
