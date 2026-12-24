# HKU Astar Balance-Model-2026: wheel-legged robot dynamics model and LQR design, 2026

<!-- source: https://github.com/HKUAstar/Balance-Model-2026 -->
<!-- section: embedded/balance-control -->
<!-- about: MATLAB scripts and a Newton-Euler derivation from HKU Astar that compute LQR gains and equilibrium offsets for a two-wheel, two-leg balancing robot across leg lengths. -->

MATLAB scripts and a written Newton-Euler derivation for a wheel-legged robot with two driven wheels and two independent legs, by HKU Astar. They produce LQR gains and equilibrium offsets to paste into C code, for one leg length or fitted over a range. It is a modeling tool, not robot firmware.

[Repository](https://github.com/HKUAstar/Balance-Model-2026) · MATLAB · HKU Astar (The University of Hong Kong) · 2026 · license: not stated · last change 2026-04-20 · **[Code tour](../code-tours/hkuastar-balance-model-2026.md)**

## What you need

- MATLAB (version and toolboxes not stated)
- Symbolic math and LQR functions in MATLAB, inferred from the described workflow
- Measured robot parameters: masses, inertias, wheel radius, half track width, center-of-mass distances
- Leg inertia and center-of-mass position at several leg lengths, for the variable-length fit

## Build and run

1. Run `simplify_dynamics_v2.m` to reduce the equations of motion. The README lists `dynamics_v2.mat` as the simplified result.
2. Run `apply_kinematics_v2.m` to apply the kinematic constraints and extract M, B and g. The README lists `dynamics_new_coords.mat` as the result.
3. In `compute_lqr_v2.m`, enter your robot's physical parameters in Part 5 and the Q and R weights in Part 11.
4. For one leg length, set `enable_fitting = false` and run `matlab -batch "run('compute_lqr_v2.m')"`. It prints K and the equilibrium offsets and saves `lqr_results.mat`.
5. For variable leg length, set `enable_fitting = true`, replace the `Leg_data` table with your own leg data, and run it again. Fit coefficients go to `lqr_fitting_results.mat`.
6. Copy the printed values into your controller and apply `u = -K * (x - x_eq)`. The README has C examples for both fixed and variable leg length.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HKUAstar/Balance-Model-2026/blob/main/README.md) | Workflow, state and input definitions, example parameters, Q and R weights, C code examples (in Chinese) |
| [`compute_lqr_v2.m`](https://github.com/HKUAstar/Balance-Model-2026/blob/main/compute_lqr_v2.m) | Main script: equilibrium solve, linearization, LQR gains, fitting across leg lengths |
| [`simplify_dynamics_v2.m`](https://github.com/HKUAstar/Balance-Model-2026/blob/main/simplify_dynamics_v2.m) | Simplifies the equations of motion and eliminates internal forces |
| [`apply_kinematics_v2.m`](https://github.com/HKUAstar/Balance-Model-2026/blob/main/apply_kinematics_v2.m) | Applies kinematic constraints and extracts the 5x5 M, 5x4 B and 5x1 g matrices |

## Good to know

- The model has 5 coordinates: horizontal body position, yaw, left leg angle, right leg angle, body pitch. The LQR state holds these and their rates (10 values). The 4 inputs are two hip and two wheel motor torques.
- Equilibrium angles are solved from g(q) = 0 instead of being assumed zero. They change with leg length, so the controller must subtract these offsets from the state.
- In fitting mode, each of the 40 K entries and 3 offset angles is a quadratic polynomial in left and right leg length, with 6 coefficients each. This allows the two legs to have different lengths.
- Example values: wheel radius 0.055 m, half track width 0.225 m, body 15.564 kg, wheel 0.187 kg, leg 1.205 kg, leg length 0.13 to 0.40 m. Replace all of them with your own; leg inertia and center of mass vary with length.
- Check the input order before tuning R. The README orders u as right hip, left hip, right wheel, left wheel, but labels R = diag[50, 50, 1, 1] as right wheel, left wheel, right hip, left hip. Confirm against the script.
- The README reports a controllability rank of 8, not 10. It attributes this to position and yaw being integrating states and says LQR still stabilizes the system. No simulation or robot test results are given to support this.
- The .mat files named in the README are not in the repository file list, so expect to generate them by running the earlier scripts first.
- The full derivation is a Markdown file with a Chinese name in the top folder. Angles are measured from the negative Z axis; torques follow the right-hand rule. References: 2023 Shanghai Jiao Tong and Harbin Engineering University wheel-legged releases.
- No license is stated. There is no embedded code beyond the README examples, and no simulation model or CAD. The README does not describe mapping hip torque to the joint motors of a specific leg linkage.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
