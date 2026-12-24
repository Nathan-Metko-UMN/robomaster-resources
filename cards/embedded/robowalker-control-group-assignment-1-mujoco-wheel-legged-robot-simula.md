# RoboWalker control group assignment 1: MuJoCo wheel-legged robot simulation with LQR (2026)

<!-- source: https://github.com/CyrusHuang-coder/RoboWalker-Wheel-Leg-LQR -->
<!-- section: embedded/balance-control -->
<!-- about: RoboWalker training assignment on simulating a simplified wheel-legged robot in MuJoCo with LQR, covering CAD simplification, model conversion and code layout. -->

A 7-page assessment task from the RoboWalker team's control algorithm group, dated September 2026 and labeled 2026 season. People interested in the group simulate a simplified wheel-legged robot in MuJoCo and control it with LQR. It is a task brief with setup steps, not an LQR derivation or a results report.

[Chinese PDF](https://raw.githubusercontent.com/CyrusHuang-coder/RoboWalker-Wheel-Leg-LQR/main/docs/%E6%A6%82%E8%A6%81.pdf) · [Repo](https://github.com/CyrusHuang-coder/RoboWalker-Wheel-Leg-LQR) · 7 pages · RoboWalker · 2026

## Key points

- The practice robot is simplified to two hip joints and two wheel joints. The CAD model and an LQR calculation code framework are supplied alongside the PDF, not inside it.
- The LQR calculation framework is provided because the state-space model is fairly complex and deriving it is not the focus. Members must still measure the physical values from the CAD files and tune the parameters themselves.
- Model path: SolidWorks part or assembly to URDF, then to MJCF. MuJoCo can load URDF directly, but the team ends on MJCF because URDF cannot describe closed-chain linkages.
- Simplify CAD before export. Raw mechanical assemblies carry too many mesh faces and can make the simulation blow up.
- SolidWorks recipe, shown on the wheel assembly: Tools > Defeature, choose the simplify-geometry method, remove internal and small parts (small-part ratio about 0.05), skip the two motion steps, then save as a new document.
- The group builds nearly all its simulations in C++ rather than Python, to stay consistent with the code on the real robot.
- Suggested project layout has three kinds of file: an interface file linking MuJoCo sensors and motors to the controller, a run file for rendering, input and the control loop, and a control file that reads data and outputs torque.
- The separate control file looks excessive for this small task. The reason given is that in full-robot simulation it must hold the vehicle's real embedded control code.
- Setup is pip install mujoco with Python 3.8 or later on Ubuntu or Windows. Ubuntu is recommended, and WSL may have rendering problems. On Windows, simulate.exe previews models without Python.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | MuJoCo installation and check on Ubuntu and Windows |
| 3 | Task definition, LQR stage, model conversion path |
| 3-6 | SolidWorks Defeature steps with screenshots |
| 6 | Role of the MJCF file |
| 7 | Simulation code structure and reasons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
