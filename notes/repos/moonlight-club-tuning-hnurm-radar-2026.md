# HNURM Radar 2026 (tuning copy): ROS 2 radar station code, camera and LiDAR schemes

<!-- source: https://github.com/moonlight-club/tuning-HNURM-radar-2026 -->
<!-- section: vision/radar -->
<!-- about: HNURM 2026 radar station code for ROS 2 Humble with camera-only, camera plus Livox HAP and LiDAR-only drone schemes; this copy is for tuning the camera-only one. -->

ROS 2 Humble software for a RoboMaster 2026 radar station, named HNURM. It locates ground robots by camera only or camera plus Livox HAP LiDAR, and drones by LiDAR only. This copy is meant for improving the camera-only scheme. The README covers running all three schemes but not building them.

[Repository](https://github.com/moonlight-club/tuning-HNURM-radar-2026) · Python · 2026 · license: MulanPSL-2.0 · last change 2026-04-06

## What you need

- ROS 2 Humble (sourced from `/opt/ros/humble`)
- Camera-only and fusion schemes: Hikvision industrial camera with the MVS SDK, or a USB camera
- Fusion and drone schemes: Livox HAP LiDAR with `livox_ros_driver2`
- Serial device to the referee system, default `/dev/ttyUSB0` at 115200 baud
- apt packages `libpkgconf` and `libpcap-dev` for the Livox SDK
- Python packages in `requirements.txt`, plus `pyserial` (not `serial`)
- YOLO detection models for the camera-based schemes
- Optional: Foxglove Bridge for remote viewing in a browser

## Build and run

1. Install dependencies: `sudo apt install libpkgconf libpcap-dev`, `pip install pyserial`, `pip install -r requirements.txt`. The workspace must already be built, since later steps source `install/setup.bash`.
2. In each terminal, remove `/opt/MVS/lib/64` from `LD_LIBRARY_PATH` to avoid a libusb conflict, then run `source /opt/ros/humble/setup.bash` and `source install/setup.bash`.
3. Edit `configs/main_config.yaml`: `my_color`, `scene` (`competition` or `lab`), camera `mode` (`hik`, `video` or `test`) and serial `port`. Set `debug_coordinate_publish` to false for matches.
4. Camera-only, first use: run `ros2 run hnurm_radar perspective_calibrator`. It saves the calibration to `configs/perspective_calib.json`.
5. Camera-only, one terminal each: `ros2 run hnurm_radar camera_detector`, `ros2 run ekf ekf_node`, `ros2 run hnurm_radar judge_messager`, and optionally `ros2 run hnurm_radar display_panel`.
6. LiDAR schemes, first two terminals: `ros2 launch livox_ros_driver2 rviz_HAP_launch.py`, then `ros2 launch registration registration.launch.py`. Click "2D Pose Estimate" in RViz, drag a start pose, and wait for the error to drop.
7. Then start the main nodes: `ros2 launch hnurm_bringup hnurm_radar_launch.py` for camera plus LiDAR, or `ros2 launch hnurm_bringup hnurm_air_launch.py` for drones. The drone launch omits `judge_messager`; start it separately.
8. Shortcut for camera plus LiDAR: `bash bringup.sh` opens three gnome-terminal windows after a key press. The RViz pose estimate is still required.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/moonlight-club/tuning-HNURM-radar-2026/blob/master/README.md) | Launch orders, node tables and configuration notes for all three schemes (Chinese) |
| `configs/main_config.yaml` | Central settings: team color, scene, camera, LiDAR filters, serial port, drone detection |
| `configs/perspective_calib.json` | Camera-only calibration result, written by the calibrator |
| [`bringup.sh`](https://github.com/moonlight-club/tuning-HNURM-radar-2026/blob/master/bringup.sh) | One-command start for the camera plus LiDAR scheme |
| [`src/`](https://github.com/moonlight-club/tuning-HNURM-radar-2026/tree/master/src) | Source code folder |
| [`scripts/`](https://github.com/moonlight-club/tuning-HNURM-radar-2026/tree/master/scripts) | Helper tools: DBSCAN parameter search, map alignment and calibration, YOLO and tracking tests |
| `scripts/yolo_test.py` | Tests the three-stage YOLO inference |
| `scripts/air_param_search.py` | Grid search for the drone scheme's DBSCAN parameters |
| [`weights/`](https://github.com/moonlight-club/tuning-HNURM-radar-2026/tree/master/weights) | Weights folder, by its name for the YOLO models; contents not listed |
| [`map/`](https://github.com/moonlight-club/tuning-HNURM-radar-2026/tree/master/map) | Map folder; contents not listed |
| [`test_resources/`](https://github.com/moonlight-club/tuning-HNURM-radar-2026/tree/master/test_resources) | Test inputs, including the still image used by camera `test` mode |
| [`docs/`](https://github.com/moonlight-club/tuning-HNURM-radar-2026/tree/master/docs) | Documentation folder; contents not listed |

## Good to know

- No build steps are given. The README sources `install/setup.bash` but never shows the workspace build command, the Livox driver install or the MVS SDK install.
- Camera-only maps image pixels to field coordinates with a homography, so accuracy depends on calibration quality. It has no launch file; every node is started by hand.
- Camera plus LiDAR is the stated main match scheme: three-stage YOLO (vehicles, armor plates, numbers), then LiDAR projection and clustering for 3D positions. For debugging, `hnurm_radar_video_launch.py` replaces the live camera with recorded video.
- The drone scheme subtracts the background point cloud, clusters with DBSCAN and tracks with a Kalman filter. It publishes at 10 Hz by default. `strict_dual_uav: true` is match mode, with one red and one blue drone.
- Both LiDAR schemes need ICP registration with a manual start pose in RViz. In the fusion scheme, skipping it makes `radar_node` keep reporting TF lookup errors.
- `judge_messager` sends six enemy robot positions in cm (0x0305). It triggers double vulnerability (0x0301 / 0x0121) once a hero stays in a set area long enough. It reports an error if no serial device is connected.
- The EKF node runs seven separate filters: five for ground robots 1-5 / 101-105, one for the sentry (7 / 107) and one for the drone (6 / 106).
- No accuracy, frame rate or match results are given, and no computer or GPU is specified. The quick-start commands use a fixed virtual environment path, `/data/venv/radar-env`, which you may need to change.
- License is MulanPSL-2.0. The repository was created 2026-03-15 and last changed 2026-04-06. The README does not say what was tuned compared with any original HNURM code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
