# robomaster-tt-control: RoboMaster TT (Tello) drone control app with video and gestures

<!-- source: https://github.com/DavidXuAutel/robomaster-tt-control -->
<!-- section: s1-ep/projects -->
<!-- about: Python app to fly a RoboMaster TT (Tello) drone with live video, keyboard, hand gestures and swappable inference, plus a MuJoCo twin. -->

Python desktop app for the small RoboMaster TT / Tello drone, not a competition drone. It joins live video, keyboard flight, swappable inference and MediaPipe hand gestures over Tello SDK 3.0 UDP. Written by GitHub user DavidXuAutel; team not stated. Includes tests and offline simulation.

[Repository](https://github.com/DavidXuAutel/robomaster-tt-control) · Python · license: not stated · last change 2026-08-19

## What you need

- RoboMaster TT / Tello drone with Tello SDK 3.0 (Wi-Fi name `TELLO-*` or `RMTT-*`)
- Python 3.9+
- Computer with Wi-Fi and a graphical display (local desktop, VNC or X11 forwarding)
- macOS for the one-command network setup in `auto_fly.py`
- Wi-Fi router, only if drone and computer are to share a local network
- MediaPipe Gesture Recognizer for gesture control
- MuJoCo and a Mission Pad, only for the simulated twin
- `requirements-dev.txt` for the full tests, offline simulation and trajectory plots

## Build and run

1. Create the environment: `python3 -m venv .venv`, `source .venv/bin/activate`, `pip install -r requirements.txt`.
2. Direct connection: join the drone's Wi-Fi, then run `python main.py`. It detects the 192.168.10.x address; if it fails, use `python main.py --local-ip 192.168.10.2 -v`.
3. Router mode on macOS: run `python auto_fly.py`. The first run asks for the router Wi-Fi details, then it moves the drone to the router, finds its IP and opens the interface.
4. Click CONNECT or press C to enter SDK mode and start video. T takes off, L lands, W/S/A/D/R/F/Q/E move, Space hovers, X quits. Esc is an emergency motor stop.
5. Check gestures without flying: `python auto_fly.py --gesture-dry-run`. The TAKEOFF and LAND buttons and the keyboard still send real commands in this mode.
6. Test gestures in flight: `python auto_fly.py --gesture-flight-test`, then CONNECT, check battery and picture, TEST ARM, takeoff gesture, landing gesture.
7. Add your own model: subclass `InferenceBackend` from `tt_control.inference`, implement `infer(frame)` to return a frame, and pass it with `App(cfg, inference=MyDetector()).run()`.
8. Optional: `pip install mujoco`, then `python main.py --mujoco -v`. Run the tests with `python -m pytest tests/ -q` after installing `requirements-dev.txt`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/DavidXuAutel/robomaster-tt-control/blob/main/README.md) | Setup, key bindings, gestures, MuJoCo twin and inference example, in Chinese |
| [`main.py`](https://github.com/DavidXuAutel/robomaster-tt-control/blob/main/main.py) | Main entry point for the control interface |
| [`auto_fly.py`](https://github.com/DavidXuAutel/robomaster-tt-control/blob/main/auto_fly.py) | One-command macOS network setup, then starts the interface |
| [`station_mode.py`](https://github.com/DavidXuAutel/robomaster-tt-control/blob/main/station_mode.py) | Separate `setup` and `find` steps for router mode, for debugging |
| `tt_control/app.py` | Main loop of the interface |
| `tt_control/tello_client.py` | UDP commands and drone state |
| `tt_control/video_stream.py` | H.264 video stream |
| `tt_control/inference.py` | Inference interface; register new backends in `create_backend()` |
| `tt_control/control.py` | Key bindings |
| [`wifi_config.example.json`](https://github.com/DavidXuAutel/robomaster-tt-control/blob/main/wifi_config.example.json) | Template for the local Wi-Fi settings file |
| `docs/superpowers/specs/` | Design notes |
| [`tests/`](https://github.com/DavidXuAutel/robomaster-tt-control/tree/main/tests) | Regression tests, run with pytest |

## Good to know

- No license is stated, so ask the author before reusing the code.
- This targets the TT/Tello and its SDK. The README mentions no referee system, shooter or competition flight controller, so for a competition drone mainly the interface and inference structure could carry over.
- Takeoff gesture: raise an open palm within about 0.5 to 1.2 s; needs a connection, 30% battery and the drone on the ground. Landing gesture: a finger snap, by vision only. `auto_fly.py` turns gestures on; with `main.py` add `--inference gestures`.
- The flight test mode needs at least 50% battery and disables horizontal control. The author measured a height of about 40 cm after automatic takeoff. Logs go to `logs/gesture_flight_tests/`.
- Personal gestures: record 10 takeoff, 10 landing and 10 non-trigger motions. The app compares 21-point hand tracks with dynamic time warping (DTW) and sets the thresholds itself.
- Esc is an emergency motor stop; use L for a normal landing. In SDK mode the drone lands by itself after about 15 s without commands, so the app sends regular `rc` messages.
- The MuJoCo twin takes position from the Mission Pad under the drone. Without a visible pad, horizontal position is unreliable. Trajectories are saved as CSV and JSON in `logs/trajectories/`.
- The file list also shows obstacle avoidance, mission, calibration and simulation scripts (`sim_avoidance.py`, `fly_real_mission.py`, `mission_brain/`, `server/`). The README does not explain them.
- The README gives no gesture recognition accuracy, video latency or Windows instructions. The automatic Wi-Fi setup is described for macOS only.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
