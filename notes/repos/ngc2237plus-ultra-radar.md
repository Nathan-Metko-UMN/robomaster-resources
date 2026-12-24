# ultra_radar: single-camera radar station, Ultra (Chengdu University), season 2025

<!-- source: https://github.com/NGC2237plus/ultra_radar -->
<!-- section: vision/radar -->
<!-- about: Python single-camera radar station by Ultra (Chengdu University) for season 2025, based on PFA's code, with trained models, blind-spot ranking, video recording and PyQt5 test tools. -->

Python software for a radar station that finds robots with one camera, computes their map positions and sends them to the referee system over serial. Team Ultra adapted team PFA's open-source code to the 2025 map and protocol and used it in competition. Car and armor plate models are included.

[Repository](https://github.com/NGC2237plus/ultra_radar) · Python · Ultra (Chengdu University) · 2025 · license: GPL-2.0 · last change 2025-07-16

## What you need

- Developed on Windows 11 24H2, i5-12500H, 16 GB RAM
- NVIDIA GPU: developed on an RTX 3050 (4 GB) with CUDA 12.1
- TensorRT, version 8.6.1 recommended
- Python packages in `requirements.txt`
- PyQt5 for the test tools
- Hikvision industrial camera, or a USB camera
- TTL serial link to the referee system
- Camera mount: the README advises a height of 3 m or more

## Build and run

1. Install the packages in `requirements.txt` and TensorRT (8.6.1 recommended).
2. At the top of `main.py`, set `state` (`'R'` red, `'B'` blue), `USART` (1 turns serial on), `user_com` (serial port) and `user_map` (map image).
3. Set `user_mode` in `main.py`: `'test'` for the image or video in `user_img_test`, `'hik'` for the Hikvision camera (also set `user_ExposureTime` and `user_Gain`), `'video'` for a USB camera.
4. Pick blind-spot coordinates with the axis tool (`RMUC_axis.py` in the file list) and enter them in `guess_table` near line 144 of `main.py`.
5. Tune `d_factor` and `cos_factor` in `guess_plt.py`: put the last two seen positions in list `l1` (line 100), run it and check the ranking. Copy the values to `main.py` near line 52.
6. To test without a referee system, run the PyQt5 serial tool (the root `.py` file starting with `QT_`). Choose side, port and baud rate. Its port must differ from the one in `main.py`.
7. Run `main.py`. The camera must be calibrated against the map before positions are valid. Set `save_img = 1` to record the map, raw camera and detection videos.

## Where things are

| Path | What is there |
|---|---|
| [`main.py`](https://github.com/NGC2237plus/ultra_radar/blob/master/main.py) | Main program, with user settings at the top and the blind-spot table |
| [`requirements.txt`](https://github.com/NGC2237plus/ultra_radar/blob/master/requirements.txt) | Python dependencies |
| [`calibration.py`](https://github.com/NGC2237plus/ultra_radar/blob/master/calibration.py) | Camera-to-map calibration, by its name |
| [`RMUC_axis.py`](https://github.com/NGC2237plus/ultra_radar/blob/master/RMUC_axis.py) | Appears to be the tool the README calls `RMUL_axis.py`, for reading map coordinates |
| [`guess_plt.py`](https://github.com/NGC2237plus/ultra_radar/blob/master/guess_plt.py) | Test script for blind-spot ranking, with a map plot |
| [`PNG_draw.py`](https://github.com/NGC2237plus/ultra_radar/blob/master/PNG_draw.py) | PyQt5 tool that draws test maps and height mask maps |
| [`RM_serial_py/`](https://github.com/NGC2237plus/ultra_radar/tree/master/RM_serial_py) | Serial code with send and receive examples |
| [`models/`](https://github.com/NGC2237plus/ultra_radar/tree/master/models) | Car and armor plate models as ONNX and TensorRT `.engine` files |
| [`onnx2engine.py`](https://github.com/NGC2237plus/ultra_radar/blob/master/onnx2engine.py) | ONNX to TensorRT engine conversion, by its name |
| [`hik_camera.py`](https://github.com/NGC2237plus/ultra_radar/blob/master/hik_camera.py) | Hikvision camera code; vendor bindings are in `MvImport/` and `MvImport_Linux/` |
| [`images/`](https://github.com/NGC2237plus/ultra_radar/tree/master/images) | Resource files, including the 2025 map |
| [`yaml/`](https://github.com/NGC2237plus/ultra_radar/tree/master/yaml) | Config files for the car and armor plate models |

## Good to know

- Reported result: 1101.9 s average vulnerable time per match, first in the central regional, with 3 or more robots usually identified per match.
- When a robot disappears, candidate blind spots are ranked by a weighted sum of direction similarity (from its last two positions) and exponential distance decay. PFA's code predicted blind spots only for the sentry; this version covers all ground robots.
- The map has 3 height layers: ground, 200 mm and 600 mm. If a robot sits on a layer boundary and no layer matches, the code uses the middle layer.
- 2025 protocol changes handled: marking progress now arrives as a 0 or 1 flag (scaled to 0 or 100), robot 5 is absent, and the dart target is read with a 6-bit right shift instead of 5.
- Known limits: weak long-range detection, large blind areas on the team's own side, and a tripod that can shift on the vibrating radar platform.
- Double vulnerability depends on darts. If the enemy outpost is still standing, the dart target cannot be switched and it cannot be triggered.
- Accuracy depends heavily on calibration, and setup time is short. The team suggests two people: one for cabling, one for calibration and running the code. Testing does not need a full field: a 5 m x 5 m area with 4 measured markers can work.
- The README covers only changes from PFA's code and gives no install commands or detailed calibration steps. See github.com/CarryzhangZKY/pfa_vision_radar for the base project. The dataset is at github.com/NGC2237plus/Ultra-Radar-Dataset-2025.
- License is GPL-2.0. The map and serial protocol are for season 2025, so check both against the current rules before use.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
