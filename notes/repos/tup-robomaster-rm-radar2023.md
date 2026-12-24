# RM_Radar2023: LiDAR and camera radar station program, T-UP, season 2023

<!-- source: https://github.com/tup-robomaster/RM_Radar2023 -->
<!-- section: vision/radar -->
<!-- about: T-UP's 2023 C++ radar station program that locates robots with a Livox Mid-70 LiDAR, one MindVision camera and two-stage YOLOv5 on TensorRT; end of life since the 2024 season. -->

C++ radar station program by T-UP (Shenyang Aerospace University). It fuses one Livox Mid-70 LiDAR with one industrial camera to give field coordinates of robots. V1.2 was the match-ready release; the current V1.5 is labeled experimental and has a known-issue list. End of life: not adapted to season 2024 or later.

[Repository](https://github.com/tup-robomaster/RM_Radar2023) · C++ · TUP (Shenyang Aerospace University) · 2023 · license: GPL-3.0 · last change 2024-05-21

## What you need

- Livox Mid-70 LiDAR with the Livox ROS driver (included)
- MindVision MV-SUA630C-T industrial camera and MindVision driver
- USB-to-TTL adapter for serial communication
- Ubuntu 20.04, ROS Noetic, GCC 9.3.0 (minimum) or 9.4.0
- CUDA 11.6, cuDNN 8.6.0, TensorRT 8.5.1.7 (minimum); CUDA 11.8, cuDNN 8.9.0, TensorRT 8.5.2.2 (best)
- OpenCV 4.6.0, PCL 1.10.0 (comes with ROS), Eigen3, spdlog; fmt, MKL and matplotlibcpp optional
- Minimum computer: Core i5-1250P, 16 GB RAM, RTX 3060 Laptop GPU with 6 GB
- Tested computer: Ryzen 7 5800H, 32 GB RAM, RTX 3070 Laptop GPU
- YOLOv5 v6.0 models for cars and armor plates, exported as dynamic ONNX

## Build and run

1. Clone with `--recursive` to get the submodules, and download the resource files from the GitHub releases.
2. In `src/CMakeLists.txt` line 20, set `CUDA_GEN_CODE` for your GPU, for example `compute_86`/`sm_86` for an RTX 3060 or 3070. Without MKL, comment out its lines in `src/radar2023/CMakeLists.txt` and `public.h`.
3. Put the ONNX models in `models` and the calibration file in `params`, using the format of `camera0.SJTU.yaml`. Set paths and parameters in `default.yaml` and `config.h`.
4. Build in the repository root: `source /opt/ros/noetic/setup.sh`, `source ~/intel/oneapi/setvars.sh` (MKL only), then `catkin_make`.
5. Run `source devel/setup.bash`, then start the LiDAR: `roslaunch livox_ros_driver livox_lidar.launch bd_list:="XXX"`. The driver README explains the `XXX` value.
6. Start the program: `roslaunch radar2023 radar2023.launch`. The first run converts both ONNX models to TensorRT engines, at 1 to 10 minutes each.
7. In the camera preview, press `t` to adjust exposure and gain. Then mark the four calibration points: `z` undoes a point, any other key confirms it. The points are configured in `params/MapMappingPoints`.
8. To work without a LiDAR, set `pcd_path` in the launch file and run `roslaunch radar2023 radar2023_with_OfflinePointCloudPub.launch`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/tup-robomaster/RM_Radar2023/blob/main/README.md) | Setup, launch commands, Q&A, known issues and change log (Chinese) |
| [`src/CMakeLists.txt`](https://github.com/tup-robomaster/RM_Radar2023/blob/main/src/CMakeLists.txt) | Top-level build file; GPU architecture setting on line 20 |
| [`src/radar2023/RadarClass/Radar/README.md`](https://github.com/tup-robomaster/RM_Radar2023/blob/main/src/radar2023/RadarClass/Radar/README.md) | Notes on the main thread and thread management |
| [`src/radar2023/RadarClass/Detectors/README.md`](https://github.com/tup-robomaster/RM_Radar2023/blob/main/src/radar2023/RadarClass/Detectors/README.md) | Notes on the car and armor plate detectors |
| [`src/radar2023/RadarClass/Location/README.md`](https://github.com/tup-robomaster/RM_Radar2023/blob/main/src/radar2023/RadarClass/Location/README.md) | Notes on coordinate frame handling |
| [`src/radar2023/RadarClass/Camera/README.md`](https://github.com/tup-robomaster/RM_Radar2023/blob/main/src/radar2023/RadarClass/Camera/README.md) | Notes on the camera and recording module |
| [`src/radar2023/RadarClass/UART/`](https://github.com/tup-robomaster/RM_Radar2023/tree/main/src/radar2023/RadarClass/UART) | Referee system communication, per the README's older layout list |
| [`src/radar2023/CMakeLists.txt`](https://github.com/tup-robomaster/RM_Radar2023/blob/main/src/radar2023/CMakeLists.txt) | Package build file with the optional MKL lines |
| [`src/ThirdParty/livox_camera_lidar_calibration/`](https://github.com/tup-robomaster/RM_Radar2023/tree/main/src/ThirdParty/livox_camera_lidar_calibration) | Livox tool for camera intrinsics and camera-to-LiDAR extrinsics; has an English README |
| [`src/ThirdParty/livox_ros_driver/`](https://github.com/tup-robomaster/RM_Radar2023/tree/main/src/ThirdParty/livox_ros_driver) | Livox ROS driver and SDK; has an English README |

## Good to know

- Detection uses two neural networks in sequence, one for cars and one for armor plates. This loads the GPU heavily and the CPU lightly. The program uses about 5 GB of video memory, so close other GPU programs on a 6 GB card.
- You must supply your own camera intrinsics, distortion values and camera-to-LiDAR extrinsics. The repository has no test video. The supplied `pcds.txt` point cloud comes from Shanghai Jiao Tong University and only matches that team's video.
- Armor plate classes are B1 to B5, B7, R1 to R5 and R7. To use your own YOLOv5 model, export dynamic ONNX with one input and one output, then change `_ids` in `MapMapping.h` and the `ids` filter in `Radar.h`.
- Two experimental options are commented out in `config.h`; enable them and rebuild. Depth-map background segmentation is CPU only and less accurate. DeepSort tracking helps when armor plates are lost for long but costs much compute. Neither is guaranteed.
- Known problems: drawn results flicker with a live camera, probably from a camera driver class bug. After an abnormal exit, video memory stays in use until the terminal is closed.
- If memory use keeps growing, the image queue is filling faster than the main thread empties it. Lower `FRAME_DEPTH` in `config.h`.
- If the engines build but nothing is detected, check `CUDA_GEN_CODE`. If the program quits while reading the yaml file, try another OpenCV version or rebuild OpenCV.
- The README gives no accuracy, range or frame rate figures. It links a Bilibili video of recognition in a match.
- License is GPL-3.0: distributed programs that include this code must also be released under GPL-3.0 with source.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
