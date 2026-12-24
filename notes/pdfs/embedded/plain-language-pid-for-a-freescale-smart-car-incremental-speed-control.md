# Plain-language PID for a Freescale Smart Car: incremental speed control with C code (2015)

<!-- source: https://bbs.robomaster.com/article/1129 -->
<!-- section: embedded/tutorials -->
<!-- about: Short 2015 beginner tutorial on incremental PID speed control for a Freescale smart car, with sample C code that needs correction before use. -->

A 5-page beginner tutorial on wheel speed PID for a Freescale smart car, dated 2015 and shared in a post collecting PID material. Author and team are not stated. It is not about a RoboMaster robot, but the incremental PID idea carries over to motor speed loops.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/20/205343qu4av4z11zu4fvvt.attach/%E9%A3%9E%E6%80%9D%E5%8D%A1%E5%B0%94%E5%B0%8F%E8%BD%A6PID%E6%8E%A7%E5%88%B6%E7%9A%84%E9%80%9A%E4%BF%97%E7%90%86%E8%A7%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/1129) · 5 pages · not stated

## Key points

- Why closed loop: PWM and speed are not proportional on a real car. If 60% PWM gives 2 m/s, 90% will not reliably give 3 m/s, so the controller must work out each correction from measured encoder speed.
- It prefers incremental PID over positional PID for the car. The positional form depends on all past errors and needs a running sum; the incremental form outputs only how much to raise or lower PWM.
- The working formula is dU(k) = A*e(k) + B*e(k-1) + C*e(k-2). A, B and C are constants worked out in advance from the P, I and D settings and the sample period T, so each update needs only the last three errors.
- Code structure: a timer interrupt samples speed and sets a flag; the main loop sees the flag, adds the PID increment to the PWM output and clears the flag. The sample period is on the order of milliseconds and should be much shorter than the period of disturbances.
- Our caution on the code: the fields named Proportion, Integral and Derivative (100, 0.6, 1) multiply the last three errors directly, with a minus sign on the middle one. They act as A, -B and C, not as true Kp, Ki and Kd gains, so do not copy the values or tune them as such.
- Our caution on the code: it is a sketch, not ready to compile. The speed variable name is inconsistent, the increment is cut to an integer, and there is no limit on the PWM output.
- It lists design questions without answering them: when to update the target speed, what to do with stored errors after a change, what error counts as on target, and PID priority against image capture.
- Tuning is only named, not taught: trial and error, the critical proportion method, and rules of thumb. Readers who need a tuning procedure should look elsewhere.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Why speed control needs a closed loop; positional versus incremental PID |
| 2 | Meaning of P, I and D; incremental formula |
| 3 | Practical questions on tuning, sampling and targets; PID struct and constants |
| 4 | C code: initialization, incremental PID function, start of main |
| 5 | Main loop PWM update and sampling interrupt |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
