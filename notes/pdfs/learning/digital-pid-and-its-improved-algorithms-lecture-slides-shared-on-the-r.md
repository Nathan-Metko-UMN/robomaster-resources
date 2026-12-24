# Digital PID and Its Improved Algorithms: lecture slides shared on the RoboMaster forum

<!-- source: https://bbs.robomaster.com/article/1948 -->
<!-- section: learning/embedded-courses -->
<!-- about: Lecture slides on digital PID: discretization, positional and incremental forms, anti-windup, derivative filtering, tuning steps and delay compensation. -->

Chapter 6 of a Chinese course on computer measurement and control, 45 slides, shared on the RoboMaster forum in January 2016. The author is not stated. It is general control theory for industrial processes, with no robot code or RoboMaster tuning values, so rule changes do not affect it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201601/05/221118get0tef5pez0lerl.attach/PID%E5%8F%8A%E5%85%B6%E6%94%B9%E8%BF%9B%E7%AE%97%E6%B3%95.pdf) · [Forum post](https://bbs.robomaster.com/article/1948) · 45 pages · not stated

## Key points

- Three ways to turn a continuous controller into code are worked through: backward difference, zero-order hold and the bilinear transform. The first two use a first-order lag as the example, which is also the usual low-pass filter.
- Positional PID outputs the absolute actuator command. The slides rewrite it as a recursion on the last output and the last three errors, with three coefficients computed in advance to save memory and time.
- Incremental PID outputs only the change in command. It is less sensitive to accumulated calculation error and switches from manual to automatic without a jump.
- Choice rule: use positional PID when the actuator has no integrating action, such as a servo valve. Incremental PID suits actuators that hold their position, such as stepper motors.
- Two integral windup fixes for positional PID: once the output saturates, accept only error that shrinks the integral; or keep the integral off until the error is inside a threshold, so the loop acts as PD far from the target.
- Incremental PID avoids integral windup but can still saturate through its P and D terms. The suggested remedy is to store the increments that could not be applied and apply them later.
- Derivative fixes: add a first-order lag to the D term to soften its spike on a step input, or differentiate only the measured output when the setpoint changes often. For the inner loop of a cascade, the slides differentiate the error instead.
- A deadband stops constant small corrections when precision needs are low. For sudden setpoint changes, the slides suggest a filter ahead of the loop or changing the terms that react to the setpoint.
- Manual tuning order is P, then I, then D. Raise P until the response is fast with little overshoot, cut it to about 0.8 of that value, start with a long integral time and shorten it, and add D only if the response is still poor.
- The table of typical gains covers flow, temperature, pressure and liquid level, with times in minutes. Do not use those numbers for motors or gimbals.
- For loops with pure delay, a Smith predictor moves the delay outside the feedback loop. In code, the delayed model output comes from a buffer of past samples whose length is the delay divided by the sample period.
- Limits: the outline skips cascade control (6.7), though the plan lists it, and ratio and selective control (6.8) appear only as headings. The anti-windup flowchart on page 29 seems to have label errors, so work from the text on page 28.

## Where to look

| Pages | Topic |
|---|---|
| 7-11 | P, PI and PID basics and step responses |
| 12-14 | Backward difference method, first-order lag example |
| 14-16 | Zero-order hold method |
| 17-18 | Bilinear transform with worked example |
| 19-23 | Positional PID, recursive form and flowchart |
| 24-26 | Incremental PID, advantages and when to use it |
| 27-31 | Saturation, integral windup and integral separation |
| 32 | Saturation in incremental PID |
| 33-34 | PID with filtered derivative |
| 35-36 | Derivative-first PID and deadband |
| 37 | Handling sudden setpoint changes |
| 38-39 | Effect of each gain and manual tuning steps |
| 40 | Typical gains for industrial processes |
| 41 | Critical-gain and step-response tuning, brief |
| 42-45 | Smith predictor for pure delay |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
