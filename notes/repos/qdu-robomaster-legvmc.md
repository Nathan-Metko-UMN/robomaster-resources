# LegVmc: five-bar leg VMC solver for wheel-legged robots, QDU RoboMaster, 2026

<!-- source: https://github.com/QDU-Robomaster/LegVmc -->
<!-- section: embedded/balance-control -->
<!-- about: C++ header that converts between joint and virtual leg motion and forces for five-bar wheel-legged robots, with ground force estimation and LQR gain interpolation. -->

Single-header C++ class from Qingdao University's team that does virtual model control (VMC) math for one five-bar leg of a wheel-legged robot: joint angles to virtual leg state, leg force to joint torques, and ground force estimation. It is a math library, not a full robot controller.

[Repository](https://github.com/QDU-Robomaster/LegVmc) · C++ · WEILAI (Qingdao University) · 2026 · license: Apache-2.0 · last change 2026-12-05

## What you need

- C++ standard library only; no other dependencies
- No specific hardware
- Compiler that accepts designated initializers (used in the README examples)
- Inputs from your own code: two hip joint angles and speeds, body pitch and pitch rate, time step
- For ground force estimation: feedback torque of both joints and IMU z acceleration

## Build and run

1. Add `LegVmc.hpp` to your project. In the team's XRobot setup, `QDU-Robomaster/Wheelleg` pulls this repository in through `depends`.
2. Create one `LegVmc` object per leg and pass the link lengths in meters: `leg_1` back thigh, `leg_4` front thigh, `leg_2` back shank, `leg_3` front shank, `hip_length` distance between hip joints.
3. Each control cycle, call `VMCsolve(phi1, phi4, eulrPit, d_eulrPit, omega1, omega4, dt)` to get leg length, length rate, swing angle and swing rate. `phi1` is the back thigh angle, `phi4` the front.
4. Then call `VMCinserve(phi1, phi4, Tp, F0)` to turn swing torque `Tp` and leg thrust `F0` into two joint torques. It uses the geometry from the latest `VMCsolve()`.
5. For ground force, call `GndDetector(T1, T2, imu_accl_z, theta, d_theta, dt)` after both of those calls.
6. Read stored results with `GetFeedback()`. `Reset()` clears geometry, filter state and feedback. `MaxFnSolve(target_tor)` gives the thrust for a given joint torque; `GetSpringForce()` gives the spring thrust along the leg.
7. With Wheelleg, set link sizes in `vmc_left_param` and `vmc_right_param` of the Wheelleg instance in `User/xrobot.yaml`. Do not run `xrobot instance add` on LegVmc: it reports that a library cannot be instantiated.

## Where things are

| Path | What is there |
|---|---|
| [`LegVmc.hpp`](https://github.com/QDU-Robomaster/LegVmc/blob/master/LegVmc.hpp) | The only source file: the solver class, its parameters and feedback struct |
| [`README.md`](https://github.com/QDU-Robomaster/LegVmc/blob/master/README.md) | Chinese and English interface description with a short C++ usage example |
| [`CMakeLists.txt`](https://github.com/QDU-Robomaster/LegVmc/blob/master/CMakeLists.txt) | CMake file for the module |
| [`.github/`](https://github.com/QDU-Robomaster/LegVmc/tree/master/.github) | GitHub configuration; contents not listed |
| [`LICENSE`](https://github.com/QDU-Robomaster/LegVmc/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- Default links are 0.25 m thighs and 0.215 m shanks, with `hip_length` 1e-05 m, so the two hip joints are treated as nearly coaxial. Set your own dimensions.
- Spring geometry and stiffness are built-in constants, not constructor parameters. The thrust estimate in `GndDetector()` includes this spring force, so a leg with different or no springs needs a code change.
- Ground force is Fn = F*cos(theta) + Tp*sin(theta)/L0, passed through a 10 Hz second-order low-pass filter. If the result is NaN, the previous value is kept.
- `LowpassFilter()` shares its filter state with `GndDetector()`. Using it on another signal with the same object will disturb the ground force estimate.
- `LqrKCalc()` evaluates a cubic polynomial of leg length for one LQR gain; `Lqr2KCalc()` uses a 6-coefficient quadratic in left and right leg lengths. You supply the coefficients; the README does not say how to compute them.
- The README has no standalone build steps, tests, measured results, or diagram of angle zero points and sign conventions. Check these in `LegVmc.hpp` before sending torque to motors.
- Units are rad, m, N and N·m. The inverse function is spelled `VMCinserve` in the code.
- For a complete use of the class, see the separate repository `QDU-Robomaster/Wheelleg`, which creates the left and right leg objects.
- License is Apache-2.0. The repository was created 2025-11-26 and last changed 2026-12-05.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
