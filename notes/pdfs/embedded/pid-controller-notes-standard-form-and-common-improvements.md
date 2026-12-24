# PID controller notes: standard form and common improvements

<!-- source: https://github.com/Guevara-666/GM6020_Control -->
<!-- section: embedded/tutorials -->
<!-- about: Short formula sheet on digital PID improvements for motor control: anti-windup, derivative filtering, angle wrapping, dead band and feedforward. -->

A 6-page theory note on digital PID, stored in the GitHub repository Guevara-666/GM6020_Control. The author and team are not stated. It gives formulas only: no code, tuning values or test results.

[Chinese PDF](https://raw.githubusercontent.com/Guevara-666/GM6020_Control/main/PID%E6%8E%A7%E5%88%B6%E5%99%A8.pdf) · [Repo](https://github.com/Guevara-666/GM6020_Control) · 6 pages

## Key points

- Bumpless gain changes: accumulate Ki times error at each step, rather than multiplying the summed error by Ki afterwards. Changing Ki while running then does not make the output jump.
- Three ways to limit integral overshoot: anti-windup (stop adding error that pushes a saturated output further), integral separation (integrate only near the target), and variable-rate integration.
- Variable-rate integration scales each new integral step by a factor from 1 to 0. The factor is 1 below a lower error threshold, falls linearly, and is 0 above an upper threshold. Separately, trapezoidal integration averages the current and previous error to make the integral more accurate.
- Derivative on measurement only avoids a kick when the setpoint steps; a weight can blend it with derivative on error. A first-order low-pass filter on the D term reduces high-frequency noise.
- Check the signs before coding: the derivative-on-measurement formula is printed as +Kd times the change in output, but with error = setpoint - measurement it normally needs a minus sign.
- Measure the real time between PID calls and use it in the I and D terms, because a busy controller does not run the loop at perfectly even intervals.
- For angles, wrap the error by the period so the motor takes the shorter way round. The printed formula is a plain modulo, so make sure your code returns a signed result within half a turn.
- A dead band stops constant small corrections. The note interpolates over 10% of the band width at each edge so the output does not jump at the threshold.
- Large setpoint steps are smoothed with a first-order filter, applied only when the step passes a chosen limit.
- Feedforward can supply most of the output while PID corrects the rest. Full plant inversion is hard in practice, so the note uses the setpoint's first derivative, with a tracking differentiator if setpoints arrive slower than the loop runs.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Standard PID, discrete form, bumpless integral |
| 2-3 | Integral improvements: trapezoidal, anti-windup, separation, variable rate |
| 3 | Derivative on measurement and derivative filtering |
| 4 | Sample timing, angle wrapping, dead band, setpoint smoothing |
| 5-6 | Feedforward and tracking differentiator remark |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
