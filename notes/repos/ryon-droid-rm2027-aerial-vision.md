# RM2027 Aerial Vision: armor-ramming drone vision prototype, 2027 season (team not stated)

<!-- source: https://github.com/Ryon-droid/RM2027_Aerial_Vision -->
<!-- section: vision/dart-drone-vision -->
<!-- about: Python bench prototype for a 2027 armor-ramming drone: detects light bars, solves plate pose with PnP and sends 62-byte target packets; tested only on synthetic images. -->

Python vision program for a 2027 RoboMaster drone that damages the base or outpost by ramming armor plates. It finds light bars or the green guide light, estimates plate position and normal, and sends target packets to the flight controller. Bench prototype, tested only on synthetic images. Team not stated.

[Repository](https://github.com/Ryon-droid/RM2027_Aerial_Vision) · Python · 2027 · license: not stated · last change 2026-12-05

## What you need

- GC4653 camera; 1280x720 at 60 fps suggested to start
- Target board: LicheeRV Nano W (SG2002, 1 TOPS NPU, 256 MB)
- Python 3 with `requirements.txt`; versions not given in the README
- OpenCV (`opencv-python-headless` works without a display), NumPy, pyserial
- Flight controller on a serial port (example uses 115200 baud)
- ArduPilot or PX4 for the MAVLink bridge; ArduPilot SITL for simulation
- Printed chessboard, 9x6 inner corners, 25 mm squares, for calibration

## Build and run

1. In the repository root, run `python3 -m venv .venv`, then `.venv/bin/pip install -r requirements.txt`. The README says `cd vision` first, but the listed files sit at the top level.
2. Make test images without a camera: `.venv/bin/python tools/gen_synthetic.py --num 20 --color blue`
3. Run on them: `.venv/bin/python app.py --source data/synthetic/images --color blue --target base --no-output --print-every 1`
4. Run the unit tests: `.venv/bin/python -m unittest discover -s tests -t .`
5. Calibrate with 20 to 30 chessboard views, aiming for RMS under 1 px: `.venv/bin/python calib/calibrate.py --source 0 --pattern 9x6 --square 25 --auto --out camera.json`
6. Edit `config.json`: measured armor plate width and height, panel scale, HSV thresholds, camera tilt and yaw, resolution and frame rate.
7. Run live with serial output: `.venv/bin/python app.py --source 0 --target base --serial /dev/ttyS1 --baud 115200 --log run.jsonl`. Use `--show` if there is a display.
8. Test control links: `tools/sitl_test.py` sends position setpoints to ArduPilot SITL; `tools/send_mock_target.py` sends fake target packets over UDP.

## Where things are

| Path | What is there |
|---|---|
| [`app.py`](https://github.com/Ryon-droid/RM2027_Aerial_Vision/blob/main/app.py) | Main program: capture, detection, PnP pose, packet output |
| [`config.json`](https://github.com/Ryon-droid/RM2027_Aerial_Vision/blob/main/config.json) | Camera, HSV thresholds, armor plate sizes, camera mounting angles |
| [`target.py`](https://github.com/Ryon-droid/RM2027_Aerial_Vision/blob/main/target.py) | 62-byte target packet with CRC16 and UART stream resync |
| [`detect/`](https://github.com/Ryon-droid/RM2027_Aerial_Vision/tree/main/detect) | Light bar, green guide light and armor plate candidate detection |
| [`pose/`](https://github.com/Ryon-droid/RM2027_Aerial_Vision/tree/main/pose) | IPPE planar PnP and camera-to-body (forward-right-down) transforms |
| `track/kalman.py` | 2D constant-velocity Kalman filter and alpha-beta filter for outpost rotation phase |
| `comms/mavlink_bridge.py` | MAVLink for ArduPilot/PX4: GUIDED mode, position and velocity setpoints, TIMESYNC |
| [`capture/`](https://github.com/Ryon-droid/RM2027_Aerial_Vision/tree/main/capture) | Frame input from camera, RTSP, video file or image folder |
| `calib/calibrate.py` | Chessboard calibration of camera intrinsics and distortion |
| [`tools/`](https://github.com/Ryon-droid/RM2027_Aerial_Vision/tree/main/tools) | Simulation test, mock packet sender, synthetic image generator |
| [`tests/`](https://github.com/Ryon-droid/RM2027_Aerial_Vision/tree/main/tests) | Unit tests for packets, PnP and detectors |

## Good to know

- No real-field accuracy results exist. Armor plate sizes in `config.json` are placeholders, and HSV thresholds and mounting angles need tuning on real hardware.
- The armor plate outline is approximated from light bars with a scale factor, so pose accuracy depends on that ratio. Without `camera.json` the program uses rough intrinsics and distance is only indicative.
- The rotating outpost is not solved: phase prediction is not connected to `app.py`, and `yaw_rate` is always 0. The README gives 0.8π rad/s for the first 3 minutes and calls this the main difficulty.
- Target choice is basic: `--target auto` currently behaves like `base`, `face_id` is fixed at 0, and multi-face fusion for the hexagonal base is still to do.
- Packets are little-endian and carry position (m), outward normal, range, bounding box and confidence. Position and normal are in the body frame (x forward, y right, z down); the control side must convert to NED.
- The control side must align timestamps through MAVLink TIMESYNC, approach opposite to the plate normal, and hover or go around when `valid=0`.
- The README expects only about 10 to 20 fps for the full 720p Python pipeline on the LicheeRV Nano W and suggests C++ or the TDL SDK for the final version. Latency on the board has not been measured.
- Board: the 70415 production version has a 1 TOPS NPU, the 70405 beta only 0.5. An NPU detector (YOLOv5n or YOLOX-nano) is planned, not included. If the camera has no `/dev/video`, feed frames to `FrameSource` by RTSP or SDK callback.
- No license is stated. README rule summary (check official rules): base and outpost center plates take 200 damage per ram, ground robots none. The base has 100% defense while the opponent fully controls its outpost, so hit the outpost first (1000 HP, 5 hits).

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
