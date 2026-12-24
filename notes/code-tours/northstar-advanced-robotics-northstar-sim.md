# Code tour: northstar-sim: hardware-in-the-loop test rig for auto-aim, Northstar (UMN), season 2027

<!-- source: https://github.com/Northstar-Advanced-Robotics/northstar-sim -->
<!-- section: autonomy/simulation -->
<!-- about: Python test rig that simulates the camera, control board and enemy robots for Northstar's auto-aim code and measures its errors against ground truth. -->

Python 3.10-3.12 harness (`nssim`) that plays the camera, the control board (MCB) and enemy robots for Northstar-CV, then scores its auto-aim against ground truth. Runs on a Windows or Linux PC with a Vulkan GPU; Northstar-CV runs in Docker (NVIDIA GPU) or on a Jetson. Looks usable, with tests; the turret model is a placeholder.

[Repository](https://github.com/Northstar-Advanced-Robotics/northstar-sim) · Northstar (University of Minnesota Twin Cities) · 2027 · license: not stated · commit `9fd192d` of 2026-10-01

## How it runs

1. `nssim/cli.py`: `nssim run <scenario>` or `nssim drive` gets a `RunConfig` from `nssim/scenarios.py` (`static_plate`, `spinning`, `strafing`, `drive`) and applies options such as `--fps` and `--turret`.
2. `nssim/sim/robot_constants.py` parses turret offsets from Northstar-CV's `src/constants.hpp` and plate sizes from `src/pnp_solver.hpp`, so the simulated robot matches the vision code.
3. `nssim/cv_launcher.py` starts `NorthstarCV2` with `--sim`, `--uart` and `--telemetry`, in Docker (`CvContainer`) or over SSH (`CvRemote`). `socat` turns the TCP UART into `/tmp/ttySIM`.
4. `nssim/runner.py`: `Runner._startup` runs the virtual MCB in real time until the UART and frame stream connect. `Runner.run` then advances the MCB clock in 1 ms ticks.
5. `nssim/mcb/virtual_mcb.py` sends odometry every 4 ms, health every 30 ms and robot ID every 1030 ms. `nssim/mcb/link.py` delays the bytes as a 115200 baud line would.
6. `nssim/sim/scene.py` renders the ARC field and enemy plates in SAPIEN at mid-exposure. `nssim/camera/optics.py` adds blur and glare; `nssim/camera/bayer.py` makes the RGGB Bayer image.
7. `nssim/camera/stream.py` sends each frame over TCP port 5600 at its simulated arrival time, then the run waits for an `NSAK` ack that carries the real processing time.
8. The CV's `TURRET_AIM_DATA` reaches the virtual MCB after arrival, processing and UART time. `nssim/mcb/turret.py` then moves the simulated turret toward that setpoint.
9. `nssim/telemetry.py` receives detections and filter state as JSON over UDP port 5800. `Runner` logs `frames`, `telemetry`, `events` and `uart` as `.jsonl` files in the run folder.
10. `nssim/eval.py` matches frames by `seq`, using `frame_errors` in `nssim/metrics.py`, and prints recall, plate position, filter and timing errors. `nssim/cli.py` saves them to `summary.json`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Northstar-Advanced-Robotics/northstar-sim/blob/9fd192d6af83f18624e106c5ef7a573bb608d9a0/README.md) | Setup, GPU notes, commands, and the key table for `nssim drive` |
| [`nssim/cli.py`](https://github.com/Northstar-Advanced-Robotics/northstar-sim/blob/9fd192d6af83f18624e106c5ef7a573bb608d9a0/nssim/cli.py) | All commands: `build-cv`, `run`, `drive`, `dashboard`, `eval`, `preview`, `frame` |
| [`nssim/scenarios.py`](https://github.com/Northstar-Advanced-Robotics/northstar-sim/blob/9fd192d6af83f18624e106c5ef7a573bb608d9a0/nssim/scenarios.py) | Built-in scenarios; the place to add your own |
| [`nssim/runner.py`](https://github.com/Northstar-Advanced-Robotics/northstar-sim/blob/9fd192d6af83f18624e106c5ef7a573bb608d9a0/nssim/runner.py) | `RunConfig` and the paced main loop: timing, frame delivery, logs |
| [`nssim/protocol/`](https://github.com/Northstar-Advanced-Robotics/northstar-sim/tree/9fd192d6af83f18624e106c5ef7a573bb608d9a0/nssim/protocol) | DJI serial framing, CRC8/CRC16 and message layouts between MCB and vision code |
| [`nssim/mcb/`](https://github.com/Northstar-Advanced-Robotics/northstar-sim/tree/9fd192d6af83f18624e106c5ef7a573bb608d9a0/nssim/mcb) | Virtual control board (`virtual_mcb.py`), UART timing (`link.py`), turret motion (`turret.py`) |
| [`nssim/camera/`](https://github.com/Northstar-Advanced-Robotics/northstar-sim/tree/9fd192d6af83f18624e106c5ef7a573bb608d9a0/nssim/camera) | Camera and link model, lens effects, Bayer mosaic, TCP frame protocol |
| [`nssim/sim/`](https://github.com/Northstar-Advanced-Robotics/northstar-sim/tree/9fd192d6af83f18624e106c5ef7a573bb608d9a0/nssim/sim) | SAPIEN scene, field and plate assets, enemy motion, our turret kinematics, projection |
| [`nssim/metrics.py`](https://github.com/Northstar-Advanced-Robotics/northstar-sim/blob/9fd192d6af83f18624e106c5ef7a573bb608d9a0/nssim/metrics.py) | Per-frame errors against ground truth, with the matching thresholds |
| [`nssim/eval.py`](https://github.com/Northstar-Advanced-Robotics/northstar-sim/blob/9fd192d6af83f18624e106c5ef7a573bb608d9a0/nssim/eval.py) | Totals over a run and the printed summary |
| [`nssim/live.py`](https://github.com/Northstar-Advanced-Robotics/northstar-sim/blob/9fd192d6af83f18624e106c5ef7a573bb608d9a0/nssim/live.py) | 3D viewer, keyboard driving and the camera window |
| [`nssim/dashboard/`](https://github.com/Northstar-Advanced-Robotics/northstar-sim/tree/9fd192d6af83f18624e106c5ef7a573bb608d9a0/nssim/dashboard) | aiohttp server, signal store, replay of saved runs, and the browser page in `static/` |
| [`nssim/cv_build.py`](https://github.com/Northstar-Advanced-Robotics/northstar-sim/blob/9fd192d6af83f18624e106c5ef7a573bb608d9a0/nssim/cv_build.py) | Docker images and CMake build of Northstar-CV for JetPack 6 or 7 |
| [`nssim/cv_launcher.py`](https://github.com/Northstar-Advanced-Robotics/northstar-sim/blob/9fd192d6af83f18624e106c5ef7a573bb608d9a0/nssim/cv_launcher.py) | Starts and stops Northstar-CV in Docker or on the Jetson |
| [`nssim/paths.py`](https://github.com/Northstar-Advanced-Robotics/northstar-sim/blob/9fd192d6af83f18624e106c5ef7a573bb608d9a0/nssim/paths.py) | Finds the two submodules, or the folders in `NORTHSTAR_CV_DIR` and `TR_SIM_DIR` |
| [`tests/`](https://github.com/Northstar-Advanced-Robotics/northstar-sim/tree/9fd192d6af83f18624e106c5ef7a573bb608d9a0/tests) | pytest tests for protocol, camera stream, launcher, build, dashboard, store and virtual MCB |

## To run it on your robot

- Vision program: `cv_command` in `nssim/cv_launcher.py` runs `NorthstarCV2`. Yours needs a client for the frame protocol in `nssim/camera/stream.py`, a serial port option and JSON telemetry over UDP.
- Serial messages: `nssim/protocol/messages.py` holds Northstar's IDs and layouts (`Odometry` 28 bytes, `TurretAimData` 14 bytes). Change them to match your firmware; framing is in `framing.py`.
- Control board timing: `McbConfig` in `nssim/mcb/virtual_mcb.py` sets odometry to 4 ms (a comment gives 20 ms for hero and sentry), robot ID and HP. `PLATE_LOOKUP` sets plate sizes for the fire tolerance.
- Turret geometry: `nssim/sim/robot_constants.py` reads `namespace Standard` with regular expressions. Edit `_STANDARD_DEFAULTS` or the parser if your offsets live elsewhere.
- Camera: `CameraModel` in `nssim/camera/model.py` is a Triton2 TRT016S-CC, 1440x1080, 3.45 um pixels, 6 mm lens, zero distortion. Set `calibrated` and `dist`. `LinkModel` assumes 2.5 Gbit/s.
- Turret response: `TurretConfig` in `nssim/mcb/turret.py` uses 8 Hz, damping 0.9, 12 rad/s and 150 rad/s^2. Fit these to your gimbal.
- Enemies: `TargetSpec` in `nssim/sim/targets.py` sets color, panel, radius (0.25 m), plate height offset (0.03 m) and tilt (15 deg). Edit scenarios in `nssim/scenarios.py`.
- Field: `FIELD_FLOOR` and `FIELD_ELEMENTS` in `nssim/sim/assets.py` list the ARC 2026 3v3 meshes from the TR simulator. Another field needs new meshes and `FLOOR_TOP_Z`.

## Worth reusing

- `nssim/protocol/`: DJI frame encoder and a decoder that resyncs after bad bytes. Standard library only.
- `nssim/camera/stream.py`: TCP frame server and client with acks and parallel zlib compression. The file itself uses only the standard library; the `nssim.camera` package also imports OpenCV and numpy.
- `nssim/camera/optics.py` and `bayer.py`: lens blur, light-bar glare and RGGB mosaic for any renderer. Need OpenCV and numpy.
- `nssim/dashboard/` with `nssim/bus.py` and `nssim/paths.py`: live plots of any numeric signal in a browser. Live use needs aiohttp and numpy; `replay.py` also imports `nssim/runner.py`.
- `nssim/metrics.py`: plate and filter errors for one frame. Needs numpy and the harness's record format.
- `nssim/mcb/link.py`: `UartLink` delays bytes as a real baud rate would, on a simulated clock. Standard library only.

## Watch out

- Northstar-CV is listed as a private repository. Without it, `run` and `drive` need your own vision program, and even `preview` exits unless the CV folder has a `src` directory.
- No license is stated, so ask the team before reusing code. The field and plate models come from a separate repository, the TR ARCTIC 2026 simulator.
- `nssim/mcb/turret.py` calls itself a placeholder until the firmware's cascade PID is ported. Do not tune real gimbal gains from its results.
- The source shown simulates no projectiles or hits. Scores cover detection, plate position, filter state and timing, not hit rate.
- If `constants.hpp` or `pnp_solver.hpp` is missing, `robot_constants.py` uses built-in values without a warning, so geometry errors can go unnoticed.
- `IMAGE_SIZE` in `nssim/metrics.py` is fixed at 1440x1080. Change it along with `CameraModel`, or the count of visible plates will be wrong.
- The dashboard, frame, UART and telemetry servers listen on `0.0.0.0` with no login in the code shown. Use a trusted network.
- `Appearance` in `nssim/sim/scene.py` is tuned to Northstar's detector: bar colors, dim light, and digits enlarged 1.25x so its classifier accepts them. Another detector may need other values.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
