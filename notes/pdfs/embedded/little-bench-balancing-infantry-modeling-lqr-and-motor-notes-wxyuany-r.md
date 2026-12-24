# Little Bench: balancing infantry modeling, LQR and motor notes (WXyuany repo, RM2024)

<!-- source: https://github.com/WXyuany/Robomaster -->
<!-- section: embedded/balance-control -->
<!-- about: Modeling, LQR design, Simscape and Webots simulation, and MF9025 torque control for a two-wheel balancing infantry, with code. -->

A 42-page technical document on a two-wheel balancing infantry without legs, written in October 2023 for the 2024 season and shared in the WXyuany/Robomaster repository. It goes from equations of motion to LQR, simulation and motor torque commands. The team is not named.

[Chinese PDF](https://raw.githubusercontent.com/WXyuany/Robomaster/main/%E5%8F%82%E8%80%83%E6%96%87%E7%8C%AE/%E5%B0%8F%E6%9D%BF%E5%87%B3%E5%BC%80%E6%BA%90.pdf) · [Repo](https://github.com/WXyuany/Robomaster) · 42 pages · 2024

## Key points

- Control choice: LQR for the balancing chassis, because the Riccati equation is solved offline and the microcontroller only multiplies by a gain matrix K. MPC was judged heavier to compute, and plain PID too limited for wheel slip and ramp jumps. The gimbal stays on cascaded PID.
- The Newtonian model assumes no wheel slip, no jumping, and no motor friction or inductance. It is linearized near upright, then split into a balance subsystem (position, pitch) and a turning subsystem (yaw), each with one torque input.
- Parameters in the LQR script: wheel radius 0.0925 m, wheel spacing 0.55 m, wheel mass 0.88 kg, body mass 13 kg, center of mass 0.15 m above the axle.
- Open-loop eigenvalues of the balance subsystem are 0, 0, +20.2 and -20.2, so it falls without control. MATLAB rank checks give 4 for both controllability and observability.
- Starting LQR weights are Q = diag(10, 25, 50, 30) for position, velocity, pitch and pitch rate, with R = 10. The simulation starts from a 0.43 rad tilt, and a second run raises the pitch weight and lowers the position weight.
- Torque command for the LK-TECH MF9025 wheel motor: CAN current value = torque in Nm x 195.3, based on 0.32 Nm/A and a range of -2000 to 2000 for -32 A to 32 A. The author caps current at 30 A (value 1875, about 9.6 Nm) and limits code output to 9 Nm.
- The author reports about 10 Nm measured peak from the MF9025, against 4.5 Nm on the seller's data sheet. The 30 A cap is meant to protect motor life and avoid high-frequency vibration at the limit.
- The log says the first LQR code ran on 2023-10-02 with fast position convergence. Later entries cover smoothing the remote speed command, filtering chassis speed and position, and fixing a wobble when yawing in place.
- Check the scripts before reuse. On page 8 the cart and body masses look swapped between the table and the code, and on page 28 the computed LQR gain is overwritten by a hand-set [0 -100 0 -2].
- The Webots example is a PID demo, not LQR: pitch angle gain 30, pitch rate gain 5, yaw gains 5 and 1, and a speed loop, all at a 2 ms step. The C++ controller is printed in full.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Change log and why LQR was chosen |
| 3-5 | Papers, video links and development log |
| 6-9 | Classic inverted pendulum model and MATLAB script |
| 10-17 | Wheel and body dynamics, forward and turning motion |
| 17-19 | State equations and decoupling |
| 19-23 | Stability, controllability and observability |
| 23-27 | LQR theory, MATLAB script and simulation results |
| 27-29 | Simscape Multibody model and helper functions |
| 29-33 | Webots model, IMU and gyro setup |
| 33-37 | Webots C++ PID controller code |
| 37-40 | MF9025 torque control and torque-to-current conversion |
| 40-42 | CAN data structures and decoding code for DJI and LK motors |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
