# RM2026 Radar YSU System: single-camera radar station software (Yanshan University, 2026)

<!-- source: https://github.com/YJsnz/RM2026-Radar-2026 -->
<!-- section: vision/radar -->
<!-- about: Python radar station software from Yanshan University (2026) that locates robots with one Hikrobot camera and reports to the referee system; model weights appear to be missing. -->

Python software for the radar station. It detects robots in one Hikrobot camera's image, reads their armor plate IDs, tracks them, projects them to field coordinates and sends the result to the referee system over serial. The `yolo/` folder that should hold the two model weights is not in the repository's top level, so the weights appear to be missing.

[Repository](https://github.com/YJsnz/RM2026-Radar-2026) · Python · Yanying (Yanshan University) · 2026 · license: MIT · last change 2026-11-08

## What you need

- NVIDIA GPU with CUDA 11.8 and cuDNN 9.1.0
- Hikrobot camera (or another compatible camera) with the MVS SDK, package MVS-4.6.3_x86_64_20260205.deb
- Serial device for the referee system link
- At least 5 GB of free storage
- Ubuntu 22.04 LTS, Python 3.10, ROS2 Humble (ros-base, rclpy)
- torch 2.7.1+cu118, torchvision 0.22.1+cu118
- ultralytics 8.4.21, onnxruntime-gpu 1.23.2, opencv-python 4.8.0.76
- open3d 0.19.0, filterpy 1.4.5, numpy 1.26.4, scipy 1.15.3, pandas 2.3.3
- PyQt5 5.15.11, pyserial 3.5; also seaborn and pydantic (no versions given)

## Build and run

1. Clone the repository, then run `conda create -n rm2026-radar python=3.10` and `conda activate rm2026-radar`.
2. Install PyTorch: `pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118`.
3. Install the rest: `pip install opencv-python==4.8.0.76 pyqt5 open3d filterpy seaborn ultralytics onnxruntime-gpu pydantic pyserial`.
4. Install the camera SDK: `sudo dpkg -i MVS-4.6.3_x86_64_20260205.deb` (download it separately).
5. Install ROS2: `sudo apt install -y ros-humble-ros-base ros-humble-rclpy`.
6. Supply a car detector and an armor model, and set both `weights_path` values in `config/params.yaml`. The defaults are `yolo/Car-yolov8s.pt` and `yolo/praysky_coord_noe2e_0331_576x768.onnx`.
7. For a recorded video, set `inference_video: true` and `video_source` in `config/params.yaml`. For the live camera, set `inference_video: false` and connect the camera.
8. Start with `bash start.sh`.

## Where things are

| Path | What is there |
|---|---|
| `config/params.yaml` | Main settings: video or camera input, model paths, thresholds, compute device, serial port |
| [`main.py`](https://github.com/YJsnz/RM2026-Radar-2026/blob/main/main.py) | Program entry point |
| [`main_event_loop.py`](https://github.com/YJsnz/RM2026-Radar-2026/blob/main/main_event_loop.py) | Main event loop |
| `model/armor_detector.py` | Armor plate detector |
| `tracker/CascadeMatchTracker/` | Cascade matching tracker |
| `transform/ray_renderer.py` | Ray projection code |
| `transform/solidwork2uwb.py` | Conversion from SolidWorks model coordinates to UWB coordinates |
| `driver/hik_camera/` | Hikrobot camera driver, SDK Python bindings and a mock camera (`mock_hik.py`) |
| `driver/referee/` | Referee system messages, serial link and USB device handling |
| [`interface/`](https://github.com/YJsnz/RM2026-Radar-2026/tree/main/interface) | PyQt5 display and interactive widgets |
| [`field/`](https://github.com/YJsnz/RM2026-Radar-2026/tree/main/field) | Field-related files |
| [`start.sh`](https://github.com/YJsnz/RM2026-Radar-2026/blob/main/start.sh) | Launch script |

## Good to know

- Model weights: the README loads both models from a `yolo/` folder, but the top level has no such folder (only `yolov8/`) and no download link is given. Expect to train or obtain your own models.
- Detection has two stages: YOLOv8s finds cars in the full image at 1280x1280 (confidence 0.5, up to 10 cars), then a YOLO pose ONNX model runs on each car crop at 576x768 (confidence 0.25).
- The armor model outputs a box, four corner points, small or large plate, color and target type. Results map to 12 IDs: B1 to B5, B7, R1 to R5 and R7. A replacement model must match this output format.
- Tracking combines cascade matching with a Kalman filter. Config files for BoT-SORT and ByteTrack are also present.
- Field position comes from camera intrinsics and extrinsics plus ray projection. The README gives no calibration procedure, which you need for your own camera and mounting position.
- No frame rate, position error or match results are reported. For low frame rate, the README suggests a smaller model input size or a stronger GPU.
- The README warns of Qt conflicts: the system uses the system-installed Qt 5.15.3, so avoid mixing in other Qt libraries.
- The README asks for ROS2 Humble but does not explain what it is used for.
- MIT license. The repository was created and last changed on the same day, 2026-11-08, so it shows no public development history.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
