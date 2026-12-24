# PID Control in C: tutorial series from positional to fuzzy PID (shared January 2018)

<!-- source: https://bbs.robomaster.com/article/4042 -->
<!-- section: embedded/tutorials -->
<!-- about: Beginner PID tutorial with C code for positional, incremental, anti-windup and variable-integral versions, plus notes on fuzzy PID and PWM motor voltage. -->

A general PID tutorial in 11 short parts plus 3 appendices, compiled from web articles and shared on a RoboMaster post dated 2018-01-23. The author's team is not stated. It is not tied to any robot or season rules, so it has not gone out of date. About half of the 44 pages is printed simulation output.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201801/23/093012tzno5jwubu8njbij.attach/PID%E6%8E%A7%E5%88%B6%E7%AE%97%E6%B3%95%E7%9A%84C%E8%AF%AD%E8%A8%80%E5%AE%9E%E7%8E%B0.pdf) · [Forum post](https://bbs.robomaster.com/article/4042) · 44 pages

## Key points

- Covers positional and incremental PID with short, complete C listings (struct, init, update function, test loop). Both use Kp 0.2, Ki 0.015, Kd 0.2 and a target of 200, and give almost identical output over 1000 steps.
- Incremental PID needs only the last three errors and outputs a change, which must be added to the previous output. The positional form keeps a running integral instead.
- Integral separation: drop the integral term while the error is above 200, to limit overshoot at start-up or large setpoint changes. The author reports reaching 199 in half the time, but the test error never exceeds 200, so the gain comes from raising Ki to 0.04.
- Anti-windup: if the last output was above the upper limit, add only negative errors; if below the lower limit, only positive ones. The example limits are 400 and -200, which the printed run never reaches, so its faster settling comes from raising Ki to 0.1.
- Variable-rate integral: full weight for errors under 180, a linear fade from 180 to 200, and zero above 200. With Kp 0.4 and Ki 0.2 it settles quickly, but the printed data peaks near 201.6 and ends flickering by about 0.00005 around 200.
- Our caution: the test 'motor' simply sets speed equal to controller output, with no inertia or delay. Use the listings to learn the structure, not the gains or settling times. The code also calls abs() on floats; fabsf() is the safer choice in C.
- Our caution: the trapezoidal integral part shows one changed line, which only halves the integral sum and does not average neighboring errors. The author calls its final 199.999878 more precise than the earlier 199.999939, but it is further from 200.
- Tuning guide: Kp speeds up response but causes overshoot; Ki removes steady-state error but can wind up; Kd improves dynamics but lengthens settling and, if too large, weakens disturbance rejection.
- Expert PID is given as if-then rules on error and error change: maximum output for very large errors, strong or moderate action when error is growing, hold when it is shrinking, add integral when it is tiny. Expert and fuzzy PID have no code.
- Appendix 1 maps controller output to PWM with a 10-bit ADC and 8-bit duty: divide by 4, so 400 becomes a duty value of 100 out of 255, about 3.9 V on a 0-10 V output. Its C routine then trims duty using the measured output voltage.
- Appendix 2 tests a 12 V brushed motor through an L298 driver. Average voltage against speed is close to linear only at about 2000-4000 rpm, and the unloaded motor needs about 1.3 V before it turns.
- In the same test, duty against average motor voltage fits a parabola (R-square 0.9984), because back-EMF holds the terminals near 7 V in the PWM off time at 40% duty. With the motor removed, the relation is linear.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | PID basics and the motor speed example |
| 3-5 | Discrete form: positional and incremental equations |
| 5-7 | Positional PID code (output data runs to page 10) |
| 11 | Incremental PID code (output data on pages 12-15) |
| 15-16 | Integral separation and code |
| 19-21 | Integral windup and anti-windup code |
| 25 | Trapezoidal integral |
| 26-27 | Variable-rate integral and code |
| 31-32 | Effect of each gain; expert PID rules |
| 32-34 | Fuzzy logic introduction with a pendulum example |
| 34-35 | Fuzzy PID tuning logic |
| 35-39 | Appendix 1: controller output to PWM duty, with C code |
| 40-44 | Appendix 2: DC motor PWM voltage nonlinearity tests |
| 44 | Appendix 3: membership function definition |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
