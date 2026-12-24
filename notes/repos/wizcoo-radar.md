# Wildwolf Radar: radar station software with two-stage YOLOv5 detection (season 2025)

<!-- source: https://github.com/Wizcoo/Radar -->
<!-- section: vision/radar -->
<!-- about: Wildwolf's 2025 radar station in Python: two-stage YOLOv5 detection, three-layer affine field mapping, blind-zone prediction and referee serial output. -->

Python software for team Wildwolf's 2025 radar station. It detects robots and their armor plates in a camera image, converts them to field map positions, and sends those to the referee system over serial. The repository includes ONNX models, calibration code and operating notes.

[Repository](https://github.com/Wizcoo/Radar) · Python · wild wolf (Guangzhou City University of Technology) · 2025 · license: MIT · last change 2025-05-11

## What you need

- Hikvision industrial camera (recommended) or USB camera
- Hikvision camera SDK and MVS driver, if a Hikvision camera is used
- NVIDIA GPU with CUDA (recommended for real-time speed)
- Serial link to the referee system, usually a USB-to-TTL adapter, 115200 baud
- Windows or Linux (camera SDK folders exist for both)
- Python 3.8+
- PyTorch 1.7+
- OpenCV 4.5+
- NumPy and PySerial

## Build and run

1. Clone `https://github.com/Wizcoo/Radar`. The clone address in the README is a placeholder.
2. Install the Python packages with `pip install -r requirements.txt`.
3. For a Hikvision camera, install the SDK: the README points to an installer in `MvImport/` on Windows and to instructions in `MvImport_Linux/` on Linux.
4. Prepare the affine matrices `arrays_test_red.npy` and `arrays_test_blue.npy` for your camera position. `calibration.py` appears to be the tool for this; the README gives no steps.
5. In `main.py`, set the side with `state = 'R'` (red) or `state = 'B'` (blue).
6. In `main.py`, set `camera_mode` to `'hik'` (Hikvision), `'video'` (USB camera) or `'test'` (test mode).
7. In `main.py`, set the port in `serial.Serial('/dev/ttyUSB0', 115200, timeout=1)` to match your computer.
8. Start it with `python main.py`.

## Where things are

| Path | What is there |
|---|---|
| [`main.py`](https://github.com/Wizcoo/Radar/blob/main/main.py) | Main program; side, camera mode and serial port are set here |
| [`detect_function.py`](https://github.com/Wizcoo/Radar/blob/main/detect_function.py) | YOLOv5 detector |
| [`calibration.py`](https://github.com/Wizcoo/Radar/blob/main/calibration.py) | Calibration script, judging by its name; not described in the README |
| `RM_serial_py/ser_api.py` | Serial communication with the referee system |
| [`hik_camera.py`](https://github.com/Wizcoo/Radar/blob/main/hik_camera.py) | Hikvision camera interface |
| [`information_ui.py`](https://github.com/Wizcoo/Radar/blob/main/information_ui.py) | Drawing functions for the information display |
| [`diagnostic.py`](https://github.com/Wizcoo/Radar/blob/main/diagnostic.py) | System diagnostic tool |
| [`models/`](https://github.com/Wizcoo/Radar/tree/main/models) | `car.onnx` for robot detection and `armor.onnx` for armor plate detection |
| [`yaml/`](https://github.com/Wizcoo/Radar/tree/main/yaml) | Model configuration files `car.yaml` and `armor.yaml` |
| [`onnx2engine.py`](https://github.com/Wizcoo/Radar/blob/main/onnx2engine.py) | ONNX to TensorRT engine conversion, judging by its name |
| [`images/`](https://github.com/Wizcoo/Radar/tree/main/images) | Field maps: general, red view, blue view, and a map mask |
| MvImport/ and MvImport_Linux/ | Hikvision camera SDK files for Windows and Linux |

## Good to know

- Detection has two stages: the first model finds robots in the full image, the second finds armor plates inside each robot region.
- Position mapping uses precalibrated affine transforms for three height layers: ground, R-shaped highland and ring-shaped highland. If positions are wrong, the README says to recalibrate and check that the map matches your side.
- Positions are smoothed with a sliding-window mean, and outliers are checked to prevent sudden jumps. Tune `window_size` for image stability and `conf_thres` (detection confidence), camera exposure and gain for the venue lighting.
- When a robot is out of view, the program predicts its position from preset points and past data, and adjusts the prediction using the marking progress received from the referee system.
- It also handles the double-vulnerability effect, which the README links to the dart: it reads the status from the referee system and can request the effect.
- The README recommends converting the ONNX models to TensorRT engine files and claims about 10 times faster inference. It gives no frame rate, accuracy or position error.
- The project was made for the 2025 season. Check the maps, preset points and referee serial protocol against the current rules before reuse.
- Two Chinese guides in the top folder cover calibration and match-day operation, and a Python script with a Chinese name checks the environment, judging by its name. None were read for this note, so translate the guides before setup.
- MIT license. Last change was 2025-05-11. The README does not describe training data or how to retrain the models.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
