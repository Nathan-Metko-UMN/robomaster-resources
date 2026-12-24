# Segmented Proportional PID Control for a Quadrotor (Shanghai University master's thesis excerpt)

<!-- source: https://bbs.robomaster.com/article/54 -->
<!-- section: embedded/dart-drone-control -->
<!-- about: Short thesis excerpt on a quadrotor PID scheme that switches feedback terms by tilt-error band, with motor mixing rules and known limits. -->

Three-page excerpt from a master's thesis at Shanghai University (student intake of 2001) on stabilizing a quadrotor with front, rear, left and right motors. It was shared in a 2015 forum post of quadrotor papers. It is not a RoboMaster robot document, and its hardware dates from the early 2000s.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201502/16/182357r0iyw73dudr060zb.attach/3.1.2%E5%88%86%E6%AE%B5%E6%AF%94%E4%BE%8BPID%E6%8E%A7%E5%88%B6.pdf) · [Forum post](https://bbs.robomaster.com/article/54) · 3 pages · Shanghai University (master's thesis, not a RoboMaster team document)

## Key points

- Core idea: the control law changes with the size of the tilt error. The author added this because plain PID needed retuning whenever flight conditions changed and no accurate model of the aircraft was available.
- Error within 5 degrees: only angular-rate feedback, yaw-rate feedback and operator commands act. From 5 to 10 degrees, an angle-error term is added. From 10 to 15 degrees, the angle term stays but the roll or pitch rate term is dropped.
- No rule is given for tilt errors beyond 15 degrees, so anyone reusing the scheme must define that case.
- Motor mixing: right and left motors use roll terms with opposite signs, front and rear use pitch terms with opposite signs. Yaw-rate and yaw-command terms are positive for right/left and negative for front/rear; the lift command is positive for all four.
- Each angle and rate loop uses incremental PID. Every cycle adds a change to the previous motor output, and the motor increments have 8-bit resolution.
- Gains were found by trial and error in the order P, then I, then D. This excerpt lists no final gain values, loop rate or flight-test data.
- Limits the author admits: many repeated experiments are needed, the gains may not be optimal, added payload forces retuning, stability is not proven in theory, and the controller is still some way from practical use.
- Hardware overview: four remote-control channels (lift, forward/back, left/right, rotation), an angle sensor for attitude feedback and rate gyros for damping. Supply rails are 2.5 V for signal amplifiers, 3.3 V for the MCU, 5.0 V for sensors and receiver, and 7.5 V for motors.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Incremental PID for the Y and Z rate loops, tuning order, and controller inputs and outputs |
| 2 | Segmented rules for the right, front and rear motors, and the start of the left motor |
| 3 | Left motor rules, open problems, and the hardware and supply voltage overview |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
