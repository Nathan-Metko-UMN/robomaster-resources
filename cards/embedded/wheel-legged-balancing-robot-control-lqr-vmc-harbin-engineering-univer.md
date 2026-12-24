# Wheel-Legged Balancing Robot Control (LQR + VMC), Harbin Engineering University, 2023 paper

<!-- source: https://github.com/Serialist/wheel-legged-infantry -->
<!-- section: embedded/balance-control -->
<!-- about: Harbin Engineering University paper on balancing a five-bar wheel-legged robot with LQR and VMC, including numeric gains, speed estimation, lift-off detection and real robot tests. -->

A 12-page journal paper (Information and Control, 2023, vol. 52 no. 5) from Harbin Engineering University on controlling a two-wheeled robot with five-bar parallel legs, from dynamics to tests on a real robot. It does not mention RoboMaster, but the method applies to balancing infantry.

[Chinese PDF](https://raw.githubusercontent.com/Serialist/wheel-legged-infantry/main/document/%E8%BD%AE%E8%85%BF%E5%BC%8F%E5%B9%B3%E8%A1%A1%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%8E%A7%E5%88%B6_%E9%99%88%E9%98%B3.pdf) · [Repo](https://github.com/Serialist/wheel-legged-infantry) · 12 pages · Harbin Engineering University

## Key points

- Model: each leg is reduced to a virtual rod from wheel axle to hip, giving a wheel-legged inverted pendulum. Six states (leg angle, body position, body pitch and their rates) and two inputs (wheel torque, hip torque). Leg length change is ignored in this model.
- Gain scheduling: the model is linearized and LQR solved at every 10 mm of leg length, then each of the 12 gains is fitted with a cubic polynomial in leg length, so the robot can compute gains as the legs move.
- Simulation weights at 0.18 m leg length: Q = diag(1, 1, 500, 100, 5000, 1) and R = diag(1, 0.25). Body pitch gets the largest weight. The numeric A, B and K matrices are printed, so you can check your own model code against them.
- VMC turns leg thrust and hip torque into two joint motor torques through the transpose of the five-bar Jacobian. The authors also give a closed-form statics solution that they say matches VMC and is easier to run on a microcontroller.
- In Simscape Multibody, cascaded PID plus VMC also balanced, but accelerated more slowly, let the body tilt more and settled the leg angle more slowly than LQR plus VMC. The LQR version also stayed up under a constant 50 N horizontal push, a quarter of the model's weight.
- On the real robot, a 2 m/s step command was reached at t = 1.6 s with body pitch within 13 degrees either way. Inertias were partly identified from motor torque feedback and partly taken from CAD drawings, which the authors call only roughly accurate.
- Wheel encoders alone give the wrong speed because the motor stator turns with the leg link. The fix is to add body gyro rate, link rate from five-bar kinematics and encoder rate, then correct for leg swing and extension. It assumes no wheel slip.
- Other loops: PD for yaw rate, PD on the left-right leg angle difference to stop the legs splitting apart in turns, and PID plus gravity feedforward for leg length. Together they give 6 motor torques: 2 wheel and 4 joint.
- Lesson: soft leg gains absorb shocks but let the robot lean outward in turns. An added vertical acceleration loop was not stable because of joint gearbox backlash, so they used a proportional roll correction added with opposite signs to the two leg thrusts.
- Lift-off detection: wheel support force is estimated from joint torques and the accelerometer. Below 20 N the robot counts as airborne, and all LQR gains are zeroed except the two that hold the leg upright. It landed well in 5 of 5 tests; the example shown is a 20 cm step.
- Limits: jumping and recovery from a tip-over are not covered; the authors leave both to future work. When re-deriving the model, note that Eq. 5 prints a sine for the rod's vertical position where its own result needs a cosine.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Abstract, background and comparison with other wheel-legged robots |
| 2-3 | Pendulum model: variables, parameters, force equations, linearization |
| 4 | LQR design and gain fitting against leg length |
| 4-5 | Five-bar kinematics, VMC and the simpler statics solution |
| 5-6 | Numeric A, B, Q, R and K at 0.18 m leg length |
| 6-7 | Simulation: LQR versus cascaded PID, and 50 N push test |
| 7-8 | Real robot: parameter measurement, fitted gains, 2 m/s test |
| 8-9 | Wheel and body speed estimation |
| 9 | Yaw, leg split, leg length and roll control |
| 10 | Full control block diagram and support force estimate |
| 10-11 | Step drop test and airborne control |
| 11 | Conclusions, limits and future work |
| 11-12 | References |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
