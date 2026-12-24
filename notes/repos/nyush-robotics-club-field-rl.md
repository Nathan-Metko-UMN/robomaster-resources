# RM Sim 2027 V1.3: multiplayer RoboMaster match simulator, NYUSH Robotics Club, season 2027

<!-- source: https://github.com/NYUSH-Robotics-Club/field_RL -->
<!-- section: autonomy/simulation -->
<!-- about: Browser-based multiplayer simulator for RoboMaster 2027 matches on MuJoCo, with RMUL rules, sentry navigation, armor vision, and import of annotated CAD and C/C++ chassis code. -->

A MuJoCo server runs RMUL and RMUC matches and browsers drive the robots over the network. It ships a sentry, a tunnel-crossing infantry and a robot called "heavy" with a 42 mm module. Version 1.3.0 by NYUSH Robotics Club; it runs matches, but handling is not calibrated against real robot logs.

[Repository](https://github.com/NYUSH-Robotics-Club/field_RL) · Python · NYUSH Robotics (New York University Shanghai) · 2027 · license: not stated · last change 2026-12-22

## What you need

- Python 3.12 and locked dependencies, installed by `uv` on first start (internet needed)
- `uv` installed first; the full Windows release package includes it
- Ubuntu, macOS or Windows x64; Windows startup was not verified on a target computer
- Browser with WebGL (client uses Three.js 0.180.0)
- MuJoCo physics engine
- About 34 MiB download from GitHub on first use of the RMUC field
- Node.js, Playwright and Chrome, only for the browser tests
- Optional for import: STEP/STP, GLB or glTF model, plus C/C++ or WASM controller

## Build and run

1. Install `uv`, then open a terminal in the repository root.
2. Run `sh start.sh --field ul3 --profile mixed --open`. On Windows x64, unpack the full release package and double-click `start.cmd`.
3. Open `http://127.0.0.1:8765/`. If port 8765 is taken, add `--port 8766`. The first person to join gets the red 01 seat.
4. Drive with WASD, turn with Q/E, brake with Space. C opens the seat and navigation options, O the operator view.
5. For teammates on the local network, add `--lan` and send them the full invite link privately. The link contains the room key.
6. To test your own robot, prepare dependencies per `deploy/vscode/README.md`, then run the VS Code task `RM-Sim: One-Click Real→Sim & Live Tune (Watch)`. It imports the model, builds the controller and flashes again on each save.
7. To run the tests, sync and activate the `uv` environment, fetch the RMUC reference geometry (otherwise some tests are skipped), then on Linux run `.venv-Linux/bin/python -m unittest discover -s tests -v`.

## Where things are

| Path | What is there |
|---|---|
| `deploy/vscode/README.md` | Guide to one-click import, live tuning, flashing and rollback |
| `docs/sim2real-audit.md` | What carries over between robot and simulator, and what must be rechecked on hardware |
| `docs/cad-annotation-spec.md` | How to annotate CAD so the chassis, wheels and mounting positions import |
| `profiles/control/drive.h` | Interface that a C/C++ chassis controller must follow |
| `profiles/control/heavy_ethercat.cpp` | Example chassis controller for the heavy robot |
| [`arena/`](https://github.com/NYUSH-Robotics-Club/field_RL/tree/main/arena) | Simulation core: physics stepping, terrain, referee, rooms, sentry, infantry, lidar and vision |
| `arena/rmul.py` | RMUL referee and coin logic; rules described in docs/rmul-2027-rules.md |
| `docs/odin1-sentry-nav.md` | Sentry lidar navigation: sensor limits and route tests |
| `docs/camera.md` | Camera calibration, armor vision and Hikvision presets |
| `docs/HEAVY_REPORT.md` | Heavy robot: module attachment, joint loads and 42 mm shooter results |
| [`web/`](https://github.com/NYUSH-Robotics-Club/field_RL/tree/main/web) | Browser client: 3D view, operator HUD and room menu |
| `deploy/README.md` | Server deployment and rollback, including the Ubuntu service |

## Good to know

- No license is stated, so ask the club before reusing code or models. The repository has 0 stars and was created 2026-12-12, with the last change on 2026-12-22.
- Simulation only: flashing updates a simulated seat. It does not connect to a real robot, MCU or referee hardware. Sensors, timing and hardware interfaces must be rechecked on the robot.
- Handling was not tuned with real robot logs. The standard sample car is a 16.2 kg demo model with spherical contacts approximating omni wheels. The POWER display is an estimate relative to 80 W.
- Your own robot needs four-wheel CAD annotated to the project's spec and a controller that implements `drive.h`. Only motion code is run; the full firmware is not ported.
- The physics step is 2 ms (500 Hz target). In a short test, manual driving with mixed robots rose from 258 Hz to about 499 Hz. Several rooms or other load can lower sustained speed.
- The sentry starts with an empty map and uses only its own observations, with a 15 Hz lidar scan. Armor vision detects plates in RGB images and tracks them with a Kalman filter, without reading true target positions.
- RMUL 3v3 and 1v1 follow the 2027 rules, but coin revival and slow return after defeat are simulator additions. Field collisions are approximate, and the RMUC power rune turns on screen but not in the physics.
- One server holds 4 rooms by default, 16 at most (`--max-rooms`). Any admitted member can tune robots or reset the match. LAN mode is plain HTTP: the key controls entry but does not encrypt traffic.
- The `infantry`, `vision` and `cross_tunnel` branches each run the full V1.3 and focus on one topic. Despite its name, `infantry` covers the sentry, Odin1 lidar navigation, behavior tree and RMUL resupply.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
