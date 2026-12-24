# Wheel-legged balancing infantry control design, Harbin Engineering University, RoboMaster 2022

<!-- source: https://github.com/jeffrey070318/infantry_balance_test -->
<!-- section: embedded/balance-control -->
<!-- about: Harbin Engineering University's 2022 wheel-legged balancing infantry control: LQR scheduled by leg length, VMC for five-bar legs, roll control and liftoff detection, with test plots. -->

Browser printout of a Zhihu article (last edited September 2022) by a Harbin Engineering University team member on the control system of the team's 2022 balancing infantry: wheel-legged, with five-bar parallel legs. It covers the model, LQR and VMC control, simulation, robot tests and liftoff detection.

[Chinese PDF](https://raw.githubusercontent.com/jeffrey070318/infantry_balance_test/main/%E9%87%8D%E8%A6%81%E5%8F%82%E8%80%83%E8%B5%84%E6%96%99/Robomaster%E5%B9%B3%E8%A1%A1%E6%9C%BA%E5%99%A8%E4%BA%BA%E7%B3%BB%E7%BB%9F%E6%8E%A7%E5%88%B6-%E9%9F%AD%E8%8F%9C%E7%9A%84%E8%8F%9C.pdf) · [Repo](https://github.com/jeffrey070318/infantry_balance_test) · 14 pages · Wings of Dream, Harbin Engineering University · 2022

## Key points

- The model treats the robot as a wheel, a rod (wheel axle to hip) and a body. It has six states (rod angle, wheel position, body pitch and their rates) and two inputs (wheel torque, hip torque). Leg length change is ignored in the dynamics.
- MATLAB symbolic tools solve the nonlinear equations and linearize them at upright rest. The LQR gain is recomputed every 10 mm of leg length, and each of its 12 elements is fitted with a cubic polynomial in leg length, so the robot can adjust gains as the legs move.
- Virtual model control turns the wanted leg thrust and hip torque into the two joint motor torques of each leg, using the transpose of the five-bar linkage Jacobian. The forward kinematics are derived in closed form.
- Worked example at 0.18 m leg length: Q = diag(1, 1, 500, 100, 5000, 1) and R = diag(1, 0.25). The numeric A, B and K matrices are printed, so you can check your own LQR script against them. The masses, lengths and inertias behind A and B are not listed.
- In a Simscape Multibody simulation with a 1.5 m/s speed step, body pitch stays within about 0.05 rad while the legs lean about 0.2 rad. The wheel first rolls backward to put the center of mass ahead of it.
- On the real robot, a 2 m/s step is reached in roughly 1.5 to 2 s. Legs lean up to about 0.9 rad and body pitch peaks near 0.2 rad, clearly more than in the simulation, which used a smaller step.
- Parameters: masses were weighed and wheel inertia was identified from motor torque feedback. Body inertia and center of mass came from the CAD drawings, which the author admits is less accurate. The controller still worked.
- Turning uses a PD loop on yaw rate, added with opposite signs to the wheel torques. That torque difference also swings the legs apart into a split, so a second PD loop on the leg angle difference holds them together.
- Leg length uses PID plus gravity feedforward to act like a spring and damper. Target lengths come from the wanted roll and ground slope, to keep the body level. Kp should be low for good damping, but then the robot leans outward in turns, so a proportional roll term is added to the two leg thrusts with opposite signs.
- Liftoff is detected by estimating the ground force on each wheel from joint torque feedback and the accelerometer. In a drop from a 20 cm step the estimate fell from about 90 N per wheel to around zero, with landing about 0.22 s after reaching the edge.
- The balance controller cannot hold attitude once both wheels are airborne, so the robot switches strategy after liftoff. Photos show a stable ramp jump, but the text explaining the airborne control is mostly cut off here.
- Print quality: two figures failed to load, including the model diagram on page 1, and the site header hides lines at the top of most pages. Look up the original Zhihu article if you need every equation.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | Model definition, symbols and equations of motion |
| 3-4 | State-space model and linearization |
| 4-5 | LQR and gain fitting against leg length |
| 5-6 | Five-bar leg kinematics and virtual model control |
| 6-8 | Simulation, numeric matrices, Q and R weights, step response |
| 8-9 | Real robot parameters, fitted gains and 2 m/s test |
| 10 | Turning, leg coordination, leg length and roll control |
| 11 | Full control block diagram |
| 11-13 | Ground force estimate and 20 cm drop test |
| 14 | Ramp jump photos and references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
