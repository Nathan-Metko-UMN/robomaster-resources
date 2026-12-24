# Advanced PID Control and MATLAB Simulation (textbook by Liu Jinkun, 2002)

<!-- source: https://bbs.robomaster.com/article/1951 -->
<!-- section: learning/books -->
<!-- about: Chinese textbook on PID control with MATLAB code for each method, from anti-windup and cascade PID to servo friction and disturbance observers. -->

A 2002 Chinese textbook on PID control by Liu Jinkun (Beihang University), shared on the RoboMaster forum. It is general control theory, not a team document. The cover calls this a free study copy and asks readers to buy the real book. This note rests on the preface and contents only.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201601/06/112935uzbtdtqp1s6s3abq.attach/%E5%85%88%E8%BF%9BPID%E6%8E%A7%E5%88%B6%E5%8F%8A%E5%85%B6MATLAB%E4%BB%BF%E7%9C%9F%28%E5%88%98%E9%87%91%E9%94%9F%29%E5%85%8D%E7%A7%AF%E5%88%86%E7%89%88.pdf) · [Forum post](https://bbs.robomaster.com/article/1951) · 315 pages

## Key points

- The book's main value is code: the preface says every PID variant comes with a complete MATLAB program, an explanation and simulation results. It also says the programs are easy to convert to other languages.
- Chapter 1 is the most useful part for robot firmware. It covers positional and incremental PID, then the common fixes: integral separation, anti-windup, variable-rate integral, filtering, incomplete derivative, derivative on measurement, dead zone and feedforward.
- Cascade PID has its own short section with a simulation (section 2.2). This is the same nested-loop idea used for gimbal angle and speed control.
- Chapter 9 covers servo systems: PID under low-speed friction with the Stribeck model, three-loop servo PID, and a two-mass servo. These fit gimbal problems such as sticking at low speed or a flexible drive.
- Chapter 7 covers methods for tighter tracking: disturbance observer, nonlinear PID, repetitive control, and zero-phase-error feedforward. The disturbance observer is shown for both continuous and discrete systems.
- Chapters 3 to 6 and 8 cover expert, fuzzy, neural network, genetic algorithm, decoupling and grey-model PID. Treat these as background reading; the Chapter 1 fixes are the simpler place to start on a robot.
- Section 5.5 uses a genetic algorithm to identify friction model parameters for PID control, with a simulation example. It is a starting point for a team that wants friction compensation.
- Chapter 10 shows how to turn MATLAB code into C++ and gives a real-time PID example on a three-axis flight simulator turntable. The real-time code is Borland C++, so expect to port it.
- The software is old: the book was developed on MATLAB 5.3. Scripts and Simulink models may need changes to run in a current version.

## Where to look

| Pages | Topic |
|---|---|
| 6-9 | Table of contents (printed page numbers; PDF pages below are estimated as printed page + 9) |
| 10-22 | PID basics, continuous and digital simulation |
| 23-61 | Incremental PID, integral and derivative fixes, dead zone, feedforward |
| 62-65 | Cascade PID |
| 66-76 | Systems with long delay: Dahlin and Smith methods |
| 77-102 | Expert PID and fuzzy PID |
| 103-147 | Neural network PID |
| 148-173 | Genetic algorithm tuning and friction identification |
| 174-193 | Decoupling PID for multivariable systems |
| 194-203 | Disturbance observer with PID |
| 204-237 | Nonlinear PID, repetitive control, zero-phase-error feedforward |
| 238-269 | Grey-model PID |
| 270-277 | Servo PID with low-speed friction (Stribeck model) |
| 278-291 | Three-loop servo PID and two-mass servo |
| 292-306 | MATLAB to C++ conversion and real-time turntable control |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
