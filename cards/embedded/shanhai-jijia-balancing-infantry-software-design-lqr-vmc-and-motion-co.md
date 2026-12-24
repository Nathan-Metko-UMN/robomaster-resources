# Shanhai Jijia balancing infantry software design: LQR, VMC and motion control (RM2025)

<!-- source: https://bbs.robomaster.com/article/696393 -->
<!-- section: embedded/balance-control -->
<!-- about: Control design for a 2025 wheel-legged balancing infantry: LQR model, VMC, yaw control, lift-off detection, slip compensation, power limits and known faults. -->

Control design write-up for the 2025 wheel-legged balancing infantry of team Shanhai Jijia, by its embedded developer, dated April 2025. It goes from the dynamics model to the observer, gimbal and known faults. It is a first attempt by a new team without a supercapacitor.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/01fb8a80fdd649669b84168e538bb5791743393418916/%E8%BD%AF%E4%BB%B6%E8%AE%BE%E8%AE%A1plus.pdf) · [Forum post](https://bbs.robomaster.com/article/696393) · 20 pages · Shanhai Jijia (school not stated) · 2025

## Key points

- Each five-bar leg is reduced to a second-order inverted pendulum and gets its own LQR; separate controllers then couple the two legs. MATLAB solves and linearizes the model, and the gain matrix is fitted as a function of leg length. The author now thinks Shanghai Jiao Tong's modeling method may be better.
- Virtual work (VMC) turns leg thrust and equivalent hip torque into two joint motor torques. Going through the foot point's x-y velocity gives a much shorter Jacobian than differentiating the forward kinematics directly.
- Normal leg length control is PD plus a gravity feedforward, acting like a spring-damper. Self-righting uses inverse kinematics, feedforward and LQR joint angle control instead. A PD loop on the angle difference between the legs keeps them in step.
- Yaw PD copied from another open-source project never tuned well, so the author modeled yaw and used LQR. A two-loop version (angle, then rate) allows a yaw rate limit, which prevents rollover in fast turns and helps limit power.
- Lift-off is detected from the estimated ground support force. In the air, all LQR gains except the leg-angle ones are zeroed so the legs just stay vertical. Wheel slip, for example on small projectiles, is handled by a Kalman filter fusing wheel speed with the accelerometer.
- Motor choice mistake: the MF9025 35T has too low a no-load speed, so torque faded near the target speed and the robot fell. Wheel torque cannot simply be clamped to save power, because balance needs the full computed torque.
- Power is the main unsolved problem. Starting draws a far higher peak than steady driving, and a wall jam or collision can exceed the limit and cut chassis power, which happened at the 2025 RMUL. Limits adapted from Shanghai Jiao Tong's work were set very conservatively.
- Inspection tip: steady driving draws too little power to pass the RMUL power check, and pushing the stick for long triggers loss-of-control detection. Turning the gimbal aside so the chassis also has to rotate raised the draw enough.
- Observer: the loop period is 0.002 s. Computing leg length rate exactly from the kinematics was much smoother than differencing. Second derivatives still need differencing plus a first-order low-pass filter. Motor power is estimated from a fitted formula checked with a power meter.
- Admitted faults: falls on ramp jumps when the ramp hits the leg or pitch trips the loss-of-control check, drift while spinning from a rear-heavy chassis, and displacement windup against walls. Leg twitching was unexplained, and one miscopied formula cost a month.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | LQR background and Riccati equation |
| 2-4 | Leg dynamics model, linearization and gain fitting |
| 5-8 | Five-bar kinematics and VMC torque mapping |
| 8-9 | Leg length control and two-leg coordination |
| 9-10 | Yaw control, single and double loop LQR |
| 10-12 | Lift-off detection and step-down test |
| 12-13 | Speed estimation and slip compensation |
| 13 | Self-righting, loss-of-control detection, fast turns |
| 13-14 | Power control, motor choice, spinning and jumping |
| 15 | Simscape simulation models |
| 15-18 | Observer structs, filtering and motor power estimate |
| 19 | Gimbal pitch and yaw control |
| 19-20 | Known problems and future plans |
| 20 | Project story and references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
