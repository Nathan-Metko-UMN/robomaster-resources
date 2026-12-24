# Code tour: IK-Geo: analytic inverse kinematics for 6-axis robot arms, by rpiRobotics

<!-- source: https://github.com/rpiRobotics/ik-geo -->
<!-- section: embedded/engineer-control -->
<!-- about: Finds all joint-angle solutions for 6-axis robot arms from geometric subproblems, with MATLAB and Rust solvers, partial C++ ports and Python subproblems. -->

A math library, not robot firmware. Given an end-effector pose and the arm geometry, it returns every joint-angle set it finds. MATLAB is the main version, Rust has eight solver families, the Python shown covers only the subproblems, and some C++ solvers are unfinished. It has no motor or RoboMaster code.

[Repository](https://github.com/rpiRobotics/ik-geo) · license: BSD-3-Clause · commit `a3a1675` of 2025-09-12

## How it runs

1. Describe the arm. `Kinematics<6, 7>` in `rust/src/inverse_kinematics/auxiliary.rs` holds `h` (six unit joint axes) and `p` (seven link offsets), both written in the base frame with all joints at zero. MATLAB uses `kin.H` and `kin.P`.
2. Pick a solver. `matlab/automatic_IK/detect_intersecting_parallel_axes.m` tests which axes intersect or are parallel, then `rec_solver_6_DOF.m` or `rec_solver_7_DOF.m` prints the solvers that fit.
3. Call it with rotation `r` (3x3) and position `t`. Wrappers such as `ur5()` and `irb6640()` in `rust/src/inverse_kinematics/hardcoded/mod.rs` load a fixed geometry with `get_kin()` and call the general solver.
4. The solver in `rust/src/inverse_kinematics/mod.rs` removes the base and tool offsets to get `p_16`, then finds joints in turn. `spherical_two_parallel` solves q1, q3, q2, q5, then q4 and q6, looping over every branch.
5. Each step calls `subproblem1` to `subproblem6` in `rust/src/subproblems/mod.rs`. They return angles in radians from `atan2`. Subproblems 1 to 4 also return a flag that is true when the answer is only a least-squares fit.
6. Arms with fewer special axes need a search. `two_intersecting` runs `search_1d` over q4 from -PI to PI with 200 samples. `gen_six_dof` runs `search_2d` on a 100 x 100 grid of q1 and q2, then refines with Nelder-Mead (`auxiliary.rs`).
7. The Rust solvers return `(Vec<Vector6<f64>>, Vec<bool>)`: a list of joint sets and a least-squares flag for each. MATLAB returns `Q`, one solution per column, and `is_LS_vec`.
8. To check a result, `calculate_ik_error` in `rust/src/inverse_kinematics/setups.rs` runs `forward_kinematics` and adds the rotation and position error norms. The MATLAB `error` methods in `matlab/+IK_setups/` do the same.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/rpiRobotics/ik-geo/blob/a3a1675e1f01ad6f8f15f2cc787fa01472082a11/README.md) | Method summary, table of robot families with example arms, tutorial link, and links to improved forks |
| [`matlab/usage.m`](https://github.com/rpiRobotics/ik-geo/blob/a3a1675e1f01ad6f8f15f2cc787fa01472082a11/matlab/usage.m) | Short example call for each of the six subproblems |
| [`matlab/robot_examples/`](https://github.com/rpiRobotics/ik-geo/tree/a3a1675e1f01ad6f8f15f2cc787fa01472082a11/matlab/robot_examples) | Example arms, including `IRB_6640.m` named in the README (contents not shown here) |
| [`matlab/automatic_IK/`](https://github.com/rpiRobotics/ik-geo/tree/a3a1675e1f01ad6f8f15f2cc787fa01472082a11/matlab/automatic_IK) | Axis detection and solver recommendation for 6 and 7 joint arms |
| [`matlab/+IK/`](https://github.com/rpiRobotics/ik-geo/tree/a3a1675e1f01ad6f8f15f2cc787fa01472082a11/matlab/%2BIK) | The MATLAB solvers, one file per family, such as `IK_3_parallel.m` and `IK_4_6_intersecting.m`; the easiest version to read |
| [`matlab/+subproblem/`](https://github.com/rpiRobotics/ik-geo/tree/a3a1675e1f01ad6f8f15f2cc787fa01472082a11/matlab/%2Bsubproblem) | MATLAB subproblems and the ellipse intersection helpers |
| [`matlab/+IK_setups/`](https://github.com/rpiRobotics/ik-geo/tree/a3a1675e1f01ad6f8f15f2cc787fa01472082a11/matlab/%2BIK_setups) | Random test arms, `run`, `error`, and `generate_mex` for each solver |
| [`matlab/+hardcoded_IK_setups/`](https://github.com/rpiRobotics/ik-geo/tree/a3a1675e1f01ad6f8f15f2cc787fa01472082a11/matlab/%2Bhardcoded_IK_setups) | Setups for specific arms, such as `ur5`, `IRB_6640` and `KUKA_R800_fixed_q3` |
| [`rust/src/subproblems/mod.rs`](https://github.com/rpiRobotics/ik-geo/blob/a3a1675e1f01ad6f8f15f2cc787fa01472082a11/rust/src/subproblems/mod.rs) | `subproblem1` to `subproblem6` and `subproblem2extended`, with comments stating each equation |
| [`rust/src/inverse_kinematics/mod.rs`](https://github.com/rpiRobotics/ik-geo/blob/a3a1675e1f01ad6f8f15f2cc787fa01472082a11/rust/src/inverse_kinematics/mod.rs) | Eight general 6-axis solvers, from `spherical_two_parallel` to `gen_six_dof` |
| [`rust/src/inverse_kinematics/auxiliary.rs`](https://github.com/rpiRobotics/ik-geo/blob/a3a1675e1f01ad6f8f15f2cc787fa01472082a11/rust/src/inverse_kinematics/auxiliary.rs) | `Kinematics`, forward kinematics, locking one joint of a 7-axis arm, 1D and 2D search |
| [`rust/src/inverse_kinematics/hardcoded/`](https://github.com/rpiRobotics/ik-geo/tree/a3a1675e1f01ad6f8f15f2cc787fa01472082a11/rust/src/inverse_kinematics/hardcoded) | Geometry and wrappers for eight example arms; copy one of these for your own arm |
| [`rust/src/correctness.rs`](https://github.com/rpiRobotics/ik-geo/blob/a3a1675e1f01ad6f8f15f2cc787fa01472082a11/rust/src/correctness.rs) | Random tests that print average error, NaN rate and least-squares rate |
| [`cpp/subproblems/sp.cpp`](https://github.com/rpiRobotics/ik-geo/blob/a3a1675e1f01ad6f8f15f2cc787fa01472082a11/cpp/subproblems/sp.cpp) | All C++ subproblems in namespace `IKS`, using Eigen |
| [`cpp/IK/`](https://github.com/rpiRobotics/ik-geo/tree/a3a1675e1f01ad6f8f15f2cc787fa01472082a11/cpp/IK) | C++ solvers, each split into `.cpp` and `.h`; the ones shown vary in completeness |
| [`python/run_all.py`](https://github.com/rpiRobotics/ik-geo/blob/a3a1675e1f01ad6f8f15f2cc787fa01472082a11/python/run_all.py) | Timing run of the Python subproblems over the CSV files in `python/test_data/` |

## To run it on your robot

- Geometry: write your own `get_kin()` in `rust/src/inverse_kinematics/hardcoded/setups.rs`, following `Ur5`. Set six axes in `h` and seven offsets in `p`, base frame, zero pose. The `Ur5` offsets are 0.089159, 0.425 and so on, in meters.
- Solver choice: run the MATLAB detection on your `kin`. Each solver expects its special axes at fixed joints. For example, `spherical` needs axes 4, 5 and 6 to meet at one point, and `two_parallel` needs axes 2 and 3 parallel.
- Offsets: where axes meet, move the frame origins to the meeting point so the matching `p` columns are zero (columns 4 and 5, counting from 0, for `spherical`). `RrcFixedQ6::get_kin_partial` shows how to shift them.
- Tool frame: the solvers take the rotation of the last joint frame. If your tool frame is turned, multiply by the transpose of that fixed rotation first, as `kuka_r800_fixed_q3` does with `r_6t` in `hardcoded/mod.rs`.
- 7-axis arm: lock one joint with `forward_kinematics_partial(q_n, n, r_6t)` in `auxiliary.rs`, where `n` counts from 0, then use a 6-axis solver. The examples lock it at `PI / 6.0`; replace that with your own value or a sweep.
- Joint conventions: the solvers know nothing about motors. Add zero offsets, signs, reduction ratios, joint limits and the choice of one solution in your own code.
- Units: the 1e-3 threshold in `detect_intersecting_parallel_axes.m` and the 1e-6 checks in `rust/src/subproblems/mod.rs` are absolute, so changing from meters to millimeters changes their effect.

## Worth reusing

- `rust/src/subproblems/`: standalone geometry solvers for custom arm IK. Needs `nalgebra`, `fastrand` and `rust/src/solutionset.rs`, which takes `DELTA` from `setups.rs` in this folder.
- `matlab/automatic_IK/`: checks an arm design for closed-form IK before you build it. Needs a `kin` struct and the `rot` helper.
- `matlab/+IK/IK_3_parallel_2_intersecting.m`: compact closed-form solver for UR5-type arms. Needs `subproblem.sp_1`, `sp_3`, `sp_4`, `rot` and `wrapToPi`.
- `spherical_two_parallel` in `rust/src/inverse_kinematics/mod.rs`: closed-form solver for arms with a spherical wrist and parallel axes 2 and 3. Uses subproblems 1, 3 and 4 only.
- `forward_kinematics` and `forward_kinematics_partial` in `auxiliary.rs`: small forward kinematics and joint-locking code. Needs `nalgebra` and `rot`.
- `IKS::sp1_run` and `IKS::sp3_run` in `cpp/subproblems/sp.cpp`: short C++ subproblems that need only Eigen and the standard library.

## Watch out

- An unreachable pose can still return angles, as a least-squares fit. Check the flag and run forward kinematics before moving an arm. In Rust, `subproblem5` and `subproblem6` return no flag. The solvers shown check no joint limits or collisions.
- `cpp/IK/IK_2_parallel.cpp` is unfinished: `search_1D` is declared but not written, the code has syntax errors, `main` calls a different solver, and the solution list is never filled.
- C++ argument order: `sp4_run` and `sp6_run` in `sp.h` take p, k, h. `IK_3_parallel_2_intersecting.cpp` and `IK_3_parallel.cpp` pass h first, as in MATLAB. Test their results before use.
- Both files also differ from MATLAB. To find q2, `IK_3_parallel_2_intersecting.cpp` rotates by `t14` instead of q3. `IK_3_parallel.cpp` builds the last two `P_sp` columns from joint axes 1 and 5 instead of axis 6.
- C++ `sp2_run` writes `theta1[0]` twice and fills `theta2` from the `theta1` terms. `solve_2_ellipse_numeric`, used by `sp6_run`, gives the quartic solver its coefficients in reverse order and does not drop complex roots.
- In Rust, `Kinematics` sits in a `pub(crate)` module, so another crate cannot build one for the general solvers. Add your arm under `hardcoded/` or make `auxiliary` public.
- Searches can miss solutions: `search_1d` ignores sign changes where either error is 0.1 or more. `gen_six_dof` finds q6 with a fixed z vector, which fails if joint axis 6 is along z.
- Rust `run_tests` only prints errors; its limit checks are commented out. `timing.rs` reads CSV files from `data/`, which is not in the file tree. The repository is BSD-3-Clause, but `ikfast/generated/ikfast.h` is Apache 2.0.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
