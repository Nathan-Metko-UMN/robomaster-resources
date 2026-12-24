# T-DT 2024 radar station: LiDAR and camera late fusion, Northeastern University (China)

<!-- source: https://github.com/T-DT-Algorithm-2024/T-DT-2024-Radar -->
<!-- section: vision/radar -->
<!-- about: ROS 2 radar station code from T-DT (2024) that fuses Livox Avia LiDAR and camera detections without joint calibration, with ONNX models and a field map. -->

ROS 2 code for the 2024 University Championship (RMUC) radar station of team T-DT. It locates robots with a Livox LiDAR and one camera and fuses the two results without joint calibration. It covers the full radar station except serial communication, camera driver and model training.

[Repository](https://github.com/T-DT-Algorithm-2024/T-DT-2024-Radar) · C++ · TDT (Northeastern University, China) · 2024 · license: MIT · last change 2024-11-12

## What you need

- LiDAR: Livox Avia
- Camera: Hikvision CH-120-10UC (monocular)
- Team's computer: Intel i7-12700KF with 2x RTX A4000
- Ubuntu 22.04 with ROS 2 Humble (a Jazzy branch supports Ubuntu 24.04)
- CUDA, cuDNN and TensorRT 8 or newer (TensorRT 10 API supported since v1.1)
- OpenCV 4.5.4
- PCL 1.12.1
- Livox_SDK (version 1)
- foxglove-studio for visualization

## Build and run

1. Install the dependencies. If you use g++-12 with clang or clangd, also run `sudo apt-get install libstdc++12-dev`.
2. Build single packages with `colcon build --packages-select <package>`, or use the VS Code tasks (Ctrl+Shift+B).
3. For a recorded test, set the rosbag path in the launch file under the `tdt_vision` launch folder, then run `ros2 launch tdt_vision run_rosbag.launch.py`.
4. Calibrate the camera pose: the README gives `ros2 run tdt_vision calib_rosbag.launch.py`, but launch files normally need `ros2 launch`. Press Enter to begin.
5. Click 5 points in order: R0/B0 upper left, R0/B0 upper right, top of own outpost health bar (full health), enemy base guide light, enemy outpost guide light. Adjust each with W/A/S/D and save with N.
6. Start LiDAR detection: `ros2 launch dynamic_cloud lidar.launch.py`. For a live LiDAR, also start the driver: `ros2 launch livox_ros2_driver livox_lidar_launch.py`.
7. Start the map display: `ros2 run debug_map debug_map`.
8. Open foxglove-studio to view the topics; the launch files already start foxglove-bridge.

## Where things are

| Path | What is there |
|---|---|
| `src/lidar/` | LiDAR module: GICP registration, KdTree outlier detection, Euclidean clustering, dart and drone detection |
| `src/tdt_vision/` | Camera module: detection, calibration and position solving; no camera driver |
| `src/fusion/` | Late fusion of LiDAR and camera results |
| `src/interface/` | Custom ROS 2 message definitions |
| `src/livox_driver/` | Livox LiDAR driver |
| `src/utils/` | Utility packages |
| `src/llm_decision/` | Large language model decision module, struck through in the README |
| `model/ONNX` | The three network models in ONNX format |
| `config/RM2024.pcd` | Point cloud map of the RM2024 field, version with walls |
| `config/out_matrix.yaml` | Where calibration saves the camera extrinsics |
| [`.vscode/`](https://github.com/T-DT-Algorithm-2024/T-DT-2024-Radar/tree/main/.vscode) | Build tasks and gdbserver or lldb-server debug configurations |

## Good to know

- You must supply a camera driver that publishes `camera_image` and a serial node that sends the final `Radar2Sentry` topic. Training code is also not included.
- Fusion: a Kalman filter tracks LiDAR targets, and camera detections are matched to those tracks. The sensors need no joint calibration or frame-by-frame matching.
- Three networks run in sequence: YOLOv5s at 1280x1280 finds robots, YOLOv5s at 192x192 finds armor plates, and ResNet18 at 224x224 classifies the number.
- Reported inference rate: 50 Hz on an RTX A4000 and 16 Hz on a 35 W RTX 3050M. The authors say anything above 10 Hz is usable.
- It can run with the camera only. The team reports up to 91% accuracy for that method under the RM2023 0.6 m error rule.
- The LiDAR registers itself to the field map, which the team says saves 3 minutes of setup. The supplied map is for the 2024 field, so another field needs a new point cloud map.
- If no compiled TensorRT model is found, the program converts the ONNX models automatically.
- Listed as unfinished: ROS 2 interfaces for multiple cameras or LiDARs, better clustering, and live tuning through ROS parameters.
- MIT license. The technical report is on the RoboMaster forum (https://bbs.robomaster.com/wiki/260375/27115) and the test rosbag is on Baidu Netdisk, linked in the README. Last change: November 2024.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
