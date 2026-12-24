# HORIZON LiDAR-2026: radar station code with LiDAR and two cameras (NCST, RM2026)

<!-- source: https://github.com/Y-SHEN-Y/ROBOMASTER-HORIZON-LiDAR-2026 -->
<!-- section: vision/radar -->
<!-- about: RM2026 radar station code from team HORIZON that fuses an LSLidar CH128X1 with two Hikvision cameras to locate robots and report them over the referee system. -->

Radar station software that locates robots on the field and reports their positions through the referee system. Built by team HORIZON (North China University of Science and Technology) for the 2026 season on top of HUST's Hust_Radar_2025. The README says it was used in matches.

[Repository](https://github.com/Y-SHEN-Y/ROBOMASTER-HORIZON-LiDAR-2026) · Python · Horizon (North China University of Science and Technology) · 2026 · license: GPL-3.0 · last change 2026-07-16

## What you need

- LiDAR: LSLidar CH128X1 with its ROS driver publishing `/cloudpoints`
- Cameras: two Hikvision MV-CS industrial cameras, 1440x1080, USB3.0 or GigE
- USB-to-TTL serial adapter to the referee system (`ttyUSB0`, 115200 bps)
- Team's computer: laptop with Ryzen 9 7845HX and RTX 5060 Laptop GPU (8 GB)
- Ubuntu 20.04, ROS Noetic, Python 3.8+ (conda recommended)
- C++14, CMake 3.0.2 or newer, PCL 1.10+, Eigen3
- Hikvision MVS and its Python SDK; Livox-SDK is also listed
- Python: torch, ultralytics, timm, efficientnet_pytorch, opencv-python, cupy, open3d
- Python: scipy, numpy, rospy, pyserial, ruamel.yaml, shapely

## Build and run

1. Clone the repository and install the Python packages listed in the README with `pip install`. Install ROS Noetic, the Hikvision SDK and the LiDAR driver separately.
2. Build the C++ node: in `2026_pclmatcher_ws/` run `catkin_make`, then `source devel/setup.bash`.
3. Download the car and armor plate model weights from the 2026.04.24 release of `BreCaspian/ROBOMASTER-HORIZON-LiDAR-2025` and set their paths in `detector_config.yaml`.
4. Set team color and mode in `main_config.yaml`, camera intrinsics, extrinsics and exposure in `bin_cam_config.yaml`, and thresholds and HSV ranges in `detector_config.yaml`.
5. Edit `start_ros.sh`: LiDAR workspace and launch file (line 17), map rosbag name and duration (line 23), conda environment (lines 32 and 47), match rosbag name and duration (line 63).
6. Use the same rosbag name in `map_maker.py` as on line 23 of `start_ros.sh`.
7. Plug in the USB-to-TTL adapter, then run `bash start_ros.sh`. It opens several terminals.
8. Manual start, one terminal each: `roscore`; your LiDAR driver launch file; `roslaunch pclmatcher pclmatcher.launch` after sourcing the workspace; `python 26_main.py` in the conda environment.

## Where things are

| Path | What is there |
|---|---|
| [`26_main.py`](https://github.com/Y-SHEN-Y/ROBOMASTER-HORIZON-LiDAR-2026/blob/main/26_main.py) | Main loop: fusion of detections with point clouds, plus communication |
| [`start_ros.sh`](https://github.com/Y-SHEN-Y/ROBOMASTER-HORIZON-LiDAR-2026/blob/main/start_ros.sh) | One-command start script; must be edited before first use |
| [`2026_pclmatcher_ws/`](https://github.com/Y-SHEN-Y/ROBOMASTER-HORIZON-LiDAR-2026/tree/main/2026_pclmatcher_ws) | ROS workspace with the C++ point cloud node: ICP, background subtraction, clustering |
| [`Lidar/`](https://github.com/Y-SHEN-Y/ROBOMASTER-HORIZON-LiDAR-2026/tree/main/Lidar) | `Lidar_26.py` receives the C++ node output; `Converter_26.py` projects LiDAR points into the camera image |
| [`detect/`](https://github.com/Y-SHEN-Y/ROBOMASTER-HORIZON-LiDAR-2026/tree/main/detect) | `Detector.py` (two-stage YOLO, ByteTrack), `Capture.py` (Hikvision cameras), `Video.py` (offline video and rosbag playback) |
| [`fusion/`](https://github.com/Y-SHEN-Y/ROBOMASTER-HORIZON-LiDAR-2026/tree/main/fusion) | `multi_camera_fusion.py`: removes duplicate targets seen by both cameras |
| [`communication/`](https://github.com/Y-SHEN-Y/ROBOMASTER-HORIZON-LiDAR-2026/tree/main/communication) | `Messager.py` (decisions and sending), `Receiver.py` (referee data), `Sender.py` (serial output) |
| [`configs/`](https://github.com/Y-SHEN-Y/ROBOMASTER-HORIZON-LiDAR-2026/tree/main/configs) | Camera, detection and field settings |
| [`map_maker.py`](https://github.com/Y-SHEN-Y/ROBOMASTER-HORIZON-LiDAR-2026/blob/main/map_maker.py) | Turns a recorded rosbag into a PCD map of the field |
| [`Car/`](https://github.com/Y-SHEN-Y/ROBOMASTER-HORIZON-LiDAR-2026/tree/main/Car) | Vehicle state tracking |
| [`stereo_camera/`](https://github.com/Y-SHEN-Y/ROBOMASTER-HORIZON-LiDAR-2026/tree/main/stereo_camera) | Wrapper for the two-camera SDK |
| [`docs/`](https://github.com/Y-SHEN-Y/ROBOMASTER-HORIZON-LiDAR-2026/tree/main/docs) | Documentation folder; contents not described in the README |

## Good to know

- Detection: YOLOv8s finds cars, ByteTrack follows them, YOLOv8n classifies the armor plate, and HSV pixel counts decide red or blue. Weighted voting per track reduces wrong labels. Output is 12 classes: B1 to B5, B7, R1 to R5, R7.
- Point clouds: 5 frames are accumulated and aligned to a field map by ICP. Points within 0.02 m of the map are removed, and the rest are clustered with a 0.5 m search radius. Drones are found by a height and position box.
- Quick start: record about 2 s of LiDAR data after placing the radar and build the background map from it. ICP then aligns the scene to itself, so no manual point picking is needed. Accuracy depends on the measured LiDAR pose and careful placement.
- Far targets cluster poorly, so points more than 14 m from the LiDAR skip background subtraction and are matched directly to camera boxes. Positions can jump back and forth when points are very sparse.
- When a target is lost, a constant-velocity Kalman filter predicts its position for up to 9 missed frames. After that the track resets, and the last position stays on the minimap.
- Referee link: sends enemy positions, sends the sentry enemy counts for high ground and half field, and triggers double vulnerability. Reads match time, robot health, mark status, radar status and dart target status.
- To adapt it: redo camera calibration and the initial transform (roll 11 degrees, height 3.86 m), then retune filter ranges and drone boxes. The README warns that other parameters are hardcoded.
- Gaps: no accuracy or frame rate figures, no pinned Python versions, and no calibration guide in the README. `weights/` is in the README tree but not in the repository. The README's `cd` path also differs from the cloned folder name.
- License is GPL-3.0. The repository was created and last changed on 2026-07-16, so it shows no later maintenance. The HUST 2025 radar project it derives from is `HUSTLYRM/Hust_Radar_2025`.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
