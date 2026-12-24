# wheel_legged: MPC balance controller for a wheel-legged robot, simulated in Webots

<!-- source: https://github.com/JianBoLiao/wheel_legged -->
<!-- section: embedded/balance-control -->
<!-- about: Webots simulation of a wheel-legged robot using a C++/Eigen MPC controller and a MATLAB model script; runs very slowly because it has no QP solver. -->

A Webots simulation of a wheel-legged robot balanced by a model predictive controller (MPC) written in C++ with Eigen. A MATLAB script derives the state equations. Published by JianBoLiao; team not stated. It runs in simulation, but the author says very slowly.

[Repository](https://github.com/JianBoLiao/wheel_legged) · C++ · license: not stated · last change 2024-07-27

## What you need

- Webots simulator (version not stated)
- Visual Studio 2022 (the author expects other versions to work)
- Eigen C++ matrix library (version not stated)
- MATLAB, for the state-equation script (version not stated)

## Build and run

1. For the theory, start with the Dr. Can MPC video on Bilibili linked in the README. The author extends its derivation with a target state Xd.
2. Read the MATLAB version of the MPC before the C++ code, which follows the same logic. The top level lists no separate MATLAB MPC file, so look in the README and the documentation folder.
3. Download Eigen from eigen.tuxfamily.org and add it to the Visual Studio project; the README links a Chinese blog post for this step.
4. Use `wheelRobot_HUSTRobocon.m` to see how the A and B matrices are derived as functions of leg length L.
5. The README gives no steps for building the controller or opening the simulation. The likely starting points are the `controllers/` and `world/` folders.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/JianBoLiao/wheel_legged/blob/main/README.md) | MPC derivation notes, C++ code walkthrough, control loop and list of open problems (Chinese) |
| MPC... debd406d16c64635b70d1e0b600d8156/ | Folder with a Chinese name meaning "MPC wheel-legged control documentation"; contents not checked |
| [`controllers/`](https://github.com/JianBoLiao/wheel_legged/tree/main/controllers) | Controller folder; by its name, the C++ Webots controller code |
| [`world/`](https://github.com/JianBoLiao/wheel_legged/tree/main/world) | World folder; by its name, the Webots simulation scene |
| [`wheelRobot_HUSTRobocon.m`](https://github.com/JianBoLiao/wheel_legged/blob/main/wheelRobot_HUSTRobocon.m) | MATLAB script, credited to Wu Zhiyuan, that computes the A and B state matrices |

## Good to know

- Main limit: the optimum is found with a direct inverse of the H matrix, not a QP solver. The author calls the result extremely slow and says the demo video was sped up.
- The author recommends moving to a proper solver such as OSQP, but could not get it configured in Visual Studio.
- The solve shown in the README is unconstrained: it applies no motor torque or other input limits inside the optimization.
- The model has 6 states (virtual leg angle, wheel position, body pitch, and the rate of each) and 2 outputs: wheel torque T and leg torque Tp.
- Settings shown: horizon N = 200, Q = diag(10, 10, 200, 100, 100, 1), F = Q, R = identity. The author says tuning is unfinished.
- Each loop reads leg length L, recomputes A and B, and rebuilds the MPC matrices, because the dynamics change with leg length.
- T is split equally between two wheels. Virtual model control (VMC) turns Tp into leg motor torques, and a PID term keeps the two legs from splitting apart.
- The state-space and kinematic model comes from a Zhihu article on balancing infantry control, attributed to Harbin Engineering University. That article uses LQR; the MPC reuses its model.
- No license is stated. The README covers simulation only, with no embedded code or real-robot results, and calls the code somewhat messy. Created and last changed 2024-07-27.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
