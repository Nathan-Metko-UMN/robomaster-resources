# Yaw Gimbal Auto-Aim Controller: LQR, Feedforward and ESO Math (NJUST, 2026)

<!-- source: https://github.com/LamdaDay/YAW_Auto_Controller -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: Short math reference for a yaw gimbal auto-aim controller using LQR, torque feedforward and a disturbance observer. -->

A 4-page math note dated 16 May 2026 from Nanjing University of Science and Technology. It defines the yaw-axis gimbal controller in the Yaw_Auto_Controller repository, which is meant to pair with Tongji University's auto-aim. It holds equations only: no gains, plots or test results.

[Chinese PDF](https://raw.githubusercontent.com/LamdaDay/YAW_Auto_Controller/main/%E5%8D%95%E8%BD%B4%E4%BA%91%E5%8F%B0%E6%9C%80%E4%BC%98%E6%8E%A7%E5%88%B6%E5%99%A8%E8%AE%BE%E8%AE%A1.pdf) · [Repo](https://github.com/LamdaDay/YAW_Auto_Controller) · 4 pages · Nanjing University of Science and Technology · 2026

## Key points

- The yaw motor and load are modeled as one rotating inertia J with viscous damping B, driven by motor torque plus a lumped disturbance: J*dw/dt + B*w = tau + d. The states are angle and angular speed.
- Vision must supply target angle, speed and acceleration, not just an angle. The controller tracks this trajectory directly, so an auto-aim that outputs only angle does not fit without changes.
- Feedforward torque has three parts: J times target acceleration, B times target speed, and a Coulomb friction term smoothed with tanh(target speed / a threshold speed).
- LQR feedback acts only on angle error and speed error, both defined as measured minus reference, so the gains are subtracted. Mind this sign when porting the code.
- A third-order extended state observer (ESO) estimates angle, speed and a normalized disturbance z3. Its input gain is b0 = 1/J, and its input is last cycle's torque or a blend with measured torque.
- The observer needs one tuning number, bandwidth w0: the three gains are 3*w0, 3*w0^2 and w0^3.
- Disturbance compensation is -K_ESO*z3/b0. A gate switches it on or off based on auto-aim mode, an enable flag, and thresholds on angular speed and reference acceleration.
- Order within one cycle: update the ESO, compute errors, feedforward, LQR torque, then optional ESO compensation. Output is soft-limited, a bias is added, then motor torque and slew-rate limits apply.
- J and B come from a model identified for auto-aim mode. The note leaves out all values and says they live in firmware parameters, online tuning or a MATLAB tuning script.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Yaw axis dynamics and state-space model |
| 2 | Reference trajectory, feedforward and LQR law, ESO equations |
| 3 | Observer gains, disturbance compensation, final torque, execution order and limits |
| 3-4 | Symbol table with units |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
