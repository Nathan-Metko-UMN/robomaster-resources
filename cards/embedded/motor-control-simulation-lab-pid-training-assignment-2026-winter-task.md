# Motor control simulation lab: PID training assignment (2026 winter task)

<!-- source: https://github.com/AlexdeyCheng/2026_winter_TTTTask -->
<!-- section: embedded/tutorials -->
<!-- about: Training lab from Harbin Engineering University: write speed and angle PID loops for a DC motor simulated on a microcontroller, with set tests. -->

An 8-page lab handout by the embedded control group of the Harbin Engineering University RoboMaster team, used as a 2026 winter training task. Trainees write PID control for a DC motor that is simulated on the microcontroller, so no real motor is needed.

[Chinese PDF](https://raw.githubusercontent.com/AlexdeyCheng/2026_winter_TTTTask/main/2026%E7%94%B5%E6%9C%BA%E6%8E%A7%E5%88%B6%E7%B3%BB%E7%BB%9F%E4%BB%BF%E7%9C%9F%E5%AE%9E%E9%AA%8C%E8%AF%B4%E6%98%8E.pdf) · [Repo](https://github.com/AlexdeyCheng/2026_winter_TTTTask) · 8 pages · Chuangmeng Zhiyi, Harbin Engineering University · 2026

## Key points

- The motor is a compiled library (motor_simulation.lib plus a header) that runs on the microcontroller. Your code reads current, speed and angle, computes a voltage, and passes it back with the time step.
- The model is a voltage-driven DC motor with inertia, damping, constant friction, torque constant, back-EMF constant, resistance and inductance. Load torque is assumed to be zero.
- The sample main.c uses STM32 HAL and a DWT cycle-counter timer to measure the real loop period, with a 1 ms delay per loop. The DWT setup value and all PID functions are left blank for the trainee.
- Speed loop tests: a 10 rad/s step, a ramp that rises 1 rad/s every second, and a 10 rad/s sine. For the sine, find the frequency where output amplitude falls to 0.707 of the input (the bandwidth).
- Angle loop tests: build both a single-loop and a cascade controller, then compare response speed, accuracy and disturbance rejection. Inputs are a 2*pi rad step and a 2*pi rad sine, again to the 0.707 point.
- Disturbance test: hold the angle at 0 rad, add 10 V at the motor voltage input, and compare how the single-loop and cascade controllers react.
- Results must be shown as target and response curves plotted together, using a serial plotting tool or Ozone.
- Extension tasks: derive the motor transfer function, analyze it in MATLAB with root locus and Bode plots, add feedforward or an improved PID, and filter noise added to the feedback signal.
- The handout does not teach PID. It lists six Chinese blog posts on basics, cascade loops and anti-windup, and gives no gains, solutions or pass limits.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | Systems background: spring-damper example, linear time-invariant systems, transfer functions, feedback |
| 3 | DC motor equivalent circuit and model |
| 4-5 | Simulation library header: parameters, motor structure and functions |
| 5-7 | Example main.c with blanks to fill in |
| 7 | PID reading list; speed and angle loop test requirements |
| 8 | Plotting requirement and extension tasks (MATLAB, feedforward, filtering) |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
