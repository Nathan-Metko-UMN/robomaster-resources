# Wheel-legged robot control theory handbook (serial leg, 10-state LQR + VMC), unverified, 2026

<!-- source: https://github.com/jeffrey070318/infantry_balance_test -->
<!-- section: embedded/balance-control -->
<!-- about: Unverified 62-page handbook on wheel-legged balancing robots: serial-leg kinematics, 10-state LQR, VMC, Kalman filter, jumping and staged tuning. -->

A 62-page community handbook, dated August 2026, on controlling a wheel-legged balancing infantry, from kinematics to real-robot tuning. The file name itself warns that it is unverified and may contain many errors. It gives methods and formulas, not robot parameters or test results.

[Chinese PDF](https://raw.githubusercontent.com/jeffrey070318/infantry_balance_test/main/%E9%87%8D%E8%A6%81%E5%8F%82%E8%80%83%E8%B5%84%E6%96%99/%E8%BD%AE%E8%85%BF%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%8E%A7%E5%88%B6%E7%90%86%E8%AE%BA%E6%89%8B%E5%86%8C%EF%BC%88%E6%9C%AA%E9%AA%8C%E8%AF%81%EF%BC%8C%E5%8F%AF%E8%83%BD%E6%9C%89%E5%BE%88%E5%A4%9A%E9%94%99%E8%AF%AF%EF%BC%89.pdf) · [Repo](https://github.com/jeffrey070318/infantry_balance_test) · 62 pages · 2026

## Key points

- Target design: a serial leg with separately driven hip and knee, knee bending backward, and body-mounted motors working through an internal five-bar linkage. Both leg types reduce to a virtual leg (length L, angle), so the upper LQR + VMC layers can be shared, but the K matrix must be derived again per robot.
- Serial versus parallel leg: the serial leg can right itself after a fall and put one leg on a step. The parallel five-bar leg is stiffer and suits jumps and hard landings, but struggles to get up after tipping over.
- Model choice: 6 states per leg gives a 2x6 K (12 gain curves) plus a separate yaw PD. The 10-state whole-body model gives a 4x10 K (40 curves) with left-right coupling. The advice is to start with 6 states on flat ground and move to 10 for steps and self-righting.
- LQR recipe: derive the dynamics symbolically, linearize at upright, discretize with zero-order hold, then solve the discrete LQR. A continuous-time K may be unstable when used directly in a sampled loop. Set first weights with Bryson's rule (1 / max deviation squared) and check all closed-loop poles are inside the unit circle.
- Gain scheduling: solve K at many leg lengths and fit each element with a polynomial. A 4th-order fit stores 200 coefficients. Chebyshev bases are preferred over plain powers for numerical stability. A 2D fit over both leg lengths is suggested only after the 1D version works.
- VMC turns leg thrust and swing torque into joint torques with the Jacobian transpose. Sign errors here are called the most common bug, so compare the analytic Jacobian with a numerical difference before porting to C. Serial legs also need a second mapping from joint to motor torque.
- State estimation: a 2-state Kalman filter fuses IMU acceleration with wheel odometry for position and speed. When slip is detected, raise the wheel-speed noise by about two orders of magnitude. VQF is recommended over Mahony and EKF for low yaw drift. Check the quaternion order of the IMU driver.
- Fault handling covers lift-off, stuck legs, slip, center-of-mass offset and self-righting. For a stuck leg, thrust grows and target leg length shrinks with time, while wheel current drops to about 60%. During self-righting, LQR and VMC are bypassed and only leg-angle PID runs.
- Jumping is a six-state machine: ready, crouch, launch, tuck, landing, recover. Leg-length Kp is raised about 2 to 5 times and Kd 1.5 to 3 times. Start with weak jumps and test the leg-length step response first.
- Tuning order: single motors open loop, then legs locked with only wheel LQR rows active, then legs released, then driving and turning, then jumps. Add one module at a time. Skipping the locked-leg stage is named as a common cause of failure.
- Check polarity by pushing the robot and watching the response, not by expecting all gains to share one sign. If the body leans forward, the wheels must drive forward. Cut all motor output past a safe tilt angle and keep a hardware stop and padding ready.

## Where to look

| Pages | Topic |
|---|---|
| 6-8 | Leg types compared, serial versus parallel |
| 8-13 | Serial leg geometry, forward and inverse kinematics |
| 13-15 | Jacobian and numerical check |
| 15-17 | Internal five-bar transmission |
| 17-21 | 10-state and 6-state models, K matrix layout |
| 21-27 | Equations of motion, linearization, controllability, toolchains |
| 27-33 | LQR design, discretization, Q and R weights |
| 33-36 | Gain scheduling and one-step disturbance compensation |
| 36-39 | VMC torque mapping |
| 39-43 | IMU attitude, odometry, Kalman filter |
| 43-45 | Leg length, roll and gravity compensation |
| 45-47 | Lift-off, stuck leg, slip, self-righting |
| 47-49 | Jump state machine and tuning |
| 49-53 | Simulators and offline gain computation |
| 54-58 | C port, FreeRTOS tasks, staged tuning, safety |
| 59-62 | Index of team open-source projects and papers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
