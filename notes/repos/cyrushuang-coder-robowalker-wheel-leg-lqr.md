# RoboWalker Wheel-Leg LQR: MuJoCo simulator for a wheel-legged balancing robot (2026)

<!-- source: https://github.com/CyrusHuang-coder/RoboWalker-Wheel-Leg-LQR -->
<!-- section: embedded/balance-control -->
<!-- about: MuJoCo simulation of a wheel-legged balancing robot with a 10-state LQR controller in C++17 and Python, plus a learned rough-terrain add-on; no real-robot tests shown. -->

Simulation of a two-wheel-legged self-balancing robot with an LQR controller in C++17 and Python prototypes. One applicant wrote it as a 2026 recruiting assignment for the RoboWalker algorithm group. The assigned tasks are marked complete; it runs in simulation only.

[Repository](https://github.com/CyrusHuang-coder/RoboWalker-Wheel-Leg-LQR) · Python · 2026 · license: not stated · last change 2026-10-07

## What you need

- Windows for the documented commands (PowerShell, `.exe`); other systems are not mentioned
- CMake and a C++17 compiler for the native simulator
- MuJoCo physics engine; the Python package is pinned to `mujoco==3.14.0`
- GLFW for the C++ simulator window
- Python 3.10 or newer
- Python packages: numpy, scipy, matplotlib, gymnasium, stable-baselines3

## Build and run

1. Build the C++ simulator from the repository root: `cmake -B build`, then `cmake --build build --config Release`.
2. Start the built `wheel_leg_sim.exe`. The README runs it as `.\bin\wheel_leg_sim.exe`, but `bin/` is not in the repository, so find it in your build output.
3. Drive with the arrow keys: up and down change speed or reverse, left and right turn. Space brakes and holds position. Ctrl plus right mouse drag pushes the robot.
4. For the Python version, install packages: `pip install mujoco==3.14.0 numpy scipy matplotlib gymnasium stable-baselines3`.
5. Run the interactive Python balance simulation: `python scripts/test_balance.py`.
6. View the 3D model only: `python scripts/view_model.py`.
7. Recompute the LQR gain matrix K: run `calculate.py` in the top-level LQR calculation folder (its name is partly Chinese).
8. Run the 10.5 m obstacle course test: `python rl/tests/test_full_mega_run.py`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/CyrusHuang-coder/RoboWalker-Wheel-Leg-LQR/blob/main/README.md) | Overview, task checklist, architecture diagrams and run commands, in Chinese |
| [`CMakeLists.txt`](https://github.com/CyrusHuang-coder/RoboWalker-Wheel-Leg-LQR/blob/main/CMakeLists.txt) | Build script for the C++ simulator |
| [`wheel_leg.xml`](https://github.com/CyrusHuang-coder/RoboWalker-Wheel-Leg-LQR/blob/main/wheel_leg.xml) | MuJoCo model of the robot, including tuned contact parameters |
| LQR calculation folder (partly Chinese name) | `parameter.py` holds the dynamics parameters; `calculate.py` solves the Riccati equation for K |
| [`include/`](https://github.com/CyrusHuang-coder/RoboWalker-Wheel-Leg-LQR/tree/main/include) | C++ headers: `interface.h`, `controller.h`, `runner.h` |
| [`src/`](https://github.com/CyrusHuang-coder/RoboWalker-Wheel-Leg-LQR/tree/main/src) | C++ sources: `interface.cpp`, `controller.cpp`, `runner.cpp`, `main.cpp` |
| [`scripts/`](https://github.com/CyrusHuang-coder/RoboWalker-Wheel-Leg-LQR/tree/main/scripts) | Python prototype and tuning scripts, including `test_balance.py` and `view_model.py` |
| [`car_urdf/`](https://github.com/CyrusHuang-coder/RoboWalker-Wheel-Leg-LQR/tree/main/car_urdf) | URDF and STL meshes exported from SolidWorks |
| [`rl/`](https://github.com/CyrusHuang-coder/RoboWalker-Wheel-Leg-LQR/tree/main/rl) | Rough-terrain work: environments, models, controllers and evaluation code |
| [`docs/`](https://github.com/CyrusHuang-coder/RoboWalker-Wheel-Leg-LQR/tree/main/docs) | Chinese task report, operation manual and study manual with derivations and 18 troubleshooting notes, plus the assignment PDF |
| [`demo/`](https://github.com/CyrusHuang-coder/RoboWalker-Wheel-Leg-LQR/tree/main/demo) | GIF recordings of the simulations |

## Good to know

- The LQR uses a 10-dimensional state: displacement, yaw, both leg swing angles, body pitch, and their derivatives. K comes from solving the continuous algebraic Riccati equation on a linearized model.
- The C++ code has three layers: Interface (sensor reads, unit conversion, torque limits), Controller (state machine, LQR, cascade control) and Runner (1000 Hz stepping and window). The controller includes no simulator headers, to ease porting to an embedded controller.
- The README shows no test on a real robot and names no motors, main controller or firmware.
- Stated C++ tests: standing balance, 0.08 m/s forward cruise, differential turning and recovery from a 0.25 N push. These are low speeds and forces, so they say little about match conditions.
- For rough terrain, a policy network adds virtual leg retraction on top of LQR. A further step, called an energy tank, scales actions down when wheel slip exceeds an energy budget.
- On the 10.5 m course, the author reports hard impacts with LQR alone, high-frequency chatter on climbs with the learned residual, and a smooth finish with the energy tank. The README gives no figures and points to the task report.
- The author says the LQR and C++ skeleton were mostly a first independent attempt, later adjusted and refactored with AI. The rough-terrain code was written mainly with AI.
- To use another robot, replace the 19 geometry, mass and inertia parameters measured from the SolidWorks assembly, update the URDF and `wheel_leg.xml`, then solve for K again.
- No license is stated. The README does not say how CMake finds MuJoCo and GLFW, so check `CMakeLists.txt` before building.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
