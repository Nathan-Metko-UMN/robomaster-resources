# solve_trajectory_lh: C trajectory solver and plate selection for rm_vision, LionHeart 2025

<!-- source: https://github.com/HuaSanly/solve_trajectory_lh -->
<!-- section: vision/prediction-ballistics -->
<!-- about: C trajectory solver for the embedded controller that computes gimbal pitch with gravity and horizontal drag and selects the armor plate to hit, for use with rm_vision. -->

C code for the embedded controller that turns a target state from chenjunnn's rm_vision auto-aim into a gimbal pitch angle and picks which armor plate to hit. The LionHeart team (Chongqing Three Gorges University) trimmed CodeAlan's SolveTrajectory and improved some of its logic, as an internal backup.

[Repository](https://github.com/HuaSanly/solve_trajectory_lh) · C · LionHeart (Chongqing Three Gorges University) · 2025 · license: not stated · last change 2025-06-04

## What you need

- Vision side: chenjunnn's rm_vision auto-aim with the whole-robot state estimator
- Serial link that delivers the target parameters to the embedded controller
- A calibrated camera and gimbal control without steady-state error in auto-aim mode

## Build and run

1. Add `SolveTrajectory.c` and `SolveTrajectory.h` to your embedded control project.
2. Fill the target parameters of the `st` struct from the data received over serial.
3. Call `autoSolveTrajectory` in the serial interrupt function.
4. Tune pitch on still targets at several distances: `st.zbias` for a constant height error, `st.k` for an error that changes with distance. `st.sbias` (barrel forward offset) rarely needs changing.
5. Check yaw on a still target. If it is not centered on the armor plate, look for camera calibration, steady-state or mechanical errors.
6. Test on targets in linear motion or spinning. Tune `t_bias` for control and firing delay, and adjust the pitch and yaw motor PID if the axes lag the target.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/HuaSanly/solve_trajectory_lh/blob/main/readme.md) | Derivation of the equations, iteration method, tuning guide and references (Chinese) |
| [`SolveTrajectory.c`](https://github.com/HuaSanly/solve_trajectory_lh/blob/main/SolveTrajectory.c) | Solver source file |
| [`SolveTrajectory.h`](https://github.com/HuaSanly/solve_trajectory_lh/blob/main/SolveTrajectory.h) | Header for the solver |
| [`md_pic/`](https://github.com/HuaSanly/solve_trajectory_lh/tree/main/md_pic) | By its name, pictures for the README |

## Good to know

- The model covers gravity vertically and quadratic air drag horizontally only. The README justifies this by short 1v1 range and small barrel angles, so check it before using it for long or steep shots such as lob shots.
- Pitch is found by iteration: aim at a temporary point, compute the actual hit height, shift the point by the error, repeat. The README advises 10 to 20 iterations.
- The drag constant is calculated for the small projectile (3.2 g, 16.8 mm) as 0.038 at 25 C and standard pressure. The README says the real value is larger. A hero's large projectile would need its own value.
- `t_bias` compensates for mechanical error, control delay and firing delay. It affects the predicted target angle and the firing time, and the README says it strongly affects hits on moving targets.
- `yaw_diff_max` blocks firing when gimbal yaw is too far from target yaw. It is mainly meant for the sentry; the README says infantry can remove this check.
- A complete trajectory model is still marked TBD in the README.
- The README gives no main controller model, compiler, build steps, serial packet format or hit-rate results.
- No license is stated. The original project is `CodeAlanqian/SolveTrajectory` on GitHub, from team Vanguard of South China Normal University; compare it before choosing this version.
- The repository was created and last changed on 2025-06-04.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
