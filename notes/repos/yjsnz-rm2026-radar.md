# RM2026-Radar: radar station software, Yanshan University (YSU), season 2026

<!-- source: https://github.com/YJsnz/RM2026-Radar -->
<!-- section: vision/radar -->
<!-- about: Yanshan University's 2026 radar station software in Python: YOLOv8 robot and armor plate detection, tracking, field positioning and a referee system serial link. -->

Python software for the RoboMaster radar station by Yanshan University. It detects robots in a camera image, reads their armor plate numbers, tracks them, projects positions onto the field and reports them to the referee system over serial. It runs live or on recorded video. The README gives no accuracy or match results.

[Repository](https://github.com/YJsnz/RM2026-Radar) · Python · Yanying (Yanshan University) · 2026 · license: MIT · last change 2026-03-21

## What you need

- NVIDIA GPU with CUDA 11.8 and cuDNN 9.1.0
- Hikvision camera (or a compatible one) with the MVS SDK, 4.6.3 named in the README
- Serial device for the referee system link
- Ubuntu 22.04 LTS, at least 5 GB of storage
- ROS 2 Humble (`ros-humble-ros-base`, `ros-humble-rclpy`)
- Python 3.10 in a conda environment
- torch 2.7.1+cu118, torchvision 0.22.1+cu118, onnxruntime-gpu 1.23.2, ultralytics 8.4.21
- opencv-python 4.8.0.76, open3d 0.19.0, PyQt5 5.15.11, numpy 1.26.4
- filterpy 1.4.5, pyserial 3.5, scipy 1.15.3, pandas 2.3.3

## Build and run

1. Clone the repository, then create the environment: `conda create -n rm2026-radar python=3.10` and `conda activate rm2026-radar`.
2. Install PyTorch: `pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118`.
3. Install the rest: `pip install opencv-python==4.8.0.76 pyqt5 open3d filterpy seaborn ultralytics onnxruntime-gpu pydantic pyserial`.
4. Install the Hikvision SDK: `sudo dpkg -i MVS-4.6.3_x86_64_20260205.deb` (download the package first).
5. Install ROS 2: `sudo apt install -y ros-humble-ros-base ros-humble-rclpy`.
6. For a recorded video, edit `config/params.yaml`: set `inference_video: true` and point `video_source` at the file.
7. For the live camera, connect it and set `inference_video: false` in `config/params.yaml`. Check the serial settings in the same file.
8. With the conda environment active, start with `bash start.sh`.

## Where things are

| Path | What is there |
|---|---|
| `config/params.yaml` | Main settings: video or camera input, detector sizes and thresholds, serial settings |
| config/ (other files) | `device.yaml` (devices), `botsort.yaml` and `bytetrack.yaml` (trackers), `guess_pts.yaml` (point prediction) |
| [`start.sh`](https://github.com/YJsnz/RM2026-Radar/blob/main/start.sh) | Start script |
| `main.py, main_event_loop.py` | Main entry point and main event loop |
| [`model/`](https://github.com/YJsnz/RM2026-Radar/tree/main/model) | Detectors and classifiers, including `armor_detector.py` and `armor_light_classifier.py`; YOLOv5, YOLOv8 and YOLOv12 code |
| `tracker/CascadeMatchTracker/` | Cascade matching tracker |
| [`transform/`](https://github.com/YJsnz/RM2026-Radar/tree/main/transform) | Ray rendering (`ray_renderer.py`) and SolidWorks to UWB coordinate conversion (`solidwork2uwb.py`) |
| `driver/hik_camera/` | Hikvision camera driver, plus a simulated camera in `mock_hik.py` |
| `driver/referee/` | Referee system messages, serial link and USB device handling |
| [`interface/`](https://github.com/YJsnz/RM2026-Radar/tree/main/interface) | Main user interface (`core.py`) and interactive display component |
| [`field/`](https://github.com/YJsnz/RM2026-Radar/tree/main/field) | Field-related files |
| [`demo/`](https://github.com/YJsnz/RM2026-Radar/tree/main/demo) | Demo data |

## Good to know

- Detection has three YOLOv8 ONNX stages: robots at 1280x1280, armor plates at 192x192, then plate number classification at 64x64.
- Default limits in `config/params.yaml`: 10 robots per frame at confidence 0.5, and 1 armor plate at confidence 0.25.
- Pixels become field positions by ray projection using the camera's intrinsic and extrinsic parameters, then are converted to UWB coordinates. A Kalman filter predicts target positions.
- The README does not explain how to calibrate the camera or mark field keypoints. A top-level folder named `new_filed_keypoint/` may relate to this, but it is not described.
- The README tells users to check that the model files are in place, but does not say whether they are included, where to get them or how to train them.
- No frame rate, position error or detection accuracy is given. For low frame rates, the README suggests a smaller model input or a stronger GPU.
- The README warns about Qt conflicts: the program uses the system Qt libraries, version 5.15.3.
- ROS 2 is a listed requirement, but the README does not describe any nodes, topics or launch files.
- MIT license. The listing shows creation on 2026-03-13 and the last change on 2026-03-21.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
