# Gimbal Tool Suite: gimbal dynamics identification and feedforward, XDU IRobot, 2026

<!-- source: https://github.com/XDU-IRobot/gimbal-tool-suite -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: Python notebook and C++ headers that identify 9 dynamics parameters of a yaw-pitch gimbal and use them for torque feedforward on an STM32. -->

Tools from IRobot (Xidian University) that fit a dynamics model to a two-axis yaw-pitch gimbal from logged motion, then run it as torque feedforward on an STM32. It is not tied to one robot type. The identification and feedforward part is present; the promised performance evaluation tool is not.

[Repository](https://github.com/XDU-IRobot/gimbal-tool-suite) · Jupyter Notebook · IRobot (Xidian University) · 2026 · license: not stated · last change 2026-04-03 · **[Code tour](../code-tours/xdu-irobot-gimbal-tool-suite.md)**

## What you need

- Yaw-pitch gimbal with motor encoders and torque or current feedback
- STM32 main controller already running encoder-based position control (exact chip not stated)
- Serial link from the STM32 to a PC
- Python with the packages in `requirements.txt` (the README names sympy and sklearn as used by the notebook)
- Jupyter Notebook
- Eigen C++ library on the STM32 (the feedforward call uses Eigen vectors)
- Chassis or base accelerometer data if the base moves

## Build and run

1. Install the Python packages with `pip install -r requirements.txt`.
2. On the STM32, write gimbal position control that uses the motor encoders, not the IMU. The repository does not supply this code.
3. Use `dynamics/harmonics_generator.hpp` to command harmonics of order 0 to 5 at 0.1 to 0.3 Hz. Cover as much travel as possible without reaching the hard stops.
4. Send the gimbal state over serial using the axes defined in `dynamics/dynamics.hpp`, and run `dynamics/serial_collect.py` on the PC. It saves `ident_data.csv` with the header `time, q1, q2, dq1, dq2, tau1, tau2`.
5. Run every cell of `dynamics/ident.ipynb` to get the 9 parameters and the R^2 fit score.
6. Copy `dynamics/dynamics.hpp` into the firmware and replace the 9 values in the private member `THETA` with your results.
7. Call `ComputeFf` without driving the motors and check that the torques are reasonable. Then add its output to the yaw and pitch PID outputs in the control loop.
8. Test gravity compensation with PID off and all velocity and acceleration inputs set to zero: the gimbal should hold without dropping. Then enable the dynamic terms.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/XDU-IRobot/gimbal-tool-suite/blob/main/README.md) | Full workflow in Chinese: data collection, identification, deployment and checks |
| [`dynamics/ident.ipynb`](https://github.com/XDU-IRobot/gimbal-tool-suite/blob/main/dynamics/ident.ipynb) | Notebook that derives the model and fits the 9 parameters |
| [`dynamics/dynamics.hpp`](https://github.com/XDU-IRobot/gimbal-tool-suite/blob/main/dynamics/dynamics.hpp) | C++ class `Gimbal2DofDynamics` with `ComputeFf`, the `THETA` values and the coordinate definitions |
| [`dynamics/harmonics_generator.hpp`](https://github.com/XDU-IRobot/gimbal-tool-suite/blob/main/dynamics/harmonics_generator.hpp) | Harmonic test signal generator for the STM32 |
| [`dynamics/serial_collect.py`](https://github.com/XDU-IRobot/gimbal-tool-suite/blob/main/dynamics/serial_collect.py) | PC script that logs serial data to `ident_data.csv` |
| [`dynamics/2dof_dynamics.py`](https://github.com/XDU-IRobot/gimbal-tool-suite/blob/main/dynamics/2dof_dynamics.py) | Python file named for the 2-axis dynamics; the README does not describe it |
| [`requirements.txt`](https://github.com/XDU-IRobot/gimbal-tool-suite/blob/main/requirements.txt) | Python package list |

## Good to know

- The model comes from symbolic Lagrangian rigid-body dynamics. The 9 fitted parameters combine inertia, mass offset, viscous friction and Coulomb friction.
- Angles are in rad and speeds in rad/s; axis 1 is yaw and axis 2 is pitch. If you log motor current in place of torque, the feedforward output is also a current.
- `ComputeFf` takes a base accelerometer vector, so it can compensate for hard chassis acceleration and braking. For a fixed base the README passes [0, 0, -9.81] or the actual gravity vector.
- The README treats R^2 above 0.8 as a very accurate fit. It gives no measured results from the team's own gimbal.
- Small negative inertia values can appear because of communication and differentiation delay. The README says you can set them to 0 by hand and that the low-frequency gravity and friction fit is not affected.
- A poor fit can make the gimbal move violently. If the torques look wrong, collect more data with slower motion and no outside disturbance.
- The values in `THETA` must come from your own gimbal's data, and your logged axes must follow the coordinate definitions in `dynamics/dynamics.hpp`.
- Missing: an STM32 project, the position control code, a listed sample data file, the serial packet format in the README, and the evaluation tool, which is marked as a later update.
- No license is stated. The repository was created on 2026-04-02 and last changed on 2026-04-03.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
