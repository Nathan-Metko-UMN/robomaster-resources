# PID Motor Control: 302-page Chinese textbook on PID variants with simulations (shared 2017)

<!-- source: https://bbs.robomaster.com/article/2986 -->
<!-- section: learning/books -->
<!-- about: Chinese textbook on PID control, from basic digital and cascade loops to servo friction, Kalman filtering and C++ real-time code, with simulation programs. -->

A 10-chapter general control textbook on PID, posted as a download on 2017-02-09. No author or team is stated, and the contents list names no RoboMaster robot. This note rests on the 4-page contents list only, because the body text was not available to us.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201702/09/102327bpdx00p4zij4dxdc.attach/PID%E7%94%B5%E6%9C%BA%E6%8E%A7%E5%88%B6.pdf) · [Forum post](https://bbs.robomaster.com/article/2986) · 302 pages

## Key points

- Start with chapter 1 for everyday motor loops. It covers the position and incremental forms of digital PID, with simulations of both continuous and discrete systems.
- Sections 1.3.5 to 1.3.8 deal with integral trouble: integral separation, anti-windup, trapezoidal integration and variable-rate integration. These suit loops that overshoot or saturate the motor output.
- Sections 1.3.9 to 1.3.14 cover filtered PID, incomplete derivative, derivative-on-measurement style PID, dead zone, feedforward compensation and stepped setpoints. These are common fixes for noisy or jerky loops.
- Section 2.2 explains cascade PID with a simulation program. This is the structure usually used for gimbal angle and speed loops. Sections 2.3 and 2.4 handle pure time delay with the Dahlin and Smith predictor methods.
- Chapter 9 is the closest match to real motor hardware: low-speed friction with the Stribeck model, three-loop servo PID, and a two-mass servo system.
- Section 7.1 covers disturbance observers and 7.6 covers Kalman filters combined with PID. Section 7.7 models and controls a single inverted pendulum, a useful primer before balancing infantry work.
- Chapters 3 to 6 and 8 are more academic: expert and fuzzy PID, neural network tuning, genetic algorithm tuning, multivariable decoupling and grey-model PID. Most teams can skip them at first.
- Most topics are paired with a simulation program and analysis. Chapter 10 covers converting M-language code to C++ and a real-time C++ PID example for a three-axis flight simulation turntable.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Contents: ch. 1 digital PID, ch. 2 cascade and time-delay control, ch. 3 expert and fuzzy PID |
| 2 | Contents: ch. 4 neural PID, ch. 5 genetic algorithm tuning, start of ch. 6 decoupling |
| 3 | Contents: rest of ch. 6, ch. 7 disturbance observer, Kalman filter, inverted pendulum, start of ch. 8 |
| 4 | Contents: rest of ch. 8 grey PID, ch. 9 servo systems, ch. 10 real-time C++ |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
