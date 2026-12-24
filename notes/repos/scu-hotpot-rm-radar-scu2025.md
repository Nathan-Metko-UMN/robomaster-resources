# RM_Radar_SCU2025: camera-based radar station, Hotpot (Sichuan University), 2025

<!-- source: https://github.com/SCU-Hotpot/RM_Radar_SCU2025 -->
<!-- section: vision/radar -->
<!-- about: Python camera radar station from Hotpot (Sichuan University), 2025, with two-stage TensorRT detection at about 20 fps, blind-spot prediction and double-vulnerability triggers. -->

Python radar station program by team Hotpot of Sichuan University for season 2025, modified from the PFA team's single-camera radar. It detects robots with two neural networks, maps them to field coordinates and sends them to the referee system. Multi-robot messaging is incomplete.

[Repository](https://github.com/SCU-Hotpot/RM_Radar_SCU2025) · Python · Hot Pot (Sichuan University) · 2025 · license: GPL-2.0 · last change 2025-08-17

## What you need

- Hikvision-type industrial camera (`hik_camera.py`, `MvImport` SDK bindings for Windows and Linux); model not stated
- Computer able to run TensorRT, so an NVIDIA GPU; model not stated
- Serial port link to the referee system, serial protocol v1.9.0
- Python packages in `requirements.txt`; conda is optional
- Python version not stated; cached files come from 3.9 and 3.11
- VOFA+ for viewing serial data

## Build and run

1. Before the match, check the code against the current serial protocol (README names v1.9.0), view the serial data in VOFA+, and set the port in the YAML configuration.
2. Set lens aperture and focus in advance at a distance of about 28 m, because the three-minute setup period is short.
3. In `config.yaml`, set `ExposureTime`, `state`, `COM`, `guess_table`, `conf_thres` and related values.
4. Tune lens, exposure and YOLO confidence until robots at the opponent's base are detected reliably.
5. After every change of camera position or angle, run `calibration.py`.
6. Activate the conda environment if you use one, then run `main.py`.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/SCU-Hotpot/RM_Radar_SCU2025/blob/main/readme.md) | Operating steps and a reading order for the code (Chinese) |
| [`main.py`](https://github.com/SCU-Hotpot/RM_Radar_SCU2025/blob/main/main.py) | Main program; README points to serial sending near line 493, send rate near line 499, receiving near line 587 |
| [`config.yaml`](https://github.com/SCU-Hotpot/RM_Radar_SCU2025/blob/main/config.yaml) | Match and tuning parameters: exposure, side, port, confidence, blind-spot points |
| [`calibration.py`](https://github.com/SCU-Hotpot/RM_Radar_SCU2025/blob/main/calibration.py) | Camera-to-field calibration; map layers are set near line 323 |
| [`detect_function.py`](https://github.com/SCU-Hotpot/RM_Radar_SCU2025/blob/main/detect_function.py) | Neural network detection code, judging by its name |
| [`hik_camera.py`](https://github.com/SCU-Hotpot/RM_Radar_SCU2025/blob/main/hik_camera.py) | Industrial camera interface |
| [`information_ui.py`](https://github.com/SCU-Hotpot/RM_Radar_SCU2025/blob/main/information_ui.py) | Information display, judging by its name |
| [`RM_serial_py/`](https://github.com/SCU-Hotpot/RM_Radar_SCU2025/tree/main/RM_serial_py) | Referee serial interface with send and receive examples |
| [`models/`](https://github.com/SCU-Hotpot/RM_Radar_SCU2025/tree/main/models) | Car and armor plate networks as `.onnx` and `.engine` files, plus YOLO model code |
| [`tools/`](https://github.com/SCU-Hotpot/RM_Radar_SCU2025/tree/main/tools) | Model export, ONNX to TensorRT conversion, map grid drawing and coordinate picking |
| [`images/`](https://github.com/SCU-Hotpot/RM_Radar_SCU2025/tree/main/images) | Field maps; replace these for a new field |
| [`yaml/`](https://github.com/SCU-Hotpot/RM_Radar_SCU2025/tree/main/yaml) | `car.yaml` and `armor.yaml`, one file per network |

## Good to know

- Two networks run in sequence, one for cars and one for armor plates. With TensorRT the team reports about 20 fps and considers that sufficient.
- An affine transform (README wording) turns image positions into field coordinates, with four map layers. A filter drops outliers and averages the rest. Map coordinates start at the top-left corner; serial coordinates start at the bottom-left.
- If a robot is unseen for longer than `max_inactive_time`, its buffer is cleared and the program sends predicted blind-spot positions from `guess_table`. Use `draw_map_grid.py` and `getxy.py` to pick the points.
- Coordinates for six robots go out in one 0x0305 message. The loop sleeps 0.2 s to match the 5 Hz receive rate; the README says the 2024 regionals used 10 Hz with one robot per message.
- Three decision methods can trigger double vulnerability, sent through message 0x0301 with sub-ID 0x0121. The README does not explain how they differ.
- The program receives 0x0105 (dart data), 0x020C (radar mark progress) and 0x020E (radar decision data). The README says 0x0105 and 0x020C were changed for the new protocol but not verified.
- Multi-robot messaging only sends the value 1 to the gimbal operator during double vulnerability. Tracking through armor plate occlusion is still on the to-do list.
- The README gives no installation steps, CUDA or TensorRT versions, camera or lens models, training data or accuracy figures. TensorRT `.engine` files usually must be rebuilt for your GPU and version; see `tools/onnx2engine.py`.
- License is GPL-2.0. The base project is CarryzhangZKY/pfa_vision_radar on GitHub. For another season, update the field map, blind-spot points and serial protocol.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
