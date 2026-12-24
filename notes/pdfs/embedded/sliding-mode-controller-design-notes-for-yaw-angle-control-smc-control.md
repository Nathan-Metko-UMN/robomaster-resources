# Sliding Mode Controller Design Notes for Yaw Angle Control (SMC_Controller repo, 2025)

<!-- source: https://github.com/SadMei/SMC_Controller -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: Two-page derivation of a sliding mode controller for a yaw axis, from the motor model to the control law with feedforward; no tuning values or tests. -->

A 2-page math derivation of a sliding mode controller for a yaw angle axis, from the SadMei/SMC_Controller repository, dated 2025-04-29. The team is not stated. It covers theory only, with no gains, code or test data.

[Chinese PDF](https://raw.githubusercontent.com/SadMei/SMC_Controller/master/%E9%99%84%E4%BB%B6/%E6%BB%91%E6%A8%A1%E6%8E%A7%E5%88%B6%E5%99%A8%E8%AE%BE%E8%AE%A1.pdf) · [Repo](https://github.com/SadMei/SMC_Controller) · 2 pages

## Key points

- Plant model: a yaw axis with motor output current u as the input and angle and angular speed w as the states. J is called inertia, but the equation appears to read dw/dt = J*u, so J acts as a gain from current to acceleration. There is no friction or disturbance term.
- Sliding surface: s = c*e + de/dt with c > 0, where e is target angle minus actual angle. On s = 0 the error decays exponentially, and a larger c makes it converge faster.
- Stability: the Lyapunov function V = s^2/2 is used to show that the state reaches the surface, which needs s and its derivative to have opposite signs.
- Reaching law: ds/dt = -epsilon*sgn(s) - k*s, with positive gains. The author picks this exponential form to reach the surface sooner.
- Control law, rebuilt from garbled extracted equations: u = (1/J) * [target acceleration + c*(target speed - w) + epsilon*sgn(s) + k*s]. If you use a true inertia (torque = J*dw/dt), multiply by J instead and convert torque to current. Check the PDF before coding.
- The target acceleration feedforward term falls out of the derivation, and the author credits it for fast response. In practice you need a usable derivative of the yaw target.
- Gaps: the text does not cover chattering from the sgn term, output current limits, how to tune c, epsilon and k, or any comparison with PID.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Yaw model, sliding surface, Lyapunov condition and reaching law |
| 2 | Reaching and converging phases, final control output with feedforward |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
