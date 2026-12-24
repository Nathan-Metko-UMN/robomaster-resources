# Improving the PID Algorithm: anti-windup, derivative filtering, tuning (lecture slides, 2015)

<!-- source: https://bbs.robomaster.com/article/1631 -->
<!-- section: embedded/tutorials -->
<!-- about: Lecture slides on practical PID fixes: anti-windup, derivative noise filtering, deadband, derivative-first control, and critical-gain tuning tables. -->

Slides from sections 7.3 to 7.5 of a general computer-control course, dated December 2015 and shared in a post on PID improvements. No author or team is named. It covers textbook PID theory with no RoboMaster robot, code or test data, so rule changes do not affect it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201512/13/232445mmoez9oomzwo4iff.attach/A_PID%E7%AE%97%E6%B3%95%E7%9A%84%E6%94%B9%E8%BF%9B.pdf) · [Forum post](https://bbs.robomaster.com/article/1631) · 21 pages

## Key points

- Windup: when a large error lasts, the integral term keeps growing past what the actuator can deliver. The controller then sinks deeper into saturation and is slow to recover, which badly hurts performance.
- Three anti-windup options: integrate only while the error is below a threshold (plain PD above it), skip integration that would push further into saturation, or clamp the output between its minimum and maximum. Page 5 has a flowchart for the second.
- Noise fix 1, four-point central difference: replace the single error difference with an average over the last four samples. The derivative gain becomes Kp*Td/(6T), applied to e(k) + 3e(k-1) - 3e(k-2) - e(k-3).
- Noise fix 2, incomplete derivative: spread the derivative kick over several cycles with exponential decay, by mixing in part of the previous derivative term.
- Derivative-first PID: take the derivative of the measured value only, not of the error. Setpoint steps then no longer cause output spikes, which suits systems whose target changes often.
- Deadband PID: hold the last output while the error is inside a set band. Use it where precision matters less than avoiding constant small actuator movements and wear.
- Implementation tips: use floating point, limit both the output and its change per cycle, and sum the integral separately. With 5 significant digits, adding 0.001 to 100 is lost completely.
- Critical-gain tuning: with P only, raise Kp until a step gives steady oscillation (4 to 5 cycles is enough). Call that gain Kr and the period Tr. PID start values: Kp = 0.6 Kr, Ti = 0.5 Tr, Td = 0.125 Tr. The target is quarter-decay response.
- For digital loops, a second table also gives the sample time. At the grade treated as equal to analog control (1.05), PID uses T = 0.014 Tr, Kp = 0.63 Kr, Ti = 0.49 Tr, Td = 0.14 Tr. Rows for 1.2 and 1.5 allow slower sampling.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | What integral windup is and why it happens |
| 4-6 | Three anti-windup methods, with flowchart on page 5 |
| 7-8 | Four-point central difference for the derivative |
| 9-10 | Incomplete (filtered) derivative |
| 11 | Deadband PID |
| 12-13 | Derivative-first PID and block diagram |
| 14-15 | Number format, output limits, integral rounding loss |
| 16 | Incremental PID reduced to fewer operations |
| 17-19 | Tuning goal, critical-gain method and table |
| 20-21 | Digital version of the method, with sample-time table |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
