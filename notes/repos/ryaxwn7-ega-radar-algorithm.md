# EGA_Radar_Algorithm: camera and LiDAR radar station code, team EGA, RM2026

<!-- source: https://github.com/Ryaxwn7/EGA_Radar_Algorithm -->
<!-- section: vision/radar -->
<!-- about: EGA's 2026 radar station code: fuses a Hikvision camera and Livox HAP LiDAR to locate robots, with models, RMUC 2026 maps and 9.9 min of replay data. -->

Locates robots on the field for the radar station by fusing one camera with a Livox HAP LiDAR. Team EGA (Fudan University) released its 2026 competition code with models, field maps, configs and replay data. Radio signal decoding and laser gimbal auto-aim are left out.

[Repository](https://github.com/Ryaxwn7/EGA_Radar_Algorithm) · Python · EGA (Fudan University) · 2026 · license: MIT · last change 2026-08-27 · **[Code tour](../code-tours/ryaxwn7-ega-radar-algorithm.md)**

## What you need

- Ubuntu 22.04 with ROS 2 Humble
- Python 3.10 and the packages in `requirements.txt`
- CUDA and TensorRT (versions not given in the README)
- Livox HAP LiDAR
- Hikvision MV-CS120-10UC camera with 6 mm wide-angle lens
- Hikvision MVS camera SDK, vendor runtime installed separately
- `livox_ros_driver2` built in its own workspace
- PCL, `ndt_omp`, `pcl_conversions` and other `package.xml` dependencies
- Team's computer: laptop with RTX 5090 and Intel Core Ultra 9 275HX

## Build and run

1. Build `livox_ros_driver2` in a `livox_ws/` folder next to this repository, or set `export LIVOX_WS_DIR=/path/to/livox_ws`.
2. From the repository root, run `source /opt/ros/humble/setup.bash` and `source ../livox_ws/install/setup.bash`, then `cd Lidar_ws`, `./build.sh` and `cd ..`.
3. Download the replay data from https://pan.quark.cn/s/e95318734e1a (code Z2s1) and unpack both data folders into `recordings/`.
4. Check that camera and LiDAR times overlap: `./run_replay_test.sh Main_ws/config/test.yaml --preflight-only`.
5. Replay the 7 s sample with `./run_replay_test.sh Main_ws/config/test.yaml`. Use `Main_ws/config/test_full.yaml` for the 9.9 min recording.
6. When the UI opens, import the extrinsics file named by the replay tool, then click the button that starts the radar station. Close the UI or press `Ctrl+C` to quit.
7. For live use, first set `device.yaml` and `params.yaml` in `Main_ws/config/`, and `params.yaml` and `lidar_extrinsics.yaml` in `Lidar_ws/src/rm2026_lidar_launch/config/`.
8. Start live fusion with `./start_fusion.sh`. Optional variables: `CONDA_ENV=cud128 LAUNCH_RVIZ=false LIVOX_WS_DIR=/path/to/livox_ws`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/blob/main/README.md) | Setup, configuration table, replay steps and interfaces, in Chinese |
| [`docs/`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/tree/main/docs) | Main program data flow and fusion algorithm explanations, with diagrams and demo images |
| [`Main_ws/`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/tree/main/Main_ws) | Python program: car, armor plate and number recognition, tracking, fusion and UI |
| `Main_ws/config/params.yaml` | Models, detection thresholds, tracking, fusion and referee serial port settings |
| `Main_ws/config/device.yaml` | Camera capture settings, intrinsics, distortion and LiDAR-to-camera extrinsics |
| `Main_ws/config/guess_pts.yaml` | Candidate field positions used when a target's track is lost |
| [`Lidar_ws/`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/tree/main/Lidar_ws) | ROS 2 workspace: LiDAR localization, moving point extraction and clustering |
| `Lidar_ws/src/rm2026_lidar_launch/config/` | Registration, filtering and clustering parameters, plus initial LiDAR-to-field extrinsics |
| `Lidar_ws/src/dynamic_cloud/config/RMUC2026.pcd` | 2026 field point cloud map for LiDAR localization |
| `tools/synchronized_replay.py` | Plays camera video and rosbag from the same start time |
| [`record.sh`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/blob/main/record.sh) | Helper for recording the Livox rosbag and the screen |
| [`OPEN_SOURCE_CONTENTS.md`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/blob/main/OPEN_SOURCE_CONTENTS.md) | List of what is included and what was excluded |

## Good to know

- The LiDAR side publishes clusters on `/livox/lidar_cluster` from raw points on `/livox/lidar`. The Python program combines those clusters with camera detections.
- Interfaces for decoded radio results and auto-aim remain, but no programs for them are supplied. Radio coordinate override and robot summary forwarding are off by default, and fusion runs without them.
- The car and armor plate TensorRT `.engine` files depend on GPU architecture, CUDA and TensorRT version. If they fail on your computer, convert again from the supplied PT or ONNX weights. Number classification uses `MobileNetv2.2.pth`.
- The full recording has 17,028 full-resolution camera frames and 12,828 LiDAR frames, plus that session's camera intrinsics and extrinsics. To replay your own data, copy a test config and change `rosbag_path` and `camera_session_dir`.
- The replay data is only on Quark, a Chinese cloud drive, and is not in the repository. The README gives no other download location.
- The library index lists an error under 0.6 m for slow robots. The README itself gives no accuracy or frame rate figures.
- The supplied maps are for the RMUC 2026 field. Another field needs a new `.ply` ray-casting map, `.pcd` localization map and UI image, plus new extrinsics.
- The referee serial port defaults to `/dev/referee`. If it is absent, the program keeps retrying and the algorithm still loads.
- MIT license. The README credits the 2025 radar station releases of HKUST ENTERPRIZE and Northeastern University T-DT.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
