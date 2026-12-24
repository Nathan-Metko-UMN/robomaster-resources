# Mastering PID from Beginner to Expert, v2.0: tuning by reading trend curves (shared 2015)

<!-- source: https://bbs.robomaster.com/article/1089 -->
<!-- section: learning/embedded-courses -->
<!-- about: Beginner-friendly PID tutorial that teaches tuning by reading setpoint, measurement and output curves, written by a power plant engineer with no robot examples. -->

Informal PID tutorial by a Chinese power plant control engineer, shared on a RoboMaster forum in 2015. It teaches tuning from plotted curves with almost no math. It has no robot content: examples are water tanks and boilers, so timing figures do not transfer to motor loops.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/14/101232p11iopkbkxy6oydx.attach/%E2%96%B2%E7%94%B1%E5%85%A5%E9%97%A8%E5%88%B0%E7%B2%BE%E9%80%9A%E5%90%83%E9%80%8FPID.pdf) · [Forum post](https://bbs.robomaster.com/article/1089) · 49 pages

## Key points

- Core method: always plot three curves together, setpoint, measured value and controller output. For a cascade loop, add the inner loop's measured value and output. Then judge which term causes what you see.
- P signature: with a fixed setpoint, output has the same shape as the measured value, with peaks and valleys at the same instant (mirrored for reverse action). P alone can stabilize a loop but leaves static error.
- I signature: output direction depends only on the sign of the error, and its slope on the error size. Output keeps moving one way until the error crosses zero, so its peak falls at zero error.
- D signature: output reacts only to how fast the input changes, jumps, then decays back. The author treats derivative gain (jump height) and derivative time (decay) as a pair; raising gain without time gives spiky output.
- Tuning order: remove I, D and any deadband. Raise P until steady oscillation, then cut the gain to about 0.6 to 0.8 of that (the author warns this test is unsafe on some systems). Add just enough I to remove static error, then D only if needed. Retune all three together, since the values are relative.
- Check for too much I: after the measured value peaks and turns back, output should turn within roughly the first third of the time until the measured value returns to setpoint. A later turn means integral is too strong.
- Avoid D on signals with constant small noise, such as level or pressure; remove the noise first. D suits loops with long delay. Adding D just because a loop feels slow is called a common mistake, as the cause is often bad P or I.
- Cascade rule of thumb: outer loop with weaker P and stronger I to remove static error; inner loop with stronger P and weaker I to reject disturbances. The author says this is not absolute.
- Target response is one large wave then one small one: a decay rate near 0.75, so each peak is about a quarter of the one before. Too large a deadband adds lag and can itself cause oscillation; a long flat output line while the loop swings is the sign.
- Bumpless manual-to-auto switching: in manual, make the controller output track the actuator position and the setpoint track the measured value, so error is zero at the switch. Integral build-up is the largest source of a jump.
- Admitted mistake: an unresponsive decimal key turned a gain of 1.5 into 15 on a live boiler water loop, which oscillated at once. The author switched to manual to recover, and now rechecks the decimal point before confirming.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | Table of contents |
| 4-12 | History of automatic control and PID |
| 13-15 | What PID is, first tuning formula, which curves to record |
| 16-17 | Basic terms and P-only curves |
| 17-18 | I-only and D-only curves |
| 19-21 | PI and PID combined curves, tuning principles |
| 21-23 | Tuning P |
| 23-24 | Tuning I and the integral turning point |
| 24-25 | Tuning D and when not to use it |
| 25-26 | Combined tuning, feedforward and cascade by a water tank story |
| 26-28 | Quality measures, deadband, actuator and coupling problems |
| 28-30 | Common mistakes and a tuning rhyme |
| 30-35 | Neural and fuzzy control overview, digressions |
| 36-37 | Traits of power plant loops, parts of a control loop |
| 37-38 | Bumpless manual/auto switching |
| 38-44 | Heater level loops, deadband diagnosis, valve curves |
| 44-49 | Boiler drum level control; file stops here, before later listed topics |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
