# RoboMaster-2026-Radar-Recognition: single-camera radar station code, PnX (HKUST Guangzhou)

<!-- source: https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition -->
<!-- section: vision/radar -->
<!-- about: Single-camera radar station code from PnX (HKUST Guangzhou), 2026: YOLO detection, field mapping, blind-zone prediction and referee serial output, with model weights. -->

Python software for the radar station. It finds robots in one camera view, converts them to field coordinates and sends them to the referee system over serial. PnX of HKUST Guangzhou cleaned it up from the code they ran at the 2026 competition venue; model weights and unit tests are included.

[Repository](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition) · Python · PnX (Hong Kong University of Science and Technology, Guangzhou) · 2026 · license: GPL-2.0 · last change 2026-06-15 · **[Code tour](../code-tours/pnx-hkustgz-robomaster-2026-radar-recognition.md)**

## What you need

- Hikrobot (Hikvision) industrial camera using the MVS SDK
- Hikrobot MVS SDK, installed before the camera is used
- Linux computer; NVIDIA GPU recommended
- Python, about version 3.10
- Python packages in `requirements.txt`
- Referee system serial link, e.g. `/dev/ttyACM0` or `/dev/ttyUSB0`, 115200 baud in the sample config
- TensorRT and CUDA, only for the `.engine` models

## Build and run

1. Install the Hikrobot MVS SDK, then check camera permissions and the network port settings.
2. Run `pip install -r requirements.txt`.
3. Edit `config.yaml`: `global.state` (your side: `R` red, `B` blue), `global.camera_mode` (`hik`, or local video for debugging), `global.use_serial`, `serial.port`, and the model, map and calibration paths.
4. Run `python calibration.py` and match points in the camera image to points on the field map. By default it writes `arrays_test_red.npy` or `arrays_test_blue.npy`.
5. Before a match, run `PYTHONPATH=. python rm2026_preflight_check.py` to check the configuration.
6. Start with `python main.py`. To choose a config file: `RADAR_SINGLECAM_CONFIG=config.yaml python main.py`.
7. Run the unit tests with `PYTHONPATH=. python -m unittest discover tests`.
8. To debug offline, supply your own video and set `paths.video` in the config.

## Where things are

| Path | What is there |
|---|---|
| [`main.py`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/blob/main/main.py) | Match entry point |
| [`config.yaml`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/blob/main/config.yaml) | Default settings: side, camera mode, model paths, calibration files, serial port |
| [`calibration.py`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/blob/main/calibration.py) | Tool that maps camera image points to field map points |
| [`outpost_status.py`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/blob/main/outpost_status.py) | Outpost status recognition and sending |
| [`rm2026_protocol.py`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/blob/main/rm2026_protocol.py) | Builds the RM2026 coordinate and information wave packets |
| [`RM_serial_py/`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/tree/main/RM_serial_py) | Referee system serial protocol code |
| [`blind_zone_prediction.py`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/blob/main/blind_zone_prediction.py) | Position prediction for robots in blind zones |
| [`position_filters.py`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/blob/main/position_filters.py) | Coordinate filtering |
| [`gateway/`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/tree/main/gateway) | Builds messages to teammates such as the sentry and dart |
| [`models/`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/tree/main/models) | Car, armor plate and drone weights |
| [`rm2026_preflight_check.py`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/blob/main/rm2026_preflight_check.py) | Configuration check before a match |
| [`images-2026/`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/tree/main/images-2026) | 2026 field maps, masks and display images |

## Good to know

- Processing order: YOLO car detection, YOLO armor plate classification, class smoothing over time and duplicate removal, perspective mapping to a 2800 cm x 1500 cm field, then Kalman or sliding-window filtering and blind-zone prediction.
- Output uses the RM2026 0x0305 / information wave format or an older serial protocol. Check it against the current season's referee protocol before use.
- Car and armor models come as `.pt`, `.onnx` and `.engine`. The `.engine` files are tied to the TensorRT, CUDA and GPU setup, so re-export from `.pt` or `.onnx` on a different computer.
- The drone model is `models/RM-Plane-yolo26n-p2-2026-04-03.pt`, listed only as `.pt`. The file list also shows drone projection and ground calibration scripts, but the README does not explain them.
- Red and blue use separate calibration files. Before each match, confirm that the side, calibration file, 2026 map and serial port are all correct. Calibrate again for your own camera setup.
- The README gives no detection accuracy, position error, frame rate, camera or lens model, GPU model or mounting details.
- No training dataset or training steps are mentioned. Match videos, run logs and recordings are left out.
- Two more Chinese guides sit in the top folder: one on switching settings for a match, one on the 2026 match parameters. Their text was not reviewed for this note.
- License is GPL-2.0. The repository was created and last changed on 2026-06-15, so it shows no later updates.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
