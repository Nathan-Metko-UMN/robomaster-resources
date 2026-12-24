# PID Control Principles and Programming: Sunplus motor speed app note AN_SPMC75_0012 (2006)

<!-- source: https://bbs.robomaster.com/article/1631 -->
<!-- section: embedded/tutorials -->
<!-- about: Sunplus app note from 2006 explaining positional and incremental PID, tuning rules and short C code for brushless motor speed control. -->

A 2006 application note from chip maker Sunplus (Taiwan) on digital PID speed control of a brushless motor, reposted in a RoboMaster PID thread. It is not a team document and is old: the theory and short C code still apply, but the SPMC75F2413A chip details do not.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201512/13/232448rpt78tc4n33afobb.attach/PID%E6%8E%A7%E5%88%B6%E5%8E%9F%E7%90%86%E5%8F%8A%E7%BC%96%E7%A8%8B%E6%96%B9%E6%B3%95.pdf) · [Forum post](https://bbs.robomaster.com/article/1631) · 30 pages · Sunplus Technology (chip vendor, not a RoboMaster team)

## Key points

- Positional PID outputs the full control value and needs a running error sum, so a computer fault can make the actuator jump. Incremental PID outputs only the change and needs just the last three errors, so it is cheaper to compute.
- Incremental form: du = A*e[k] - B*e[k-1] + C*e[k-2], with A = Kp(1 + T/Ti + Td/T), B = Kp(1 + 2Td/T), C = Kp*Td/T. Adding du to the previous output gives the positional result recursively.
- Trap in the library: the same Kp, Ki and Kd setters mean different things in each mode. In incremental mode they hold A, B and C, not the usual gains, so values cannot be copied between modes.
- Manual tuning order is P, then I, then D. Raise Kp until the response shows 1/4 decay, cut Kp to 5/6 of that, reduce Ti from a large value, then add Td starting small, up to about 1/4 to 1/3 of Ti.
- Critical gain method: with P only, raise the gain to steady oscillation and record gain Ku and period Tu. For PID use Kp = 0.6 Ku, Ti = 0.5 Tu, Td = 0.12 Tu; for PI use Kp = 0.45 Ku, Ti = 0.85 Tu. Then refine by hand.
- One-knob shortcut: fixing T = 0.1 Tu, Ti = 0.5 Tu and Td = 0.125 Tu reduces the law to du = Kp(2.45 e[k] - 3.5 e[k-1] + 1.25 e[k-2]), leaving only Kp to tune.
- Gain scheduling advice: with large error use high Kp, zero Ki and zero Kd; as error shrinks, lower Kp, bring in a small Ki and add Kd. Derivative amplifies noise, so filter the input or skip it on noisy signals.
- The C code is a small struct plus two short functions, run from a 512 Hz timer interrupt. As printed, it has no output limit or integral clamp, and the incremental result is cut to an integer. Add limits before using it on a robot.
- Tests step an unloaded motor from 0 to 2000 rpm with 6 kHz PWM at Kp = 0.01, 0.105, 0.18 and 0.25. Results appear only as plots with no written comparison, and the authors leave the best gain to the user.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | Analog PID and what P, I and D each do |
| 7-8 | Positional and incremental PID formulas |
| 8-10 | Tuning methods, critical gain table, sampling period |
| 10-11 | Gain scheduling rules and one-knob self-tuning form |
| 12-19 | Sunplus library files and function reference |
| 20-22 | Demo program and interrupt code |
| 22-23 | PID struct and both C functions |
| 23-25 | Program flow and chip resource use |
| 26-29 | Test setup and step response plots |
| 30 | References |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
