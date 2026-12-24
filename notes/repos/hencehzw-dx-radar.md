# DX_Radar: RM2025 radar station with YOLOv5/TensorRT and one or two Hikvision cameras

<!-- source: https://github.com/HenceHzw/DX_Radar -->
<!-- section: vision/radar -->
<!-- about: RM2025 radar station program in Python that locates robots with YOLOv5 on TensorRT and one or two Hikvision cameras, then sends field coordinates over serial. -->

Python program for the RoboMaster 2025 radar station. It detects robots and armor plates in camera or recorded video, converts them to field coordinates, filters and predicts positions, shows them on a map and sends them over serial. The README does not name the team.

[Repository](https://github.com/HenceHzw/DX_Radar) · Python · 2025 · license: not stated · last change 2026-05-22

## What you need

- Linux (recommended)
- Python 3.8 or 3.9
- NVIDIA GPU with CUDA
- TensorRT 8.6.1
- torch and torchvision matched to the local CUDA version
- Hikvision MVS SDK, installed at system level
- Main camera: default identifier MV-CE060-10UC
- Optional sub camera: default identifier MV-CS016-10UC
- Serial device such as `/dev/ttyUSB0`, 115200 baud

## Build and run

1. Install the Hikvision MVS SDK and TensorRT 8.6.1, then run `pip install -r requirements.txt`. Install `torch`, `torchvision` and `tensorrt` separately to match your CUDA version.
2. Edit `info/config_info.yaml`: team color `global.IS_RED`, `global.Test_MODE` to suit the map, `global.camera_mode` (`camera` or `video`), `global.USE_SUB_CAMERA`, `global.USE_SERIAL_PORT`, model paths and camera intrinsics.
3. If your cameras have other names, models or serial numbers, change the default identifiers in `camera/Binocular_camera.py`.
4. Run `python3 location_v2.py`: hold a frame with `Start Calib.`/`Stop Calib.`, click 4 points per height layer (`Switch Height`), then `Save & Exit`. Field coordinates come from `loaction` (sic) in the config.
5. For serial output, check ports with `ls /dev/tty*` and grant access, for example `sudo chmod 777 /dev/ttyUSB0`.
6. Start with `python3 main_v3.py --device cuda:0 --color 0 --record 0`. `--color` is your own team: 1 red, 0 blue. `--record 1` saves the raw video.
7. Or open the Tkinter launcher with `python3 app.py` or `bash start_app.sh`. The script also tries to set permissions on `/dev/ttyUSB0`; set `PYTHON` to choose an interpreter.
8. To test without cameras, set `camera_mode: 'video'` and `MAIN_VIDEO_FILE_PATH` (plus `SUB_VIDEO_FILE_PATH` if used), set `USE_SERIAL_PORT: False`, then run `main_v3.py`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HenceHzw/DX_Radar/blob/main/README.md) | Setup, configuration, calibration and run instructions, in Chinese |
| [`main_v3.py`](https://github.com/HenceHzw/DX_Radar/blob/main/main_v3.py) | Current main program |
| [`location_v2.py`](https://github.com/HenceHzw/DX_Radar/blob/main/location_v2.py) | Current calibration program, paired with the main program |
| [`info/`](https://github.com/HenceHzw/DX_Radar/tree/main/info) | `config_info.yaml` and the calibration matrices in `info/location/` |
| [`camera/`](https://github.com/HenceHzw/DX_Radar/tree/main/camera) | Hikvision SDK wrapper and capture from one or two cameras |
| [`model/`](https://github.com/HenceHzw/DX_Radar/tree/main/model) | YOLOv5/TensorRT inference code, model files and yaml files |
| [`serial_script/`](https://github.com/HenceHzw/DX_Radar/tree/main/serial_script) | Serial communication, coordinate filtering, prediction and sending; start with `commute.py` and `Serial_communicate.py` |
| [`file_need/`](https://github.com/HenceHzw/DX_Radar/tree/main/file_need) | Map height table, polygons and other helper data |
| [`image/`](https://github.com/HenceHzw/DX_Radar/tree/main/image) | Field maps, masks and prediction points |
| [`Tools/`](https://github.com/HenceHzw/DX_Radar/tree/main/Tools) | Helper scripts for calibration, maps, video and testing |
| [`app.py`](https://github.com/HenceHzw/DX_Radar/blob/main/app.py) | Tkinter launch panel |
| [`backup_versions/`](https://github.com/HenceHzw/DX_Radar/tree/main/backup_versions) | Older main and calibration programs, plus `main/main_v4.py` with an armor plate classifier |

## Good to know

- Detection has two stages: `car.engine` finds robots and `armor.engine` finds armor plates. Plate positions become field coordinates through a perspective transform, and results from both cameras are merged without duplicates.
- A map mask selects a different transform matrix for each field height layer, so calibration must cover every layer. The README describes camera-only positioning and mentions no lidar.
- Positions pass through a sliding window filter and a check for abnormal speed. When a robot is lost, the program predicts a blind-zone position. The serial link also reads vulnerability status and sends sentry support data.
- The program opens the first serial port it finds, not a configured one. With several serial devices connected it may open the wrong port.
- TensorRT engine files are generally tied to the GPU and TensorRT version they were built with. The README does not explain how to rebuild them or say whether source weights are included.
- The README gives no accuracy, frame rate, GPU model or match results, and no training data or training steps.
- `backup_versions/main/main_v4.py` tried an armor plate classifier to correct plate numbers. The version kept in the root folder is `main_v3.py`, which uses only the two detectors by default.
- Maps, height data, masks and calibration points are for the 2025 field. For another season, replace them, recalibrate and check the serial protocol against the current rules.
- No license is stated, so reuse terms are unclear; ask the author. The README thanks teams WMJ, Ultra, PFA and Artisans for their help.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
