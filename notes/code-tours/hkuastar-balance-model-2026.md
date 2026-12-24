# Code tour: Balance-Model-2026: wheel-legged robot dynamics and LQR gains in MATLAB (HKU Astar, 2026)

<!-- source: https://github.com/HKUAstar/Balance-Model-2026 -->
<!-- section: embedded/balance-control -->
<!-- about: MATLAB scripts from HKU Astar that model a wheel-legged robot, solve its balance angles and print LQR gains as C arrays, with optional fits over leg length. -->

Three MATLAB scripts that turn a Newton-Euler model of a robot with two wheels and two legs into a 4x10 LQR gain matrix and balance angles, printed as C arrays. They run offline on a PC. The repository has no robot firmware or simulation, only C usage examples.

[Repository](https://github.com/HKUAstar/Balance-Model-2026) · HKU Astar (The University of Hong Kong) · 2026 · license: not stated · commit `cc36396` of 2026-04-20 · [README notes](../repos/hkuastar-balance-model-2026.md)

## How it runs

1. `simplify_dynamics_v2.m` declares the symbols, writes 16 raw force and torque equations, then states 5 final ones: horizontal momentum, body pitch, right leg, left leg, yaw. It saves `eq1` to `eq5` in `dynamics_v2.mat`.
2. `apply_kinematics_v2.m` loads that file and replaces wheel, leg and body accelerations using rolling without slip, wheels on the ground, and a body point midway between the hips. It saves `eq1_new` to `eq5_new` in `dynamics_new_coords.mat`.
3. `compute_lqr_v2.m` Part 1 sets the masses, inertias and lengths. Parts 2 and 3 load `dynamics_new_coords.mat` and replace `ddtheta_wl` and `ddtheta_wr` with body, yaw and leg terms.
4. `compute_lqr_v2.m` Parts 4 and 5 differentiate the equations to get M (5x5), B (5x4) and g (5x1) in M*ddq = B*u + g, then insert the numeric parameters.
5. `compute_lqr_v2.m` Part 6 sets speeds and torques to zero and solves `g(2)`, `g(3)` and `g(4)` for body, right leg and left leg angle. It keeps the solution nearest zero for each.
6. `compute_lqr_v2.m` Parts 7 and 8 linearize at that point and build `A_num` (10x10) and `B_num` (10x4). States are position, yaw, left leg, right leg and body pitch, each followed by its rate.
7. `compute_lqr_v2.m` Parts 9 to 11 print the controllability rank, set `lqr_Q` and `lqr_R`, and call `lqr` to get `K`.
8. With `enable_fitting = true`, `compute_lqr_v2.m` fits each gain and balance angle as a quadratic in left and right leg length. It prints `K_Fit_Coefficients[40][6]` and `Offset_Fit_Coefficients[3][6]` as C arrays.
9. `compute_lqr_v2.m` Part 14 saves `lqr_results.mat`. A fitting run also saves `lqr_fitting_results.mat`.
10. On the robot, your own firmware evaluates the fits and computes u = -K*(x - x_eq). `README.md` has C examples for fixed and variable leg length.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/HKUAstar/Balance-Model-2026/blob/cc363967dcbdc48b814328b47f00a76d9158221e/README.md) | Overview in Chinese: state and torque order, workflow, parameter tables, sign conventions, C examples, two reference links |
| Derivation document (Markdown file with a Chinese name ending in -v2.md) | Full written derivation. Script comments cite its sections 1.4, 3.1 to 3.5, 4.1 to 4.3 and 5.0. Its text was not available for this tour |
| [`simplify_dynamics_v2.m`](https://github.com/HKUAstar/Balance-Model-2026/blob/cc363967dcbdc48b814328b47f00a76d9158221e/simplify_dynamics_v2.m) | Run first. Symbol list, 16 raw equations, 5 final equations, output `dynamics_v2.mat` |
| [`apply_kinematics_v2.m`](https://github.com/HKUAstar/Balance-Model-2026/blob/cc363967dcbdc48b814328b47f00a76d9158221e/apply_kinematics_v2.m) | Run second. Motion constraints, substitution table `kinematics_subs`, output `dynamics_new_coords.mat` |
| [`compute_lqr_v2.m`](https://github.com/HKUAstar/Balance-Model-2026/blob/cc363967dcbdc48b814328b47f00a76d9158221e/compute_lqr_v2.m) | Run third. Main script: parameters (Part 1), balance point (Part 6), linearization (Parts 7 and 8), weights (Part 10), LQR (Part 11), leg length fit, saving (Part 14) |
| [`.gitignore`](https://github.com/HKUAstar/Balance-Model-2026/blob/cc363967dcbdc48b814328b47f00a76d9158221e/.gitignore) | Git ignore rules. Contents were not available for this tour |

## To run it on your robot

- Body, in `compute_lqr_v2.m` Part 1: `m_b_val` 7.846 kg, `I_b_val` 0.150 kg*m^2, `l_b_val` 0.055 m (center of mass to pitch axis), `I_yaw_val` 0.465 kg*m^2, `theta_b0_val` 0 rad.
- Wheels, same Part 1: `R_val` 0.055 m radius, `R_w_val` 0.225 m (half the track width), `m_wl_val` and `m_wr_val` 0.19 kg, `I_wl_val` and `I_wr_val` 0.000207897 kg*m^2.
- Legs, Part 1, at 0.20 m: `m_l_val` 1.62 kg, `I_l_val` 0.0339 kg*m^2, `l_l_d_val` 0.0847 m, `theta_l0_val` 0.815 rad, and the `_r` values. The comment measures `l_l_d_val` from the wheel axle, but the leg equations use it as a lever arm about the hip.
- For variable leg length, replace the `Leg_data` table in `compute_lqr_v2.m` with your own leg inertia and center of mass data at each length. The table itself was not visible for this tour.
- Keep `g_val` at -9.81: up is positive. With that sign, a positive `l_b_val` and zero `theta_b0_val` place the body center of mass below the pitch axis. If yours is above it, set `theta_b0_val` to about pi.
- Tune the weights in `compute_lqr_v2.m` Part 10: `lqr_Q` = diag([100, 1, 4000, 1, 1000, 10, 1000, 10, 40000, 1]) and `lqr_R` = diag([1, 1, 10, 10]).
- In your firmware, match the torque order: right hip, left hip, right wheel, left wheel. Hip torques act on the body and wheel torques on the leg, so a positive wheel value drives the wheel backward. Check every sign before driving motors.
- Supply all 10 states in script order, in SI units and radians, plus both leg lengths in meters for the fit. Position is the midpoint of the hips, not the wheels. `README.md` measures angles from the negative Z axis. The scripts have no state estimator.

## Worth reusing

- `compute_lqr_v2.m` as a gain generator for a similar robot. Needs `dynamics_new_coords.mat`, symbolic math (`syms`, `solve`) and the control functions `lqr` and `ctrb`.
- Balance point solver, Part 6 of `compute_lqr_v2.m`: finds nonzero rest angles caused by offset centers of mass. Needs a g vector where each equation holds one angle.
- Extraction of M, B and g by differentiation, Part 4 of `compute_lqr_v2.m`. Works for other equations that are linear in acceleration and torque. Needs symbolic math.
- C examples in `README.md` that evaluate the quadratic gain and offset fits and apply u = -K*(x - x_eq). They are plain C and depend only on the printed coefficients.
- Constraint table `kinematics_subs` in `apply_kinematics_v2.m`, as a base for a changed wheel-legged model. It uses the symbol names from `simplify_dynamics_v2.m`.

## Watch out

- The `.mat` files listed in `README.md` are not in the repository. Run `simplify_dynamics_v2.m`, then `apply_kinematics_v2.m`, then `compute_lqr_v2.m`, or the `load` calls fail.
- `README.md` and `compute_lqr_v2.m` disagree: body mass 15.564 kg against 7.846 kg, and different Q and R. The README also puts parameters in Part 5 and weights in Part 11. They are in Parts 1 and 10.
- The `README.md` R table lists wheel torques first, but the control vector has hip torques first. Copying its diag[50, 50, 1, 1] into `lqr_R` would put the large weights on the hips.
- `simplify_dynamics_v2.m` does not eliminate forces symbolically. The 5 final equations are typed in and compared with a second typed copy, so its "consistent" messages do not prove the derivation.
- The model assumes no wheel slip, both wheels on the ground and equal vertical load on both. Body pitch equation `eq2` has no hip acceleration term. Expect errors in jumps, hard turns and strong acceleration.
- The script calls any controllability rank below 10 normal and continues. It also prints success for the balance point without testing the residual. Read both numbers yourself.
- Leg length is a fixed parameter in the model, not a state. Leg length control and the conversion from joint motors to leg torque are not in the scripts. The C examples have no torque limits or fall detection.
- Part of `compute_lqr_v2.m` was cut from the source used here, from the `lqr` call to the fit printout, including `Leg_data` and the `enable_fitting` default. No license is stated, so ask HKU Astar before reuse.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
