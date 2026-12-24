# Classic PID Control Training Slides (general industrial course, shared 2015)

<!-- source: https://bbs.robomaster.com/article/1129 -->
<!-- section: learning/embedded-courses -->
<!-- about: General PID course slides covering P, I and D effects, digital PID formulas, anti-noise variants, filtering and step-by-step tuning; not specific to RoboMaster. -->

A 53-page slide deck teaching PID control from basics to digital code, shared on a forum in October 2015; author not stated. It is a general process-control course (temperature, pressure, flow, valves) with no RoboMaster content, so the theory carries over but the example gains do not.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/20/205340if860mmbfblxmmzk.attach/PID%E6%8E%A7%E5%88%B6%E7%BB%8F%E5%85%B8%E5%9F%B9%E8%AE%AD%E6%95%99%E7%A8%8B.pdf) · [Forum post](https://bbs.robomaster.com/article/1129) · 53 pages · not stated

## Key points

- Term roles: higher Kp shrinks error faster but invites oscillation, especially with lag, and leaves steady-state error. The integral term removes that error; the derivative term anticipates the error trend and cuts overshoot but amplifies high-frequency noise.
- Frequency view: PD acts like lead compensation (more bandwidth and phase margin, more noise). PI acts like lag compensation (better steady-state accuracy and noise rejection, but more phase lag and slower settling).
- Digital forms: the deck derives the positional form (absolute output) and the incremental form (change in output). The incremental form reduces to A*e(n) - B*e(n-1) + C*e(n-2), with A, B and C computed from the gain, integral time, derivative time and sample period.
- Variants worth coding: integral separation (integral switched off while error exceeds a threshold), a deadband that holds the output at small error, and incomplete derivative, which low-pass filters the D term.
- Noise handling: average 8 quick samples or the last 4 samples, take the median of 3, use a first-order low-pass filter, compute the derivative by a four-point central difference, and use trapezoidal instead of rectangular integration.
- Sample period should be far shorter than the plant time constant and the disturbance period, while respecting actuator speed and CPU load. The listed values (1-2 s for flow, 15-20 s for temperature) suit slow plants, not motor loops.
- Tuning by critical oscillation: choose a short sample period, use P only, raise the gain until a step gives sustained oscillation, and record that gain and period. A table then gives the settings; its conventional PID row is 0.7 x gain, 0.5 x period for Ti and 0.13 x period for Td.
- Hand-tuning order: P, then I, then D, going from small to large. Lower the gain if the response oscillates often, shorten the integral time if it recovers slowly, and reduce D if it oscillates fast. The target is two peaks with a height ratio of about 4 to 1.
- Implementation checks: limit the output to the actuator's remaining travel, skip output changes below a small threshold to avoid limit cycling, and keep manual/auto and direction flags for each loop. A flowchart shows the incremental version.

## Where to look

| Pages | Topic |
|---|---|
| 2-6 | Open and closed loop, step response, what P, I and D do |
| 7-15 | PID structure and the effect of each term alone |
| 16-20 | PD controller, Bode plot and traits |
| 21-25 | PI controller, Bode plot and traits |
| 26-28 | Full PID transfer function |
| 29-33 | Digital PID: positional, incremental and recursive forms |
| 34-37 | Integral separation, deadband, incomplete derivative |
| 38-39 | Noise reduction and better difference formulas |
| 40-42 | Sample period choice and A/D word length |
| 43-44 | Digital filters: mean, median, first-order |
| 45-47 | Program issues, flowchart, output types |
| 48-50 | Tuning by critical oscillation, with table |
| 51 | Typical process values and hand-tuning rules |
| 52-53 | Exercises on a PLC control loop |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
