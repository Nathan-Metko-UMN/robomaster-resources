# T-DT Radar 2025: LiDAR and camera radar station software (Northeastern University, China)

<!-- source: https://github.com/T-DT-Algorithm-2025/T-DT_Radar -->
<!-- section: vision/radar -->
<!-- about: ROS2 radar station code from T-DT (2025) that fuses Livox Avia LiDAR tracks with a three-network camera detector, with models, field map and a test rosbag. -->

ROS2 software for the RMUC 2025 radar station by the T-DT lab at Northeastern University (China). It locates robots with a Livox LiDAR and one camera, then merges both results with a Kalman filter. It covers the full radar station except serial communication, the camera driver and model training.

[Repository](https://github.com/T-DT-Algorithm-2025/T-DT_Radar) · C++ · TDT (Northeastern University, China) · 2025 · license: MIT · last change 2025-09-02 · **[Code tour](../code-tours/t-dt-algorithm-2025-t-dt-radar.md)**

## What you need

- LiDAR: Livox Avia
- Camera: Hikvision CH-120-10UC, single camera
- Team computer: Intel i7-12700KF CPU, 2x NVIDIA RTX A4000 GPU
- Ubuntu 24.04 with ROS2 Jazzy
- CUDA, cuDNN and TensorRT 10
- OpenCV 4.6.0
- PCL 1.14.0
- Livox_SDK version 1 (README links a port for Ubuntu 24.04: github.com/mozihe/Livox-SDK-24.04)
- Foxglove Studio for visualization

## Build and run

1. Install the listed dependencies. The README gives no build steps; a `build.sh` script sits in the top folder, so read it before running it.
2. Download the test rosbag from the Google Drive link in the README and set its path in the matching launch file under `src/tdt_vision/launch`.
3. Calibrate the camera pose: `ros2 launch tdt_vision calib_rosbag.launch.py`. Press Enter, click the five points listed in the notes, adjust each with W/A/S/D and press N to save it. Result: `config/out_matrix.yaml`.
4. Start the camera pipeline from the rosbag: `ros2 launch tdt_vision run_rosbag.launch.py`
5. Start LiDAR detection: `ros2 launch dynamic_cloud lidar.launch.py`
6. Start the map view: `ros2 run debug_map debug_map`
7. For a live LiDAR, start the Livox driver: `ros2 launch livox_ros2_driver livox_lidar_launch.py`
8. Open Foxglove Studio to view the output; the launch files already include foxglove-bridge.

## Where things are

| Path | What is there |
|---|---|
| `src/lidar/` | LiDAR module: map registration, outlier removal, clustering, dart and drone detection |
| `src/tdt_vision/` | Camera module: calibration, three-network detection, launch files; no camera driver |
| `src/fusion/` | Late fusion of LiDAR tracks and camera results |
| `src/interface/` | Custom ROS2 message definitions |
| `src/livox_driver/` | Livox LiDAR driver |
| `src/utils/` | Tools; the README lists in-process rosbag playback as a toolkit feature |
| `src/llm_decision/` | Large language model decision module, struck through in the README |
| `model/ONNX` | Network models in ONNX format |
| `config/RM2025.pcd` | 2025 field point cloud map, version with walls, used for LiDAR registration |
| `config/out_matrix.yaml` | Camera pose file written by the calibration step |
| [`build.sh`](https://github.com/T-DT-Algorithm-2025/T-DT_Radar/blob/main/build.sh) | Build script, not explained in the README |

## Good to know

- Calibration click order: own fortress bottom corner nearest your side, bottom of own outpost health bar, enemy base guide light, enemy outpost guide light, bottom-left corner of the enemy 43-degree slope barrier.
- LiDAR and camera are not calibrated to each other or matched frame by frame. Each finds positions on its own, and camera results are matched to Kalman tracks from the LiDAR. The LiDAR aligns itself to the field map with GICP.
- Detection uses three networks: YOLOv8s at 1280x1280 for robots, YOLOv8s at 192x192 for armor plates, and ResNet18 at 224x224 for number classification. Missing TensorRT models are compiled automatically from ONNX.
- Measured inference speed: 50 Hz on an RTX A4000 and 16 Hz on a 35 W RTX 3050M. The README says anything above 10 Hz is usable.
- It can run with the camera alone; the team reports up to 91% accuracy for that method under the 2023 rule with 0.6 m allowed error. The team also reports first place in average damage per round at the 2025 all-star event.
- To use it in a match you must add a camera driver that publishes `camera_image` and a serial node that forwards the final result from `Radar2Sentry`. The `match_info` topic carries live match data. Training code is not included.
- Multiple cameras or LiDARs are not supported yet: the design allows it, but the ROS2 interfaces are not adapted. Better clustering and matching, and live tuning by ROS parameters, are also on the to-do list.
- The included field map is for the 2025 field. If the field changes, expect to need a new point cloud map and to check the five calibration points.
- MIT license. Last change 2025-09-02. The technical report is at bbs.robomaster.com/article/803954; earlier versions are in T-DT-Algorithm-2024/T-DT-2024-Radar.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
