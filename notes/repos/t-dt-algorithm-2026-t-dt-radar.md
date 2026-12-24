# T-DT Radar: LiDAR, camera and radio fusion for the radar station (T-DT, RM2026)

<!-- source: https://github.com/T-DT-Algorithm-2026/T-DT_Radar -->
<!-- section: vision/radar -->
<!-- about: T-DT's RM2026 radar station code in ROS 2: late fusion of a Livox Avia and one camera, optional radio positions and an anti-drone module; no camera driver, serial or training code. -->

ROS 2 software for the RMUC 2026 radar station by T-DT, Northeastern University (Shenyang). It locates robots with a LiDAR and one camera, can switch to radio positions, and has an anti-drone lock module. Camera driver, serial link and model training are not included.

[Repository](https://github.com/T-DT-Algorithm-2026/T-DT_Radar) · C++ · TDT (Northeastern University, China) · 2026 · license: MIT · last change 2026-09-13 · **[Code tour](../code-tours/t-dt-algorithm-2026-t-dt-radar.md)**

## What you need

- LiDAR: Livox Avia, with Livox SDK (1)
- Camera: Hikvision CH-120-10UC (one, monocular)
- Team computer: Intel i7-12700KF, 2x NVIDIA RTX A4000
- Radio (optional): MicroPhase ANTSDR software-defined radio
- Ubuntu 26.04 with ROS 2 Lyrical
- CUDA 13.3 and TensorRT 11.1.0
- OpenCV 4.10.0
- PCL 1.15.1

## Build and run

1. Install the listed dependencies. The README names versions but gives no install steps.
2. Build single packages with `colcon build --packages-select <package>`. A `build.sh` is in the root, but the README does not explain it.
3. To test without a camera, download the sample rosbag from the Baidu Netdisk link in the README and set its path in the matching launch file in `tdt_vision/launch`.
4. Start the camera pipeline from the rosbag: `ros2 launch tdt_vision run_rosbag.launch.py`
5. With a real LiDAR, start its driver: `ros2 launch livox_ros2_driver livox_lidar_launch.py`. Then start detection: `ros2 launch dynamic_cloud lidar.launch.py`
6. Start the map display: `ros2 run debug_map debug_map`. The launch files also start foxglove-bridge, so Foxglove Studio can connect.
7. Calibrate the camera: the README gives `ros2 run tdt_vision calib_rosbag.launch.py`. As this is a launch file, `ros2 launch` is probably meant. Press Enter to begin.
8. Click 5 points in order: lowest point of the fortress, bottom of own outpost health bar, enemy outpost guide light, enemy ramp barrier, enemy high-ground corner. Adjust with WASD, save each with N. Output: `config/out_matrix.yaml`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/T-DT-Algorithm-2026/T-DT_Radar/blob/main/README.md) | Overview, dependencies, ROS 2 topic tables, test commands (Chinese) |
| `src/lidar/` | LiDAR module: map registration, outlier detection, clustering, dart and drone detection |
| `src/tdt_vision/` | Camera module: detection networks, five-point calibration, perspective transform; no camera driver |
| `src/fusion/` | Late fusion of LiDAR tracks and camera results |
| `src/lock/README.md` | Design, interfaces and debugging of the anti-drone module `tdt_lock` (lock-on and gimbal control) |
| `src/interface/` | Custom ROS 2 message definitions |
| `src/livox_driver/` | Livox LiDAR driver |
| `src/utils/` | Tools; the README lists in-process rosbag playback |
| `model/ONNX` | ONNX network files, converted to TensorRT automatically if no compiled model is found |
| `config/RM2026.pcd` | Point cloud map of the RM2026 field (version with walls) |
| [`build.sh`](https://github.com/T-DT-Algorithm-2026/T-DT_Radar/blob/main/build.sh) | Build script, not described in the README |

## Good to know

- LiDAR and camera are fused late: a Kalman filter tracks LiDAR targets and camera results are matched to the tracks. No joint calibration or frame matching between the two sensors is needed.
- Three networks run in sequence: YOLOv5s at 1280x1280 finds robots, YOLOv5s at 192x192 finds armor plates, ResNet18 at 224x224 classifies the number.
- Reported inference rate: 50 Hz on an RTX A4000, 16 Hz on a 35 W RTX 3050M. The team says anything above 10 Hz works because of time synchronization.
- It can run without radio (LiDAR plus camera) or with the camera only. The team reports up to 91% accuracy for camera only under the RM2023 0.6 m error rule.
- LiDAR registration to the field map is automatic (GICP), which the team says saves 3 minutes of setup. The supplied map, `config/RM2026.pcd`, is for the RM2026 field only.
- You must supply a camera driver that publishes `camera_image` (sensor_msgs Image) and a serial node that takes the final result from the topic `Radar2Sentry`. The README says to watch the QoS settings.
- Radio decoding is in a separate repository, T-DT-Algorithm-2026/RM_sdr. This project reads radio positions from the topic `robot_position`.
- Open items in the README: no ROS 2 interfaces for multiple cameras or LiDARs, clustering needs improvement, no live tuning through ROS parameters.
- The team reports a 2026 all-star radar, ranked first in average vulnerability time, decode count and counter-drone time. MIT license. The README links the 2024 and 2025 radar technical reports, but no 2026 report.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
