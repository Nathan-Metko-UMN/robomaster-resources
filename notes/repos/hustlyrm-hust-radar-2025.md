# Hust_Radar_2025: LangYa (HUST) radar station code, season 2025

<!-- source: https://github.com/HUSTLYRM/Hust_Radar_2025 -->
<!-- section: vision/radar -->
<!-- about: HUST LangYa's 2025 Python radar station: YOLOv8 robot detection, single-camera or camera-plus-LiDAR positioning, and data links to the sentry, hero and infantry. -->

Python radar station software by the LangYa vision group (Huazhong University of Science and Technology). It detects and locates robots on the field with one camera, or camera plus LiDAR, and sends positions and decisions to its own sentry, hero and infantry.

[Repository](https://github.com/HUSTLYRM/Hust_Radar_2025) · Python · LANGYA (Huazhong University of Science and Technology) · 2025 · license: not stated · last change 2025-08-01

## What you need

- Camera: Hikvision MV-CU120-10UC, 4024x3036 at 29.2 fps
- Lens: Hikvision 8 mm MVL-HF0824M-10MP
- LiDAR (optional): Livox Mid-70; not fielded in 2025
- Computer used: Intel i7-14700KF, NVIDIA RTX 4090 D
- USB-to-TTL serial adapter, required even for the video demo
- ROS Noetic, Livox-SDK, livox-ros-driver
- Hikvision MVS and MVS SDK
- Python: torch, ultralytics, timm, efficientnet_pytorch, cupy, open3d
- Python: opencv-python, scipy, pyserial, rospy

## Build and run

1. Install the listed software. Detailed setup steps are in an external Tencent Docs page linked from the README.
2. Video demo: download `video.avi` and `rosbag.avi` from the Baidu Netdisk link in the README (password HUST), rename the second to `rosbag.bag`, and put both in a `data` folder.
3. Plug in a USB-to-TTL adapter. Set `mode = "video"` at line 18 of `25main_without_lidar.py` and `video_path` at line 22 of `main.py`. The README then runs `python main.py`.
4. Detection only: set `mode = "video"` (line 12) and `video_path` (line 16) in `detect_thread_test.py`, then run `python detect_thread_test.py`.
5. Live camera: set camera id, width, height and gain in `configs/bin_cam_config.yaml`, team color in `configs/main_config.yaml`, and image size and calibration in `configs/converter_config.yaml`.
6. Single camera, the mode the authors recommend: `python 25main_without_lidar.py`.
7. Joint calibration with LiDAR: set `lidar_topic_name` in `configs/main_config.yaml` and `mode = "camera"` in `main.py`, run `roslaunch livox_ros_driver livox_lidar_rviz.launch`, then `python main.py`.
8. Late fusion with LiDAR: run `catkin_make` in `pclmatcher` (add `-DPYTHON_EXECUTABLE=<path>` for conda), then `./start_ros.sh`, then `python 25_main.py`.

## Where things are

| Path | What is there |
|---|---|
| [`25main_without_lidar.py`](https://github.com/HUSTLYRM/Hust_Radar_2025/blob/main/25main_without_lidar.py) | Main program for single-camera mode; start here |
| [`25_main.py`](https://github.com/HUSTLYRM/Hust_Radar_2025/blob/main/25_main.py) | Main program for camera plus LiDAR late fusion |
| [`main.py`](https://github.com/HUSTLYRM/Hust_Radar_2025/blob/main/main.py) | Main program for the joint-calibration mode; also named in the video demo |
| [`configs/`](https://github.com/HUSTLYRM/Hust_Radar_2025/tree/main/configs) | YAML files for camera, calibration, detector, ByteTrack and main settings |
| [`detect/`](https://github.com/HUSTLYRM/Hust_Radar_2025/tree/main/detect) | Camera and video capture, and the two-stage detector |
| [`Lidar/`](https://github.com/HUSTLYRM/Hust_Radar_2025/tree/main/Lidar) | LiDAR input, point cloud structure, coordinate conversion; README also places the single-camera locator here |
| [`PointTracker/`](https://github.com/HUSTLYRM/Hust_Radar_2025/tree/main/PointTracker) | Sensor fusion |
| [`pclmatcher/`](https://github.com/HUSTLYRM/Hust_Radar_2025/tree/main/pclmatcher) | ROS/C++ point cloud registration, based on South China Agricultural University's work |
| [`communication/`](https://github.com/HUSTLYRM/Hust_Radar_2025/tree/main/communication) | Serial sender and receiver, plus the topology-map predictor |
| [`Car/`](https://github.com/HUSTLYRM/Hust_Radar_2025/tree/main/Car) | Data structures for robot information |
| [`RMUC2025.pcd`](https://github.com/HUSTLYRM/Hust_Radar_2025/blob/main/RMUC2025.pcd) | Point cloud file, by its name the RMUC 2025 field map |
| [`detect_thread_test.py`](https://github.com/HUSTLYRM/Hust_Radar_2025/blob/main/detect_thread_test.py) | Detection-only test on video or camera |

## Good to know

- Detection has two stages: YOLOv8 with ByteTrack finds and tracks whole robots in the 4K image, then a second YOLOv8 network classifies each crop.
- Reported speed on the RTX 4090 D machine: main thread about 70 Hz, detection thread about 30 Hz (limited by the camera), detection alone about 200 Hz. No position accuracy is given.
- Single-camera positioning picks a point in each robot's box, finds its field zone, and applies a perspective transform for that zone's height (six heights marked). Joint calibration instead clusters the LiDAR points that project into the box.
- Late fusion subtracts the field map from the LiDAR cloud, clusters and Kalman-tracks what moves, then matches it to camera results with the Hungarian algorithm using color, ID and distance.
- Sent to teammates: enemy positions, nearest enemy's bearing, topology-map navigation targets and an order to intercept the enemy hero (sentry); lob shot pitch and enemy distance warnings (hero); double-damage count (infantry operator's screen).
- The double-damage request is triggered by the drone operator by choosing the random dart target; the 2025 code uses only this manual method.
- The README tree lists `weights/` and a modified `ultralytics/` package, but neither is in the top-level file list. Model weights may have to be trained or requested; the README does not say.
- The video demo steps are inconsistent: they edit `25main_without_lidar.py` but run `main.py` under a 2024 folder path. The no-hardware demo supports single camera only.
- No license is stated, so ask the authors about reuse terms. Python package versions are not given, and multi-camera support is listed as future work.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
