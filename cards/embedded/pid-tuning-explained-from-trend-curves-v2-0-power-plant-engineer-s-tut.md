# PID Tuning Explained from Trend Curves, v2.0 (power-plant engineer's tutorial, shared 2015)

<!-- source: https://bbs.robomaster.com/article/1344 -->
<!-- section: embedded/tutorials -->
<!-- about: Beginner-friendly PID tutorial that teaches tuning by reading setpoint, measurement and output curves, written by a power-plant engineer. -->

A 49-page informal PID tutorial by a Chinese power-plant control engineer, shared in a 2015 post for people building their own drones. It teaches tuning by reading curves, with almost no math. It has no RoboMaster content or code, and its examples are slow valve and water-level loops.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201511/11/200527fzgfcn2c57kvc3qk.attach/PID%E7%AE%97%E6%B3%95%E8%AF%A6%E8%A7%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/1344) · 49 pages

## Key points

- Core method: plot setpoint, measured value and controller output together, and tune from their shapes. For cascade loops, also plot the inner loop's measured value and output. The outer loop's output already is the inner setpoint.
- How to recognize each term: P output has the same shape as the measured value (mirrored if the controller is reverse-acting), with peaks at the same moment. I output keeps moving while any error remains and turns only when error crosses zero. D output jumps when the measured value moves, then decays back.
- Tuning order: remove I, D and any deadband, then raise P until the loop oscillates steadily. Set P gain to about 0.6-0.8 of that value, add I only until the steady error is gone, and add D last if it is needed.
- Starting formulas from the oscillation point: Kp = 0.6 x Km and Ki = Kp x w / pi, where Km is the gain at oscillation and w its frequency. The Kd formula is printed ambiguously; the usual form is Kd = Kp x pi / (4w). The author treats these as rough guesses.
- Integral check: after a disturbance, output should turn around soon after the measured value peaks, within about the first third of the time from that peak to the setpoint crossing. A later turn means I is too strong. Beginners often blame P for overshoot that I caused.
- Too much P gives a regular, sine-like oscillation. Too little P also gives a slow wave, but with small extra peaks inside each cycle. The author's rough rule is that a tuned loop's period is 3-8 times the delay between an output step and the first response.
- D helps systems with long delay but hurts when the measurement is noisy. Spikes on the output mean the derivative gain and derivative time are badly matched. Remove small disturbances from the signal before adding D.
- The three terms are relative to each other: if you weaken P, weaken I as well. Do not freeze one value because it once looked right. A good response shows one large wave, then one small wave about a quarter as high (the author's decay rate of 0.75).
- Cascade rule of thumb: the outer loop uses weak P and stronger I to remove steady error, and the inner loop uses strong P and weak I to reject disturbances. For slow systems, tune the inner loop first. The author says this is not absolute.
- For a bumpless switch from manual to automatic, the controller output should track the actuator position and the setpoint should track the measured value while in manual. This keeps error at zero, so accumulated integral does not cause a jump.
- Deadband reduces actuator wear but adds delay, and too much makes the loop unstable. A long flat section in the output curve of an unstable loop is the sign. For the feedwater heater level loops the author uses about 0.5-2% of full range.
- The author admits a decimal point failed to register while he was typing a gain, so 1.5 became 15 and a live boiler loop oscillated at once. His lesson is to re-read every value before confirming and to practice on a low-risk loop first.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | Contents; chapter 3 topics after 3-5 are listed but not in this file |
| 4-13 | History of automatic control and PID; safe to skip |
| 13-15 | What P, I and D mean, starting formulas, which curves to record |
| 16-18 | Basic terms and the separate P, I and D curve shapes |
| 19-20 | Combined PI and PID response curves |
| 21-23 | Tuning principles and setting P |
| 23-25 | Setting I and D, and when to avoid D |
| 25-26 | Combined tuning, feedforward and cascade explained as a story |
| 26-29 | Quality measures, actuator problems, common mistakes |
| 29-30 | Tuning rhyme that sums up the method |
| 30-35 | Neural and fuzzy control overview, digressions |
| 36-38 | Power-plant loops and bumpless switching |
| 39-44 | Feedwater heater level loops, feedforward, deadband, valve curves |
| 44-49 | Boiler drum level control; text stops partway through the topic |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
