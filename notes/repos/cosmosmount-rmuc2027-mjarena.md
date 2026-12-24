# rmuc2027_mjarena: RMUC 2027 field for MuJoCo with browser viewer (team not stated, 2027)

<!-- source: https://github.com/CosmosMount/rmuc2027_mjarena -->
<!-- section: autonomy/simulation -->
<!-- about: Python library with the RMUC 2027 field as a MuJoCo model: attach your own robot MJCF, run headless or in a browser, and render a first-person camera. -->

Python library that loads the RMUC 2027 field in MuJoCo, attaches your own robot MJCF, and runs it headless or in a browser view. It is not tied to any robot type. The field is included; robot models, controllers and policies are not. The README does not name a team.

[Repository](https://github.com/CosmosMount/rmuc2027_mjarena) · Python · 2027 · license: MIT · last change 2026-10-27 · **[Code tour](../code-tours/cosmosmount-rmuc2027-mjarena.md)**

## What you need

- Python 3.10+
- MuJoCo 3.15+
- `viewer` extra from the package for the browser display (Viser based)
- Your own robot model as an MJCF file, plus your own controller
- A camera defined in the robot MJCF (`fpv` in the examples) for first-person view
- Working OpenGL for camera rendering; an offscreen backend such as `MUJOCO_GL=egl` without a display

## Build and run

1. In the repository folder, install with `python -m pip install -e '.[viewer]'`.
2. Start the empty field with `arena-sim --arena rmuc2027`, then open the address printed in the terminal (default `http://127.0.0.1:8080`). `--arena` also accepts a path to another MJCF file.
3. Add a robot with `arena-sim --arena rmuc2027 --model /path/to/model.xml --position 0 0 1`. The position is in world coordinates, in meters.
4. For first-person view, define a camera named `fpv` in the robot MJCF and add `--fpv-camera object/fpv --first-person`. `object/` is the default name prefix.
5. For physics only, with no browser and no real-time limit, run `arena-sim --arena rmuc2027 --headless --steps 1000`.
6. In the browser, P pauses or resumes, R resets, Tab switches view when an FPV camera is set, and Esc releases the mouse.
7. To drive a robot, write a Python loop with `load_scene`, `Attachment`, `Simulation`, `BrowserViewer` and `WebServer`: poll input, set `sim.data.ctrl`, call `sim.step()`, then draw.
8. To get images for your own code, use `FPVCamera(model, "robot/fpv", width=640, height=480)`. Call `mujoco.mj_forward` before `camera.render`, which returns a uint8 RGB array.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/CosmosMount/rmuc2027_mjarena/blob/main/README.md) | Install, command-line options, Python integration example and FPV camera example |
| `rmuc2027_mjarena/arena_mjcf/README.md` | Field geometry, validation records and limits |
| [`rmuc2027_mjarena/`](https://github.com/CosmosMount/rmuc2027_mjarena/tree/main/rmuc2027_mjarena) | The Python package, including the field model |
| [`pyproject.toml`](https://github.com/CosmosMount/rmuc2027_mjarena/blob/main/pyproject.toml) | Python package configuration |
| [`LICENSE`](https://github.com/CosmosMount/rmuc2027_mjarena/blob/main/LICENSE) | MIT license text |

## Good to know

- The command-line program has no robot motion control. You must write the controller and the key mapping in Python.
- The library does not alter your model's collision filters, actuators, sensors, time step or solver. Check contact masks, joints, pose, time step and control period against the field.
- Complex fields may run slower than real time. Lowering the display frame rate does not fix a physics bottleneck.
- The Python example has no real-time pacing. `sim.reset()` resets only MuJoCo data, so your controller state needs its own reset.
- The web server has no authentication. Use `--host 0.0.0.0` only on a trusted network.
- `aim_delta` gives yaw and pitch steps in radians, scaled from mouse pixels by vertical field of view and image height. Your code decides how to apply them to the gimbal.
- Camera resolution cannot exceed the offscreen buffer set in the MJCF `visual/global` section. Large scenes may need a higher `max_geom`. Create, render and close the camera in one thread.
- The index entry says side openings in the field are sealed as a simulation choice. The authors say their field checks are sampled results and do not validate any given robot, controller or hardware.
- MIT license. The repository was created and last changed on 2026-10-27, so it has no visible maintenance history. The main README gives no simulation speed figures.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
