# WheelLeg_LQR: desktop simulator for wheel-legged chassis C control code (team not stated)

<!-- source: https://github.com/1772631792/WheelLeg_LQR -->
<!-- section: autonomy/simulation -->
<!-- about: Windows desktop simulator that runs wheel-legged chassis C control code against MuJoCo physics, designs LQR gains without MATLAB, and exports C packages for five-bar and serial legs. -->

Python desktop app that loads wheel-legged balancing chassis control code (C, built as DLLs) and tests it on simulated robots, either a MuJoCo model or a simpler teaching model. It also designs LQR gains and exports C control packages. The README reports passing simulation checks but no real-robot results.

[Repository](https://github.com/1772631792/WheelLeg_LQR) · C · license: not stated · last change 2026-09-30 · **[Code tour](../code-tours/1772631792-wheelleg-lqr.md)**

## What you need

- Windows PC (commands use PowerShell and `mingw32-make`; the C code loads as a DLL)
- Python (author uses 3.10) with Tkinter (8.6 tested)
- MinGW GCC
- Python packages listed in `requirements.txt`
- VS Code, optional: build and launch tasks are included
- No MATLAB, ROS or Gazebo needed

## Build and run

1. Install packages: `python -m pip install -r requirements.txt`
2. Open the `WheelLeg_LQR` folder and build the C DLLs with `mingw32-make all` (or Ctrl+Shift+B in VS Code).
3. Start the app with `python main.py`. It opens on the MuJoCo page.
4. Set leg type (five-bar or serial), link lengths, track width, leg length and torque limits in the settings dialog (Ctrl+,).
5. Enter driving mode on the MuJoCo page: W/S move, A/D turn, C leg height, G speed, Shift retracts legs for a step, Ctrl+C zero torque, R reset, Esc stop.
6. On a slow PC, precompute a straight run of 0.1 to 120 s and play it back.
7. Recompute gains without MATLAB: edit Q/R in the app, or run `mingw32-make design-source`.
8. Check the build with `mingw32-make verify`, `mingw32-make verify-gui` and `mingw32-make verify-mujoco`. For the simple model without a GUI: `python main.py --headless`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/1772631792/WheelLeg_LQR/blob/main/README.md) | Main guide in Chinese: controls, equations, assumptions, tests |
| [`main.py`](https://github.com/1772631792/WheelLeg_LQR/blob/main/main.py) | Entry point for the GUI and headless runs |
| [`docs/firmware_port.md`](https://github.com/1772631792/WheelLeg_LQR/blob/main/docs/firmware_port.md) | How the reference firmware maps to the simulator, with math and physics assumptions |
| [`docs/serial_leg_control.md`](https://github.com/1772631792/WheelLeg_LQR/blob/main/docs/serial_leg_control.md) | Serial leg kinematics and control |
| [`controller/lqr_design.c`](https://github.com/1772631792/WheelLeg_LQR/blob/main/controller/lqr_design.c) | Discretization and Riccati solver in C |
| [`controller/chassis.c`](https://github.com/1772631792/WheelLeg_LQR/blob/main/controller/chassis.c) | Simple-model controller: LQR, PID, gain interpolation, VMC, torque limits |
| [`simulation/host_app.py`](https://github.com/1772631792/WheelLeg_LQR/blob/main/simulation/host_app.py) | Tkinter tabs, background threads, timeline, export |
| [`simulation/chassis_sim.py`](https://github.com/1772631792/WheelLeg_LQR/blob/main/simulation/chassis_sim.py) | C DLL interface and simplified physics model |
| [`portable_control/`](https://github.com/1772631792/WheelLeg_LQR/tree/main/portable_control) | 14 files; by its name, likely tied to the exportable C control code (README does not describe it) |
| [`config/`](https://github.com/1772631792/WheelLeg_LQR/tree/main/config) | 17 files, not described in the README |
| [`balance_chassis-main/`](https://github.com/1772631792/WheelLeg_LQR/tree/main/balance_chassis-main) | Original reference firmware, kept unmodified; its five-bar and gain functions are compiled into `firmware.dll` |

## Good to know

- There are two separate simulations. The MuJoCo page runs the reference firmware code through `firmware.dll`; the older teaching pages use a simplified model and `controller.dll`. Their data is not mixed.
- The MuJoCo map has a 32 cm ramp jump platform and a 4 cm step. Control runs at 1 kHz with 1, 2 or 4 physics substeps. Allowed leg length is adjustable from 0.14 to 0.33 m, default 0.15 to 0.30 m.
- The gain tool rebuilds the reference project's six-state MATLAB design at 30 leg lengths. Maximum difference from the original coefficient tables is about 2.39e-4 for LQR and 1.07e-5 for MPC. It is not a general MATLAB replacement.
- Export creates separate `five_bar_control` and `serial_leg_control` C packages, each with its own kinematics and tests. You connect your own PID through a function interface.
- Author's PC: physics plus C ran about 14 to 15 times faster than real time, or about 1.89 times with 800x450 rendering.
- The simplified model assumes constant ground contact, no tire slip and massless links. The README says not to use it directly on a real robot.
- Simplified-model defaults: 0.13 m and 0.20 m links, 0.36 m track width, limits of 1.5 Nm per wheel and 12 Nm per hip. Mass, wheel radius or link changes must be made in both `chassis_sim.py` and the C constants.
- The README gives no steps for flashing a board or moving exported code to a robot, and names no team or season. README paths such as `D:\Python310` are the author's own.
- No license is stated, so reuse terms are unclear. The repository was created 2026-09-14 and last changed 2026-09-30. Most of its 1718 files are the bundled firmware, including clangd cache files.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
