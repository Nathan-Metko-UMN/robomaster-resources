# RMLAB Studio: MuJoCo simulator running robot C controllers, RMUC 2027 map

<!-- source: https://github.com/AuroraThorne/RMLAB -->
<!-- section: autonomy/simulation -->
<!-- about: Windows MuJoCo simulator that runs and hot-reloads C robot controllers, with a wheel-legged robot, a tunnel-crossing sentry and the RMUC 2027 map. -->

Windows simulator that runs a robot's C control code against a MuJoCo physics model. It ships two complete robots, a wheel-legged robot and a tunnel-crossing sentry, plus the RMUC 2027 map. The clone link points to the njupt-robomasters GitHub account; the README names no team as author.

[Repository](https://github.com/AuroraThorne/RMLAB) · Python · 2027 · license: MIT · last change 2026-12-06 · **[Code tour](../code-tours/aurorathorne-rmlab.md)**

## What you need

- Windows 10 or 11, x64
- Python 3.11 or newer
- Graphics card with OpenGL support
- MuJoCo (Python)
- PySide6 (PySide6-Essentials) for the interface
- ziglang Python package as C compiler; no MinGW or MSVC needed
- pyyaml, pillow, trimesh, pycollada, fast-simplification
- Optional: `uv` for installation
- Optional: `cad` extra (OpenCascade), only to rebuild the sentry model from STEP

## Build and run

1. Clone the repository and `cd RMLAB`. The README's clone address is `https://github.com/njupt-robomasters/RMLAB.git`, not the AuroraThorne copy described here.
2. Install with `uv sync`, or create a venv with `python -m venv .venv`, activate it with `.\.venv\Scripts\Activate.ps1` and run `pip install -e .`
3. To reuse an existing MuJoCo environment, install the missing packages there and set `$env:RMLAB_PYTHON` to its `python.exe`.
4. Double-click `run_studio.bat` or run `.\run_studio.ps1 --robot wheel_legged --scene flat`. The first start compiles the C controllers in about 2 to 5 s.
5. Sentry at the tunnel: `.\run_studio.ps1 --robot tunnel_sentry --scene rmuc2027 --spawn south_tunnel_entry`
6. Press Tab to capture the mouse and Esc to release it. WASD drives, Q toggles spinning, F toggles motor enable/emergency stop, R resets, V changes the view, C folds or unfolds the sentry gimbal.
7. For your own wheel-legged code, put C11 files in `c_controller/user_lqr/`, map sensors and torques in `c_controller/src/adapter_user_lqr.c`, select `user_lqr`, then click the compile and hot-reload button.
8. Check the install with `tools\verify_model.py`, `tools\verify_sentry.py` and `scripts\run_benchmark.py`, each run with `.\.venv\Scripts\python.exe`.

## Where things are

| Path | What is there |
|---|---|
| `c_controller/include/sim_ctrl_api.h` | C interface between simulator and controller |
| `c_controller/src/adapter_user_lqr.c` | Bridge from simulator sensor and motor structures to the wheel-legged LQR |
| `c_controller/user_lqr/rm_lqr_core.c` | 10-state wheel-legged LQR reference implementation |
| `c_controller/src/sentry_controller.c` | Sentry controller: omni wheel chassis, two yaw axes, fold sequence |
| `c_controller/build_dll.py` | Compiles the C controllers to DLLs with ziglang |
| [`configs/`](https://github.com/AuroraThorne/RMLAB/tree/master/configs) | Key bindings, mouse sensitivity, time step, torque limits, VOFA+ UDP settings, spawn points |
| `src/rmlab/scene_builder.py` | Assembles arena and robot into one MuJoCo scene |
| `src/rmlab/sim_runner.py` | With `app.py`: main loop, robot handling and physics thread |
| `assets/robot/` | MuJoCo models and meshes of both robots |
| `assets/arena/rmuc2027_mjarena/` | Bundled RMUC 2027 map with its own license file |
| `scripts/run_sim.py` | Command-line entry point; `--viewer native` opens the standard MuJoCo window |
| [`tools/`](https://github.com/AuroraThorne/RMLAB/tree/master/tools) | Model self-checks and URDF/STEP to MuJoCo converters |

## Good to know

- A controller implements three C functions: `ctrl_init`, `ctrl_reset` and `ctrl_step`. It is built as a Windows x64 DLL and can be recompiled and reloaded while the simulator runs.
- Wheel-legged model: 21.81 kg, closed five-bar legs driven by two coaxial motors, 12 equality constraints. Controllers are a gain-scheduled 10-state LQR (`user_lqr`) and a reference balance controller (`stub`).
- Sentry model: 24.00 kg, four omni wheels at 45 degrees with sprung suspension, large and small yaw axes and a folding pitch arm. The README gives 383 mm unfolded; for folded it gives both 240 mm and about 224 mm.
- The README claims 95 to 120 FPS on the flat scene. It gives no frame rate for the RMUC 2027 map.
- Debug tools include a 60 fps multi-channel scope, CSV recording, VOFA+ JustFloat streaming over UDP, and external push disturbances.
- The README shows no comparison between simulation and a real robot, so model accuracy is unknown. It does not mention simulated shooting, a referee system or auto-aim.
- Only Windows is documented: the start scripts are .bat and PowerShell, and controllers compile to Windows DLLs. Linux and macOS are not mentioned.
- The README has no guide for adding a new robot. Expect to need a MuJoCo model, a controller and an adapter; the two converters in `tools/` are written for the bundled robots.
- RMLAB is MIT licensed. The map comes from CosmosMount/rmuc2027_mjarena, also MIT. The sentry model is adapted from the 2026 sentry CAD open-sourced by South China University of Technology's South China Tiger team.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
