# wbr_modeling: wheel-legged balancing robot modeling notes with MATLAB and C++ VMC code

<!-- source: https://github.com/CosmosMount/wbr_modeling -->
<!-- section: embedded/balance-control -->
<!-- about: Chinese notes with MATLAB and C++ code for modeling a wheel-legged balancing robot: Newton-Euler models, LQR gain fitting, VMC, jumping and odometry. -->

Chinese document set by CosmosMount (team not stated) on modeling and controlling a wheel-legged balancing robot. It covers three Newton-Euler models, VMC (virtual model control), LQR gain fitting, jumping and odometry. The Lagrangian, disturbance observer and state machine chapters are marked as still to be written.

[Repository](https://github.com/CosmosMount/wbr_modeling) · MATLAB · license: not stated · last change 2026-10-08

## What you need

- MATLAB with Symbolic Math Toolbox (version not stated)
- Control System Toolbox, for `lqr`
- A web browser to open `comparison.html`
- Your own `config_chassis.hpp` to use the C++ VMC headers; it is not in the repository

## Build and run

1. Set the shared body and wheel constants (masses, inertias, wheel radius and others) in `code/modeling/params.m`.
2. Choose a model folder: `cd code/modeling/single`, or `dual`, or `dual_offset`.
3. Regenerate `matrices.m` from the symbolic equations with `run('model.m')`.
4. Enter your leg calibration data, one row per leg length: hip-to-wheel distance, center-of-mass offset angle, hip-to-center-of-mass distance, inertia about the hip.
5. Fit the LQR gains with `run('fit.m')`; it prints the coefficients as C arrays for use in firmware.
6. Open `code/modeling/comparison.html` in a browser to compare the matrix coefficients of the three models under the same parameters.

## Where things are

| Path | What is there |
|---|---|
| [`01_introduction.md`](https://github.com/CosmosMount/wbr_modeling/blob/main/01_introduction.md) | System overview, control layers, coordinate and sign conventions |
| [`04_vmc.md`](https://github.com/CosmosMount/wbr_modeling/blob/main/04_vmc.md) | Mapping from foot force to joint torque for five-bar, parallel and offset-parallel legs |
| [`05_newton_euler_single.md`](https://github.com/CosmosMount/wbr_modeling/blob/main/05_newton_euler_single.md) | Single-leg model with both legs merged; defines the symbols used in the later chapters |
| [`06_newton_euler_dual.md`](https://github.com/CosmosMount/wbr_modeling/blob/main/06_newton_euler_dual.md) | Dual-leg model that adds yaw states |
| [`07_newton_euler_dual_with_offset.md`](https://github.com/CosmosMount/wbr_modeling/blob/main/07_newton_euler_dual_with_offset.md) | Dual-leg model with leg center-of-mass offset and an explicit equilibrium point |
| [`11_offground_and_jump.md`](https://github.com/CosmosMount/wbr_modeling/blob/main/11_offground_and_jump.md) | Support force calculation, lift-off detection and jump control |
| [`12_odometry.md`](https://github.com/CosmosMount/wbr_modeling/blob/main/12_odometry.md) | Kalman filter odometry that fuses IMU and wheel speed |
| [`16_leg_length_and_roll.md`](https://github.com/CosmosMount/wbr_modeling/blob/main/16_leg_length_and_roll.md) | Approximate relation of leg length to height and roll; marked as not yet verified |
| [`code/modeling/params.m`](https://github.com/CosmosMount/wbr_modeling/blob/main/code/modeling/params.m) | Physical parameters shared by all three models |
| [`code/modeling/dual_offset/`](https://github.com/CosmosMount/wbr_modeling/tree/main/code/modeling/dual_offset) | `model.m`, `matrices.m` and `fit.m` for the most detailed model |
| [`code/vmc/vmc_parallel.hpp`](https://github.com/CosmosMount/wbr_modeling/blob/main/code/vmc/vmc_parallel.hpp) | Class `VMCLink`, for the five-bar leg |
| [`code/vmc/vmc_serial.hpp`](https://github.com/CosmosMount/wbr_modeling/blob/main/code/vmc/vmc_serial.hpp) | Class `VMCParallel`, for the offset-parallel leg |

## Good to know

- The single model has 6 states and 2 inputs (wheel and leg torque). Both dual models have 10 states, including yaw, and 4 inputs: left and right wheel and leg torques.
- `model.m` builds the full nonlinear equations and linearizes them at the equilibrium point. That point is upright for `single` and `dual`; for `dual_offset` it is nonzero and changes with leg length and offset angle.
- Gains are scheduled on leg length: a quadratic in one length for `single`, and a 6-term quadratic in left and right lengths for the dual models, which also fit the equilibrium leg angles.
- The leg calibration data covers leg lengths of about 0.13 to 0.40 m. For another robot, replace this data and the constants in `params.m`.
- The VMC file names are crossed with their contents: `vmc_serial.hpp` holds the offset-parallel leg and `vmc_parallel.hpp` holds the five-bar leg. Go by the class names and comments.
- Chapters 08 to 10 (Lagrangian), 13 (disturbance observer) and 14 (state machine) are marked to be added. `15_leso.md` exists, but the README does not list it or give its status.
- There is no complete robot firmware: the code is MATLAB scripts plus two C++ headers. The README names no motors, boards or test robot and gives no measured results.
- No license is stated, so reuse terms are unclear; ask the author before copying code.
- The documents are in Chinese. This note is based on the README and file list, not on the chapters or code themselves.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
