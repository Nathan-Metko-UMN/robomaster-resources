# Lecture slides: dual-loop (speed + current) DC motor control and PI tuning, shared 2017

<!-- source: https://bbs.robomaster.com/article/3175 -->
<!-- section: learning/embedded-courses -->
<!-- about: Chinese course slides on speed and current dual-loop DC motor control, with a step-by-step PI tuning method, lookup tables and worked examples. -->

Chapter 2 of a Chinese university course on electric drive control, as 197 slides shared in a RoboMaster post in April 2017. The author is not stated. It is general motor control theory with analog, thyristor-era examples and no RoboMaster robot or code, so rule changes do not affect it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201704/20/202426uhlg9095k1lgk2hf.attach/%E8%BD%AC%E9%80%9F%E5%8F%8C%E9%97%AD%E7%8E%AF%E7%9B%B4%E6%B5%81%E8%B0%83%E9%80%9F%E7%B3%BB%E7%BB%9F.pdf) · [Forum post](https://bbs.robomaster.com/article/3175) · 197 pages

## Key points

- Structure: the speed PI output is the current setpoint, and the current PI output drives the power stage. The limit on the speed PI output therefore sets the maximum motor current; the limit on the current PI output caps the voltage.
- Why two loops: a single speed loop cannot shape current during a start. The fastest start under a current limit holds current at its maximum, so speed climbs in a straight line. The inner current loop makes that possible.
- A start has three phases: current builds up, speed rises at constant current with the speed PI saturated, then speed settles. With a plain PI the speed must overshoot, because only a negative error brings the integrator out of saturation.
- Disturbances: load changes enter after the current loop, so only the speed loop can reject them. Supply voltage changes are caught early by the current loop, before they affect speed much. Tune the speed loop for disturbance rejection.
- Tuning order is inner loop first, then outer. Once closed, the current loop is treated as a simple first-order lag with time constant 1/KI inside the speed loop. The outer loop ends up slower, but each loop is stable alone and easier to debug.
- Current loop recipe: use a PI, set its lead time constant equal to the armature electrical time constant, and choose loop gain times the summed small lags = 0.5. The table gives damping 0.707, 4.3% overshoot and about 65.5 degrees phase margin.
- Speed loop recipe: use a PI that yields two integrators in the open loop, with lead time constant = h times the summed small lags. The slides recommend h = 5 by default.
- Why h = 5: it has the shortest settling time (9.55 T) and shortest load recovery (8.8 T) in the tables, where T is the summed small lag. The cost is 37.6% linear step overshoot; h = 10 cuts that to 23.3% but recovers far slower.
- Worked example: a 220 V, 136 A, 1460 rpm motor with 0.5 ohm armature circuit, 0.03 s electrical and 0.18 s mechanical time constants. Small current-loop lags total 0.0037 s, giving a current-loop cutoff of 135.1 (rad/s).
- Limits: several result formulas in the worked examples do not appear in the extracted text and may exist only as images. Circuits are op-amp based, and digital control gets only brief mentions, so sampling and discrete PI code must come from elsewhere.

## Where to look

| Pages | Topic |
|---|---|
| 3-9 | Why a single speed loop is not enough |
| 10-17 | Dual-loop structure, circuit, output limits, current sensing |
| 18-31 | Steady-state behavior and feedback scaling |
| 33-34 | Dynamic block diagram and PI transfer functions |
| 35-53 | Start-up phases, saturation and overshoot |
| 54-61 | Disturbance rejection and the job of each controller |
| 62-76 | Tuning method basics and performance measures |
| 77-93 | Type I systems: gain versus overshoot tables |
| 94-104 | Type II systems: choosing h, comparison with Type I |
| 105-115 | Choosing a controller and simplifying the plant model |
| 116-134 | Current controller design |
| 135-141 | Worked example: current loop |
| 142-158 | Speed controller design |
| 159-164 | Worked example: speed loop |
| 166-189 | Field weakening to run above base speed |
| 190-197 | Field-weakening motor model, speed loop fix, summary |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
