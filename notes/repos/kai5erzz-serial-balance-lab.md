# HNU serial balance lab: MuJoCo driving simulator for a wheel-legged robot, RMUC 2027 field

<!-- source: https://github.com/Kai5erzz/serial-balance-lab -->
<!-- section: autonomy/simulation -->
<!-- about: MuJoCo simulator for driving a wheel-legged robot with its C controller on the RMUC 2027 field; no referee system or shooting, needs Linux and an NVIDIA GPU. -->

Simulates a RoboMaster wheel-legged chassis with gimbal in MuJoCo, driven by keyboard and mouse and run by a native C controller. Use it to observe balance, turning, jumps, step climbing and terrain contact. The referee system and shooting are not implemented. The README title says HNU but does not spell out the team.

[Repository](https://github.com/Kai5erzz/serial-balance-lab) · C · 2027 · license: not stated · last change 2026-10-15

## What you need

- Linux desktop
- Python 3.11+
- NVIDIA GPU with working OpenGL/EGL drivers
- System packages: Tk, GCC, `patch`
- Python packages from `requirements.txt`
- About 5 GiB of free memory for the first map compile
- Noto Sans CJK font, recommended for the Chinese on-screen text

## Build and run

1. `git clone https://github.com/Kai5erzz/serial-balance-lab.git`, then `cd serial-balance-lab`. Git LFS is not needed.
2. `python3 -m venv .venv`, then `source .venv/bin/activate`, then `python -m pip install -r requirements.txt`
3. Start on flat ground: `python run_operator.py --variant full --fps 30`. Use `--variant platform` for the step test area.
4. Start on the 2027 field: `python run_operator.py --variant rmuc2027 --fullscreen --fps 30`. The first start unpacks and compiles the map and can take several minutes before a window appears.
5. The simulator opens paused. P runs (the robot stands up) or pauses, R resets to the spawn point and pauses, H toggles on-screen text, Backspace relaxes, Enter enables. Losing window focus also pauses.
6. Drive: W/S forward and back, A/D turn the gimbal, right-drag aims, Shift full speed, Ctrl slow, E spinning, Q back to follow mode.
7. Legs: Z low, X mid, Space requests a jump, C or B requests step climbing (Z or X exits). Tab switches first and third person, M shows the whole field.
8. Optional: set `RL_LAB_RMUC2027_STORAGE` to move the map cache from `~/.cache/rl-lab/rmuc2027/`.

## Where things are

| Path | What is there |
|---|---|
| [`run_operator.py`](https://github.com/Kai5erzz/serial-balance-lab/blob/main/run_operator.py) | Entry point for the driving window |
| `balance_lab/firmware/` | Runtime interface to the C controller, operator interface and recording tools |
| `balance_lab/plant/` | Loading of the robot and map scenes |
| [`firmware/`](https://github.com/Kai5erzz/serial-balance-lab/tree/main/firmware) | Controller mirror, desktop interface, calibration and simulation settings |
| [`model/`](https://github.com/Kai5erzz/serial-balance-lab/tree/main/model) | Robot model and basic test scenes |
| `terrain_rmuc2027/README.md` | 2027 map notes: source, version, geometry processing and checks |
| `docs/ARCHITECTURE.md` | Project architecture |
| `docs/SHARED_VEHICLE_CONTROLLER.md` | Controller integration and verification |
| `docs/SYSID.md` | Physical parameter identification |
| `docs/JUMP_CONTROL_NOTES.md` | Jump control notes |
| [`tests/`](https://github.com/Kai5erzz/serial-balance-lab/tree/main/tests) | Regression checks |
| [`tools/`](https://github.com/Kai5erzz/serial-balance-lab/tree/main/tools) | Development tools |

## Good to know

- Only the RMUC 2027 map is included (two packages, about 52 MB). The 2026 and 2025 variants have adapter code, but you must supply the map files yourself.
- The 2027 field is converted from official CAD with a 28 x 15 m core area, including highway, bumpy road, tunnel, high ground and base. An outer barrier was added.
- The field is static: moving mechanisms are fixed, and there is no referee system, power rune interaction or hit detection.
- The gimbal has yaw control only. Vertical mouse movement changes the first-person view, not a simulated pitch axis.
- The default profile `jump46` is for simulation only, with limits of 40 N·m per hip and 160 N·m total request. Use `--controller-profile source` to compare with the controller without this patch.
- The physical model is still being validated, so the README warns against treating results as real robot performance or parameters.
- High-speed jump landings and step climbing are not fully verified. Passing a 20 cm step is not guaranteed at every speed or approach angle. Some field structures use simplified collision shapes.
- The README does not explain how to load another robot or flash the controller to a board. Start with `model/`, `firmware/` and `docs/SYSID.md` if you want to adapt it.
- No license is stated for the code. The official RMUC 2027 map resources are marked CC BY-NC-SA 4.0, and the README asks users to keep the source and upstream notices.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
