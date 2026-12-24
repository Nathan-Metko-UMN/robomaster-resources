# Code tour: RoboMaster Aim Lab (rm_aim_sim): closed-loop auto-aim simulator in Godot

<!-- source: https://github.com/dengzhihang520/rm_aim_sim -->
<!-- section: autonomy/simulation -->
<!-- about: Godot simulator for Linux that sends camera frames and gimbal state to your own C++ or Python auto-aim through shared memory, then scores the shots. -->

Godot 4.7.2 simulator for Linux x86_64 that feeds camera frames and gimbal state to your own auto-aim and scores its shots. It has Python and C++ clients plus integration tests. The GDScript core, configs and docs were not in the source read for this tour; notes on them come from the README and tests.

[Repository](https://github.com/dengzhihang520/rm_aim_sim) · license: MIT · commit `82691f2` of 2026-11-25 · [README notes](../repos/dengzhihang520-rm-aim-sim.md)

## How it runs

1. Setup: `tools/setup_godot.py` downloads Godot 4.7.2-stable, checks its SHA256 and writes `.tools/godot`. Run `./run.sh --headless --editor --import --quit` once to import assets.
2. Start: `./run.sh -- --remote` opens the simulator with external control on. `--config=<file>` selects a scenario such as `configs/outpost_2026.cfg`. The scene is `scenes/main.tscn`; its scripts were not shown.
3. Connect: `LocalClient` in `tools/local_ipc.py` opens `/dev/shm/rm_aim_sim_<channel>`, checks that your user owns it with mode 0700, and takes an exclusive lock on `client.lock`.
4. Read state: `read_state()` in `tools/local_ipc.py` polls `state.json` every 2 ms. It accepts only protocol `rm_aim_sim/2`, a new `publication`, and a wall-clock age from -0.1 to 0.25 s.
5. Request an image: `request_frame()` in `tools/local_ipc.py` writes `request.json` with a unique `request_id`. The simulator answers with `frame.json` and `frame-<request_id>.raw`.
6. Take the image: `receive_frame()` in `tools/local_ipc.py` checks the byte count and returns metadata plus rgb8 or rgba8 pixels. `tools/camera_demo.py` converts them to BGR; a comment marks where your detector goes.
7. Send a command: `send()` in `tools/local_ipc.py` writes `command.json` with `session_id`, `publisher_id`, `seq`, `control`, `fire`, `yaw` and `pitch`. Angles are radians, yaw positive left, pitch positive down.
8. Simulate: per the README, a second-order gimbal with speed and acceleration limits follows the command, and shots leave from the actual muzzle pose after a firing delay. Likely in `scripts/simulation.gd` (not shown).
9. Score: `state.json` returns `stats` (`fired`, `hit`, `resolved`, `in_flight`, `pending`, `damage`, `kills`, `hit_rate`) and `health`. `tests/integration.py` checks this whole loop.
10. Stop: `close()` in `tools/local_ipc.py` sends `control=False` and frees the lock. If commands stop arriving, the simulator cancels queued shots; `tests/integration.py` checks this.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/dengzhihang520/rm_aim_sim/blob/82691f243b4cd8cd208852e196d12156bba9daf6/README.md) | Setup, quick start, hotkeys, target presets, health and damage rules, meaning of the statistics (Chinese) |
| [`tools/control_demo.py`](https://github.com/dengzhihang520/rm_aim_sim/blob/82691f243b4cd8cd208852e196d12156bba9daf6/tools/control_demo.py) | Smallest control client: fixed yaw and pitch in degrees, optional `--fire`, prints state every 0.5 s |
| [`tools/local_ipc.py`](https://github.com/dengzhihang520/rm_aim_sim/blob/82691f243b4cd8cd208852e196d12156bba9daf6/tools/local_ipc.py) | Python client `LocalClient`: lock, state, commands, frame requests. Standard library only |
| [`tools/camera_demo.py`](https://github.com/dengzhihang520/rm_aim_sim/blob/82691f243b4cd8cd208852e196d12156bba9daf6/tools/camera_demo.py) | Reads raw camera frames; optional OpenCV window; never aims or fires |
| [`examples/cpp/sim_client_demo.cpp`](https://github.com/dengzhihang520/rm_aim_sim/blob/82691f243b4cd8cd208852e196d12156bba9daf6/examples/cpp/sim_client_demo.cpp) | C++ client `LocalSimClient` and demo `main`; needs OpenCV and nlohmann-json; always sends `fire` as false |
| [`docs/protocol.md`](https://github.com/dengzhihang520/rm_aim_sim/blob/82691f243b4cd8cd208852e196d12156bba9daf6/docs/protocol.md) | Full protocol: fields, coordinates, clocks, sequence numbers, frame handshake (described in README, not shown) |
| [`docs/integration.md`](https://github.com/dengzhihang520/rm_aim_sim/blob/82691f243b4cd8cd208852e196d12156bba9daf6/docs/integration.md) | How to connect your own auto-aim: camera matrix, extrinsics, threading (described in README, not shown) |
| [`docs/configuration.md`](https://github.com/dengzhihang520/rm_aim_sim/blob/82691f243b4cd8cd208852e196d12156bba9daf6/docs/configuration.md) | All config keys with defaults and ranges (described in README, not shown) |
| [`configs/`](https://github.com/dengzhihang520/rm_aim_sim/tree/82691f243b4cd8cd208852e196d12156bba9daf6/configs) | Scenario files: default, translate, spin, combined, vision, 2026 outpost, small and big power rune for 2025 and 2027 |
| [`tests/integration.py`](https://github.com/dengzhihang520/rm_aim_sim/blob/82691f243b4cd8cd208852e196d12156bba9daf6/tests/integration.py) | Headless end-to-end test; `static_angle()` is a worked gravity aim solution for a still target |
| [`tests/rune_integration.py`](https://github.com/dengzhihang520/rm_aim_sim/blob/82691f243b4cd8cd208852e196d12156bba9daf6/tests/rune_integration.py) | Checks the four power rune presets: `mode` 2 is small, `mode` 3 is big, and both armor lists are empty |
| [`tests/outpost_integration.py`](https://github.com/dengzhihang520/rm_aim_sim/blob/82691f243b4cd8cd208852e196d12156bba9daf6/tests/outpost_integration.py) | Checks `outpost_2026`: `mode` 1, three armor plates, 1500 HP, rotating |
| [`tests/client_examples.py`](https://github.com/dengzhihang520/rm_aim_sim/blob/82691f243b4cd8cd208852e196d12156bba9daf6/tests/client_examples.py) | Runs the Python and C++ demos against a graphical simulator and checks locking, 1440 x 1080 frames and control |
| [`scripts/`](https://github.com/dengzhihang520/rm_aim_sim/tree/82691f243b4cd8cd208852e196d12156bba9daf6/scripts) | Simulator core in GDScript, including `simulation.gd`, `bridge.gd`, `local_ipc.gd`, `camera_stream.gd`, `power_rune.gd`, `outpost.gd` (not shown) |
| [`tools/convert_official_armor.py`](https://github.com/dengzhihang520/rm_aim_sim/blob/82691f243b4cd8cd208852e196d12156bba9daf6/tools/convert_official_armor.py) | Converts the official AM02 and AM12 armor STEP files to GLB plus `geometry.json` |
| [`tools/fetch_reference_models.py`](https://github.com/dengzhihang520/rm_aim_sim/blob/82691f243b4cd8cd208852e196d12156bba9daf6/tools/fetch_reference_models.py) | Downloads pinned chassis meshes from rm-controls/rm_description and converts STL to GLB |

## To run it on your robot

- Camera input: replace your camera driver with `request_frame()` and `receive_frame()` (Python) or `request_frame()` and `try_frame()` (C++). Pass the image and its metadata on together so pose and time match the frame.
- Gimbal link: replace your serial or CAN link with `send()`. Use radians, yaw positive left, pitch positive down. Optional feedforward fields are `yaw_vel`, `pitch_vel`, `yaw_acc` and `pitch_acc`; in Python pass them as keyword arguments.
- Command rate: read a state before the first `send()`, then keep sending. The simulator disables control when commands stop. The C++ demo sends every 20 ms; the timeout value is not in the source read.
- Camera model: read `K`, `distortion`, `R_camera2gimbal`, `t_camera2gimbal`, `width` and `height` from the `camera` block of each frame instead of your own calibration file.
- Shooter: read `speed`, `gravity` and `barrel_length` from the `weapon` block of `state.json`, as `static_angle()` in `tests/integration.py` does. Set your robot's values in the config file; keys are in `docs/configuration.md`.
- Firing from C++: `send()` in `examples/cpp/sim_client_demo.cpp` hard-codes `{"fire", false}`. Add a fire argument before you test shooting.
- Target: choose a config from `configs/` or a preset such as `infantry_3_2026`, `hero_2026` or `outpost_2026`. For robot presets, health, overall armor width, plate height and motion are adjustable.
- Several runs at once: set a different `channel` under `[ipc]` in each config and pass the same name to the demo clients with `--channel`. Names allow letters, digits, `_` and `-`, up to 80 characters.

## Worth reusing

- `tools/local_ipc.py`: complete Python client in one file. Needs only the standard library and Linux.
- `LocalSimClient` in `examples/cpp/sim_client_demo.cpp`: C++ client with freshness, size and session checks. Needs Linux, OpenCV and nlohmann-json. Single thread only.
- `static_angle()` in `tests/integration.py`: yaw and pitch for a still target, with gravity and barrel length, no air drag. Needs only `math` and a state packet.
- `tools/convert_official_armor.py`: STEP to GLB at true size. Needs the OCP Python package and the exact official AM02 and AM12 files, checked by SHA256.
- `read_stl()` and `make_glb()` in `tools/fetch_reference_models.py`: binary STL to GLB with ROS to Godot axis change. Standard library only.
- Test pattern in `tests/integration.py`: start a headless simulator on a random channel, drive it, assert on `stats`. Useful for automated auto-aim tests; needs a Godot binary.

## Watch out

- `--headless` gives no camera pixels. Image tests need a graphical session with OpenGL; control-only tests can run headless.
- One client per channel. Your auto-aim and a demo cannot run on the same channel together; the second one fails on `client.lock`.
- `state.json` holds exact target data in `truth` and ideal corners in `camera.armors`. The README warns against treating them as real detections.
- Not simulated, per the README: barrel heat, buffs, respawn, own chassis motion, target body collision and 42 mm projectiles. The shooter is always 17 mm, with 20 HP damage per hit by default, even against the hero preset.
- Default health follows the 2026 University League 3V3 rules (infantry and hero 350 HP, sentry 400 HP), not the University Championship. Hit areas are described as adjustable approximations.
- `LocalClient.send()` in Python does not check state age, pause or angle range; the C++ client does. NaN or infinite values raise `ValueError` when the JSON is written. Add the missing checks in your adapter.
- The README clone command uses the GitHub account `ForgetWW520`, not `dengzhihang520`. Check which copy you are using.
- Original code is MIT, but third-party assets have separate terms: the chassis meshes are BSD-3-Clause, and armor models come from official CAD. Read `THIRD_PARTY_NOTICES.md` before sharing.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
