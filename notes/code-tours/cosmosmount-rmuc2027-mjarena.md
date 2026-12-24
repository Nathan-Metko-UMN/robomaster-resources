# Code tour: rmuc2027_mjarena: RMUC 2027 field in MuJoCo with browser viewer (team not known)

<!-- source: https://github.com/CosmosMount/rmuc2027_mjarena -->
<!-- section: autonomy/simulation -->
<!-- about: Python library with the RMUC 2027 field for MuJoCo: attach your own robot MJCF, step physics, view and send input in a browser, and read camera images. -->

Python 3.10+ library that loads the RMUC 2027 field into MuJoCo 3.15+, attaches your robot MJCF, steps physics and shows it in a browser on a PC. Version 0.1.0. Scene, input, viewer and camera code are all present; robot model, controller, policy and game rules are not.

[Repository](https://github.com/CosmosMount/rmuc2027_mjarena) · 2027 · license: MIT · commit `ffd1eb7` of 2026-10-27 · [README notes](../repos/cosmosmount-rmuc2027-mjarena.md)

## How it runs

1. `pyproject.toml` installs the command `arena-sim`, which calls `main()` in `rmuc2027_mjarena/__main__.py`. It parses the options and maps the name `rmuc2027` to `arena_mjcf/model.xml`; any other `--arena` value is used as a file path.
2. `load_scene()` in `scene.py` opens the arena with `mujoco.MjSpec.from_file`, adds one world frame per `Attachment` (position in m, quaternion w, x, y, z), attaches each robot with its name prefix and compiles one `MjModel`.
3. `Simulation` in `scene.py` creates the `MjData` and runs `mj_forward`. `step()` calls `mj_step` with whatever is in `data.ctrl`; `reset()` restores the default state or a keyframe.
4. With `--headless`, `__main__.py` runs `--steps` steps (default 1000) as fast as possible, prints the step count and simulated time, and exits. No viewer packages are imported.
5. Otherwise `BrowserViewer` in `viewer.py` starts a Viser server on a free local port, builds a `ViserMujocoScene` and adds the "First person" checkbox. It keeps its own `MjData` copy for display.
6. `WebServer` in `input.py` starts an asyncio thread on `--host`/`--port` (default 127.0.0.1:8080). It serves the page, relays the `/viewer` WebSocket to Viser and receives keys and mouse on `/input`.
7. In the browser, `web/input.js` catches the configured keys before Viser does and sends held keys, `mouse_delta` in pixels and `aim_delta` in radians as JSON. It also sends a heartbeat every 125 ms by default.
8. Each loop in `__main__.py` passes the view mode to `web.set_first_person()`, then calls `web.poll()` for an `InputState`. P toggles pause, R resets, and Tab switches the view if `--fpv-camera` is set. Your own loop would set `sim.data.ctrl` here.
9. Unless paused, the loop then calls `sim.step()`. It always calls `viewer.draw(sim.data)`, which publishes only when a client is connected and a frame is due (30 Hz default). The loop sleeps to hold real time.
10. Separately, `FPVCamera.render()` in `fpv.py` returns an RGB `uint8` array (default 640 x 480) from a named model camera, for vision code. `arena-sim` does not use it; you call it from your own script.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/CosmosMount/rmuc2027_mjarena/blob/ffd1eb7d1d1a2d1654125d8f316fdb0fdac6d001/README.md) | Chinese guide: install, command line examples, Python loop example, camera setup |
| [`rmuc2027_mjarena/__main__.py`](https://github.com/CosmosMount/rmuc2027_mjarena/blob/ffd1eb7d1d1a2d1654125d8f316fdb0fdac6d001/rmuc2027_mjarena/__main__.py) | `arena-sim` command: options, headless run, viewer loop with pause and reset; the best example to copy |
| [`rmuc2027_mjarena/scene.py`](https://github.com/CosmosMount/rmuc2027_mjarena/blob/ffd1eb7d1d1a2d1654125d8f316fdb0fdac6d001/rmuc2027_mjarena/scene.py) | `Attachment`, `load_scene()`, `Simulation`: combine arena and robots, step, reset |
| [`rmuc2027_mjarena/fpv.py`](https://github.com/CosmosMount/rmuc2027_mjarena/blob/ffd1eb7d1d1a2d1654125d8f316fdb0fdac6d001/rmuc2027_mjarena/fpv.py) | `FPVCamera`: offscreen RGB images from a model camera |
| [`rmuc2027_mjarena/viewer.py`](https://github.com/CosmosMount/rmuc2027_mjarena/blob/ffd1eb7d1d1a2d1654125d8f316fdb0fdac6d001/rmuc2027_mjarena/viewer.py) | `BrowserViewer`: Viser display, first-person view, frame rate limit |
| [`rmuc2027_mjarena/input.py`](https://github.com/CosmosMount/rmuc2027_mjarena/blob/ffd1eb7d1d1a2d1654125d8f316fdb0fdac6d001/rmuc2027_mjarena/input.py) | `InputState`, `WebServer`: page serving, Viser relay, keyboard ownership and timeouts |
| [`rmuc2027_mjarena/web/input.js`](https://github.com/CosmosMount/rmuc2027_mjarena/blob/ffd1eb7d1d1a2d1654125d8f316fdb0fdac6d001/rmuc2027_mjarena/web/input.js) | Browser side: key capture, pointer lock, mouse to angle conversion, reconnect |
| [`rmuc2027_mjarena/web/index.html`](https://github.com/CosmosMount/rmuc2027_mjarena/blob/ffd1eb7d1d1a2d1654125d8f316fdb0fdac6d001/rmuc2027_mjarena/web/index.html) | Page that holds the viewer frame, connection status and capture button (content not shown) |
| [`rmuc2027_mjarena/arena_mjcf/README.md`](https://github.com/CosmosMount/rmuc2027_mjarena/blob/ffd1eb7d1d1a2d1654125d8f316fdb0fdac6d001/rmuc2027_mjarena/arena_mjcf/README.md) | Field geometry, validation and limits, according to the main README (content not shown) |
| [`rmuc2027_mjarena/arena_mjcf/model.xml`](https://github.com/CosmosMount/rmuc2027_mjarena/blob/ffd1eb7d1d1a2d1654125d8f316fdb0fdac6d001/rmuc2027_mjarena/arena_mjcf/model.xml) | Top-level MJCF file of the RMUC 2027 field (content not shown) |
| [`rmuc2027_mjarena/arena_mjcf/`](https://github.com/CosmosMount/rmuc2027_mjarena/tree/ffd1eb7d1d1a2d1654125d8f316fdb0fdac6d001/rmuc2027_mjarena/arena_mjcf) | Also XML files for collision, closure, surface repair and visual parts, plus `provenance.json` and `surface_repair_sources.json` (contents not shown) |
| [`rmuc2027_mjarena/arena_mjcf/assets/`](https://github.com/CosmosMount/rmuc2027_mjarena/tree/ffd1eb7d1d1a2d1654125d8f316fdb0fdac6d001/rmuc2027_mjarena/arena_mjcf/assets) | 131 mesh files, `visual_000.msh` to `visual_130.msh` |
| [`rmuc2027_mjarena/__init__.py`](https://github.com/CosmosMount/rmuc2027_mjarena/blob/ffd1eb7d1d1a2d1654125d8f316fdb0fdac6d001/rmuc2027_mjarena/__init__.py) | Public names: `Attachment`, `Simulation`, `load_scene`, `FPVCamera` |
| [`pyproject.toml`](https://github.com/CosmosMount/rmuc2027_mjarena/blob/ffd1eb7d1d1a2d1654125d8f316fdb0fdac6d001/pyproject.toml) | Dependencies, the optional `viewer` extra and the `arena-sim` entry point |

## To run it on your robot

- Robot model: supply your own MJCF through `--model` or `Attachment(path, prefix, position, quaternion)`. The command line can set the position but not the rotation, so use Python for a rotated start pose.
- Names: every joint, actuator, sensor and camera of the robot gets the prefix. The command line default is `object/`; the README Python example uses `robot/`. Look names up with the prefix included.
- Control: base your loop on `__main__.py`. Call `web.set_first_person()` each loop, or `aim_delta` stays zero, then `web.poll()`, set `sim.data.ctrl` and call `sim.step()`. No drive, gimbal or shooter control is included.
- Physics options: the arena's global options apply to the whole scene, and `load_scene()` does not rewrite the robot's. Check time step, solver, contact masks and control period against `arena_mjcf/model.xml`.
- Camera: define a `<camera>` in the robot MJCF with your own `pos`, `xyaxes` and `fovy`. The README example uses `fovy="60"` and looks along the robot's +X axis.
- Image size: set `width` and `height` in `FPVCamera`. They must fit the offscreen buffer set in the MJCF `visual/global`. Raise `max_geom` (default 10000) for large scenes.
- Keys: pass the DOM key codes your operator controls need, such as `KeyW`, in `keys` of `WebServer`. `arena-sim` registers only P, R and, with `--fpv-camera`, Tab.
- PC without a display: choose a MuJoCo offscreen backend before Python starts, for example `MUJOCO_GL=egl`, or `FPVCamera` may have no OpenGL context.

## Worth reusing

- `arena_mjcf/`: the RMUC 2027 field as MJCF with meshes. Copy the whole folder, since asset paths resolve relative to the MJCF file. Needs MuJoCo.
- `scene.py`: small helper that attaches several prefixed MJCF models to any arena. Needs only `mujoco`.
- `fpv.py`: camera images as NumPy arrays for testing vision code. Needs `mujoco`, `numpy` and a working OpenGL backend.
- `input.py` with the `web/` folder: browser keyboard and mouse input with one keyboard owner and a timeout. Needs `viser` and `websockets`.
- `viewer.py`: browser display of any MuJoCo model with a first-person switch. Needs `mujoco`, `numpy`, `mjviser` and `viser`.

## Watch out

- The web server has no login. `--host 0.0.0.0` lets anyone on the network view and send input. The README says to use it only on a trusted network.
- Speed: if physics is slower than real time, the loop in `__main__.py` drops the lost time and prints no warning. A lower display rate does not fix slow physics, according to the README.
- `viewer.py` uses private parts of its libraries (`viser._messages`, `_websock_server`, `_scene_offset`, `_mesh_groups`). Keep the version limits in `pyproject.toml`, or updates may break the first-person view.
- `BrowserViewer` and the README's `WebServer` example both use port 8080. Pass `port=0` to `BrowserViewer`, as the README does, to avoid a clash.
- `sim.reset()` resets only MuJoCo data. Reset your own controller state too. The R key in `arena-sim` goes to the default state, not to a keyframe.
- Threads: `draw()` and `poll()` belong in the simulation thread, and `FPVCamera` must be created, used and closed on one thread. Call `mujoco.mj_forward` after a step so the image matches the current pose.
- Held keys are released after 0.5 s without a message, and a second browser cannot take over while one holds keys. `InputState` then shows no keys, but `data.ctrl` keeps its last value unless your loop clears it.
- The source shown has no referee system, projectile, barrel heat or power limit code. The field XML, field README and JSON files were not shown, so geometry accuracy and mesh origin could not be checked.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
