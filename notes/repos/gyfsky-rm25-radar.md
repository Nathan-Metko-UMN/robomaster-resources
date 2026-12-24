# RM25_Radar: LiDAR and camera radar station code, RPS (China Univ. of Petroleum), 2025

<!-- source: https://github.com/GyfSky/RM25_Radar -->
<!-- section: vision/radar -->
<!-- about: RPS 2025 RMUC radar station code in C++ that fuses two Livox LiDARs and two Hikvision cameras, with YOLO models, ByteTrack, calibration tools and field maps. -->

Radar station software for the 2025 University Championship (RMUC) by team RPS, China University of Petroleum (East China). It detects and tracks robots with two cameras and two Livox LiDARs, then fuses the results. The README lists code for detection, tracking, fusion and calibration, and also names open faults.

[Repository](https://github.com/GyfSky/RM25_Radar) · C++ · RoboPioneers (China University of Petroleum, East China) · 2025 · license: not stated · last change 2026-06-10

## What you need

- LiDAR: Livox Avia and Livox Mid70
- Cameras: Hikvision CS050 and Hikvision CA016
- Hikvision MVS camera software (started by `OpenMVS.sh`)
- ROS-style workspace built with colcon (inferred from `ColconBuild.sh`, launch files and rosbags; version not stated)
- YOLO models, supplied as ONNX and TensorRT files according to the README
- Foxglove for viewing (has its own start script)
- Serial port link (port code and a serial debug file are included)

## Build and run

1. Pick a branch: `PC_First_Net` uses the point cloud as the first detection stage; `PC_Positioning` uses it only for locating robots.
2. Install the dependencies. The README refers to an environment setup file but does not name it or list packages.
3. Replace the absolute paths in the code with paths for your computer.
4. Build with `./ColconBuild.sh`. The README says it uses single-node compilation, which probably means one package at a time. The scripts are in `scripts/`.
5. Set the red or blue side in both `src/camera_detector/src/Radar/src/main.cpp` and `src/camera_detector/src/Radar/calib/main.cpp`.
6. Run `./Startup_calib.sh` to calibrate the sensor poses against the field. Do this once per match.
7. Run `./Startup.sh` to start everything. After calibration this is the only script needed.
8. To start one part only, use `Startup_cam.sh`, `Startup_lidar.sh` or `Startup_foxglove.sh`.

## Where things are

| Path | What is there |
|---|---|
| `src/camera_detector/src/Radar/src` | Main program of the camera side, marked as core |
| `src/fusion/kalman_filter` | Point cloud cluster tracking and data fusion, marked as core |
| `src/camera_detector/src/Net` | Neural network code |
| `src/camera_detector/src/ByteTrack` | Track following for detected robots |
| `src/camera_detector/src/Locate` | Robot position calculation |
| `src/camera_detector/src/Port` | Serial port code |
| `src/lidar` | Point cloud background filter (`dynamic_cloud`) and LiDAR pose calibration (`lidar_registration`) |
| `src/radar_bringup` | Configuration and launch files |
| `src/tools` | Calibration for multiple LiDARs, two cameras, and camera to LiDAR, plus log scripts |
| [`resource/`](https://github.com/GyfSky/RM25_Radar/tree/PC_First_Net/resource) | YOLO models, sensor pose files, and the 2025 national field map as JPG, PCD and STL |
| `livox, livox_preprocessed` | Rosbags for camera to LiDAR calibration, and the calibration results |
| [`scripts/`](https://github.com/GyfSky/RM25_Radar/tree/PC_First_Net/scripts) | Build, calibration and start scripts, plus camera to LiDAR calibration commands |

## Good to know

- Known fault: the main or secondary camera can suddenly stop delivering images. The team suggests changing the camera, cable or driver.
- Known fault: the second-stage network misidentifies destroyed robots and gives false results near the enemy fortress. Suggested fixes are a third stage for destroyed robots or a higher-resolution camera.
- Known fault: tracking sometimes follows the wrong target. The team suggests studying the approach of a team it calls 'Gangke' (probably HKUST).
- Two parts are marked as abandoned: hero lob shot assistance (`Hero`) and the separate point cloud clustering package (`src/lidar/cluster`).
- The secondary camera's pose file also stores the dart launcher door position, so that camera appears to watch the door.
- For another setup, redo the camera and LiDAR calibration and change the absolute paths. For another season, replace the field map files and check the models.
- The README gives no accuracy, range, frame rate or match results, and no computer, GPU, operating system or library versions.
- No license is stated, so ask the team about terms before reusing code.
- The repository was created on 2025-08-29 and last changed on 2026-06-10. This note is based on the README and file list, not on the source code.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
