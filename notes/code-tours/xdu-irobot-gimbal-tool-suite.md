# Code tour: gimbal-tool-suite: gimbal dynamics identification and feedforward, IRobot (Xidian), 2026

<!-- source: https://github.com/XDU-IRobot/gimbal-tool-suite -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: Python and C++ tools that log yaw-pitch gimbal motion, fit 9 inertia, mass-offset and friction parameters, and compute feedforward torque on an STM32. -->

Python scripts and a notebook on a PC fit 9 dynamics parameters of a yaw-pitch gimbal; two C++ headers for STM32 generate the test motion and compute feedforward torque. The identification path is present, but STM32 firmware and the promised performance evaluation tool are not included.

[Repository](https://github.com/XDU-IRobot/gimbal-tool-suite) · IRobot (Xidian University) · 2026 · license: not stated · commit `f7f1286` of 2026-04-03 · [README notes](../repos/xdu-irobot-gimbal-tool-suite.md)

## How it runs

1. Setup: install Python packages with `pip install -r requirements.txt`. On the STM32 you must supply your own gimbal position loop using motor encoder angles, not the IMU (`README.md`).
2. Excitation: `FourierTrajectoryGenerator<N>::evaluate(t)` in `dynamics/harmonics_generator.hpp` returns `q`, `dq`, `ddq` for a sum of N harmonics. The README advises 0.1 to 0.3 Hz and the widest range that stays inside the hard stops.
3. Logging: your firmware sends 7 comma-separated values per line. `dynamics/serial_collect.py` reads them at 115200 baud, converts ms to s, and writes `ident_data.csv` with header `time, q1, q2, dq1, dq2, tau1, tau2` until Ctrl+C.
4. Identification: run all cells of `dynamics/ident.ipynb`. Per the README it derives the dynamics with `sympy`, fits with `sklearn`, and prints 9 base parameters plus R^2; above 0.8 is considered very accurate. The notebook source was not shown.
5. Deployment: copy `dynamics/dynamics.hpp` into the firmware and replace the 9 values in the private member `THETA` with your own fit.
6. Each control cycle, `Gimbal2DofDynamics::ComputeFf(q1, q2, dq1, dq2, ddq1, ddq2, g)` in `dynamics/dynamics.hpp` fills a 2x9 matrix `Y` and returns `Y * THETA` as `[tau_yaw, tau_pitch]`.
7. Output: add `tau_ff.x()` to the yaw PID output and `tau_ff.y()` to the pitch PID output, as in the `README.md` example. Check that the feedforward values are reasonable before adding them.
8. Validation (`README.md`): turn PID off and call `ComputeFf` with all `dq` and `ddq` set to 0. If the gimbal holds without falling, gravity compensation works; then enable the dynamic terms.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/XDU-IRobot/gimbal-tool-suite/blob/f7f12868ab84fe018bfff3bb99b1b8f33483f54f/README.md) | Full procedure in Chinese: data collection, identification, deployment, validation, and a control loop example. |
| [`dynamics/dynamics.hpp`](https://github.com/XDU-IRobot/gimbal-tool-suite/blob/f7f12868ab84fe018bfff3bb99b1b8f33483f54f/dynamics/dynamics.hpp) | Class `Gimbal2DofDynamics`: axis definitions, the 2x9 regression matrix, `ComputeFf`, and the 9 fitted values in `THETA`. Read this first to learn the signals and signs. |
| [`dynamics/harmonics_generator.hpp`](https://github.com/XDU-IRobot/gimbal-tool-suite/blob/f7f12868ab84fe018bfff3bb99b1b8f33483f54f/dynamics/harmonics_generator.hpp) | Template class `FourierTrajectoryGenerator<N>`: position, velocity and acceleration of the harmonic test motion. |
| [`dynamics/serial_collect.py`](https://github.com/XDU-IRobot/gimbal-tool-suite/blob/f7f12868ab84fe018bfff3bb99b1b8f33483f54f/dynamics/serial_collect.py) | Serial logger from the STM32 to `ident_data.csv`. Port, baud rate and output file are constants at the top. |
| [`dynamics/ident.ipynb`](https://github.com/XDU-IRobot/gimbal-tool-suite/blob/f7f12868ab84fe018bfff3bb99b1b8f33483f54f/dynamics/ident.ipynb) | Identification notebook that turns the CSV into 9 parameters and R^2. Described from the README; its cells were not shown. |
| [`dynamics/2dof_dynamics.py`](https://github.com/XDU-IRobot/gimbal-tool-suite/blob/f7f12868ab84fe018bfff3bb99b1b8f33483f54f/dynamics/2dof_dynamics.py) | Standalone `sympy` derivation that prints energies, M and C matrices and gravity vector. Simplified: pitch mass offset on X only, no friction, fixed base, so it is not the full model in `dynamics.hpp`. |
| [`requirements.txt`](https://github.com/XDU-IRobot/gimbal-tool-suite/blob/f7f12868ab84fe018bfff3bb99b1b8f33483f54f/requirements.txt) | Python package list for the PC side. Contents were not shown. |

## To run it on your robot

- `dynamics/dynamics.hpp`: replace all 9 `THETA` values (2 yaw inertia terms, pitch inertia, 2 mass offsets, viscous and Coulomb friction per axis). The shipped numbers belong to the authors' gimbal.
- Firmware build: add the Eigen library, which `dynamics/dynamics.hpp` includes as `<Eigen/Dense>`. It is not in the repository.
- `dynamics/serial_collect.py`: set `PORT` (default `COM7`), `BAUDRATE` (115200) and, if needed, `OUTPUT_FILE` (`ident_data.csv`).
- Your firmware: send each line as time in ms, yaw torque, yaw angle, yaw velocity, pitch torque, pitch angle, pitch velocity. This is the order the code in `dynamics/serial_collect.py` parses.
- Your firmware: convert encoder values to rad and rad/s in the `dynamics/dynamics.hpp` frame: +X forward, +Y left, +Z up, level and forward at zero, yaw positive counterclockwise from above. Check the pitch sign (see watch).
- Test motion: choose `base_freq_hz`, `offset` (rad), `a_coeffs` and `b_coeffs` (velocity amplitudes, rad/s) for `FourierTrajectoryGenerator` so the path stays inside your yaw and pitch hard stops. No example coefficients are supplied.
- Torque units: `tau` may be motor torque or measured current. If you log current, the fitted `THETA` and the `ComputeFf` output are current too, so scale to your ESC command in the firmware.
- Gravity input `g` of `ComputeFf`: pass `[0, 0, -9.81]` m/s^2 for a fixed base. For moving-base compensation, supply an acceleration vector in the base frame, not the gimbal frame.

## Worth reusing

- `Gimbal2DofDynamics` in `dynamics/dynamics.hpp`: single-header feedforward for a yaw-pitch gimbal with gravity, inertia and friction terms. Needs Eigen and your own fitted `THETA`.
- `FourierTrajectoryGenerator` in `dynamics/harmonics_generator.hpp`: smooth test motion with matching velocity and acceleration for any joint. Needs only the C++ standard library.
- `dynamics/serial_collect.py`: small serial-to-CSV logger, easy to adapt by changing the field order. Needs `pyserial`.
- `dynamics/2dof_dynamics.py`: template for deriving M, C and G matrices of a two-joint mechanism symbolically. Needs `sympy`.

## Watch out

- `dynamics/serial_collect.py`: the field-order comment is wrong. It lists index 3 as pitch torque and 4 as yaw velocity, but the code reads 3 as yaw velocity and 4 as pitch torque. Follow the code, or the fit uses swapped data.
- Pitch sign conflict: `dynamics/dynamics.hpp` says positive `q2` is up, but its gravity terms match positive `q2` down. With a fixed base the fit can hide this, yet moving-base terms then get the wrong sign. Test with X and Y of `g` at 0 first.
- The README example passes raw IMU acceleration as `g`. The code expects -9.81 on Z at rest, while many accelerometers read +9.81 there. Check the sign on all axes or gravity compensation will push the wrong way.
- `ComputeFf` has no output limit or input check. The README warns that a bad fit can make the gimbal move violently. Add a torque clamp and keep an emergency stop ready.
- `THETA` ships with negative yaw inertia terms (-0.012560 and -0.018796), which is not physical. The README blames communication and differentiation delay and suggests setting negative inertias to 0.
- `FourierTrajectoryGenerator` does not enforce hard stops, and at t = 0 it generally does not start at `offset` or at zero velocity. Move to the start point slowly and ramp in, or the gimbal will jump.
- `dynamics/serial_collect.py` overwrites `ident_data.csv` on every run. Undecodable bytes are caught by the `ValueError` branch, which can crash if the very first line is corrupt because `line_str` is not yet set.
- No license file is in the tree, so ask the team before reusing code. The tool for measuring tracking error by frequency is only promised as a later update.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
