# Two-Wheel Balancing Infantry Embedded Control and Simulation Notes (RM2024 season)

<!-- source: https://bbs.robomaster.com/article/9533 -->
<!-- section: embedded/balance-control -->
<!-- about: Notes on modeling, simulating and controlling a two-wheel balancing infantry with LQR, including torque-to-current conversion for LK-TECH 9025 motors. -->

Working notes by one embedded control developer (team not stated) on a two-wheel balancing infantry without legs, written October to November 2023 for the 2024 season. Covers dynamics, LQR in MATLAB, Simscape and Webots simulation, and LK-TECH 9025 motor torque control over CAN.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202311/15/191229p7lfq0xoz773fj92.attach/%E5%B9%B3%E8%A1%A1%E6%AD%A5%E5%85%B5%E5%B5%8C%E5%85%A5%E5%BC%8F%E6%8A%80%E6%9C%AF%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9533) · 42 pages · 2024

## Key points

- The chassis uses LQR because the gain matrix K is solved offline and the MCU only does array multiplication, unlike MPC. The author finds PID too limited for wheel slip and ramp jumps. The gimbal stays on cascaded PID.
- Attitude for gimbal and chassis comes from the AHRS library in the open-source DJI C board code plus zero-drift calibration, which the author says is accurate enough.
- The Newtonian model assumes no wheel slip or jumping, ignores motor friction and inductance, and is linearized near upright. It splits into a balance subsystem (position, pitch) and a turning subsystem (yaw), each with one torque input.
- Open-loop eigenvalues of the balance subsystem are 0, 0, +20.2 and -20.2, so it is unstable without control. The controllability and observability matrices both have rank 4, so LQR can be applied.
- MATLAB example values: wheel radius 0.0925 m, track 0.55 m, center of mass 0.15 m above the axle, wheel 0.88 kg, body 13 kg. Weights are Q = diag(10, 25, 50, 30) and R = 10, tested from a 0.43 rad initial tilt.
- Tuning advice: larger Q speeds up response and cuts overshoot but costs energy, and too much can destabilize the robot. Larger R saves effort but slows response, and too much leaves too little control authority.
- The motor runs in torque mode, since LQR outputs torque. Its current command of -2000 to 2000 maps to -32 to 32 A. The author reports about 10 Nm measured peak, against a listed peak of 4.5 Nm.
- Current is capped at 30 A (command 1875, about 9.6 Nm) to protect the motor and avoid high-frequency vibration. That gives about 195.3 command counts per Nm, with code limiting torque to 9 Nm.
- Check the code before reuse. The Simscape script overwrites its computed LQR gain with a hand-typed one, and the Webots controller uses PID loops at a 2 ms step, not LQR.
- The log says the first LQR code ran on 2 October 2023 with fast position convergence. Later entries cover smoothing the remote speed command, filtering speed and position, and fixing yaw wobble when turning in place.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Change log and introduction |
| 3-5 | Control method choice, references, video links, development log |
| 6-9 | Classic inverted pendulum model and MATLAB matrices |
| 10-16 | Wheel and body dynamics, forward and turning motion |
| 17-19 | State equations and decoupling into two subsystems |
| 19-23 | Stability, controllability and observability checks |
| 23-27 | LQR theory, Q and R tuning, MATLAB simulation |
| 27-29 | Simscape Multibody model and scripts |
| 29-33 | Webots model, IMU and gyro setup |
| 33-37 | Webots C++ controller and PID code |
| 37-40 | LK-TECH 9025 torque mode and current conversion |
| 40-42 | Motor data structures and CAN decoding code |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
