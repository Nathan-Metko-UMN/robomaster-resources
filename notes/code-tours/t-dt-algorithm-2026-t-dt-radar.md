# Code tour: T-DT Radar: radar station LiDAR, camera and radio fusion, T-DT (NEU Shenyang) 2026

<!-- source: https://github.com/T-DT-Algorithm-2026/T-DT_Radar -->
<!-- section: vision/radar -->
<!-- about: ROS 2 radar station code from T-DT for 2026: tracks robots with LiDAR, identifies them by camera, prefers radio positions, and aims a gimbal laser at the enemy drone. -->

ROS 2 C++ code for the radar station PC (NVIDIA GPU required). It tracks robots with a Livox Avia LiDAR, identifies them with camera 1, prefers radio positions when present, and steers a gimbal that aims a laser at the enemy drone. Mostly complete, but the camera driver, serial node and training code are not included.

[Repository](https://github.com/T-DT-Algorithm-2026/T-DT_Radar) · TDT (Northeastern University, China) · 2026 · license: MIT · commit `0bc3e37` of 2026-09-13 · [README notes](../repos/t-dt-algorithm-2026-t-dt-radar.md)

## How it runs

1. Start-up: run `lidar.launch.py` (LiDAR and fusion container), `radar_all.launch.py` (cameras, detection, drone lock), the Livox driver and `debug_map`, all from the workspace root. `radar.launch.py` or `radar_fly.launch.py` start one half only.
2. `src/lidar/` holds `Localization` (GICP to the field map, per the README), `DynamicCloud` (moving points) and `Cluster`. Their `.cpp` files were not shown for this tour. The fusion node reads their result on `/livox/lidar_cluster`.
3. `tdt_camera_node.cpp` reads `config/config.json`, runs one thread per camera and publishes `camera1/image` (4096x3000, 10 fps) and `camera2/image` (1440x1080).
4. `detect.cpp` finds robots in `camera1/image` (1280x1280 network), armor plates in each robot crop (192x192), then the plate number (224x224). Red or blue comes from the mean channel difference. Pixel centers go to `detect_result`.
5. `resolve.cpp` calls `parser::parse` in `radar_utils.cpp`, which picks a terrain height by region (`RM2026_Points.yaml`) and maps pixels to field meters (28 x 15 m). Output: `resolve_result`.
6. `kalman_filter.cpp` tracks LiDAR clusters at constant velocity. Camera points only vote on a track's ID (last 20 matches, 0.9 m radius). Enemy positions from radio arrive on `/robot_position`; the decoder is the separate `RM_sdr` repository.
7. Every 50 ms `publish_timer_callback` in `kalman_filter.cpp` picks radio, else LiDAR (each expires after 1 s), extrapolates by the data age plus 0.4 s, and publishes `/kalman_detect`.
8. `debug_map.cpp` draws the 2D map and sorts `/kalman_detect` into enemy and ally arrays on `/Radar2Sentry`. A serial node, not included, must send that to the referee system.
9. `detect_fly.cpp` finds the drone in `camera2/image` (960x1280 network) and publishes the center of the most confident box on `detect_fly`.
10. `lock.cpp` adds the pixel error to gimbal feedback (`gimbalUsartData`), filters it with `kalman_cv.h`, predicts up to 0.15 s ahead and publishes `GimbalPub`. With no detection for 1 s it scans around the LiDAR direction, or a fixed angle without LiDAR.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/T-DT-Algorithm-2026/T-DT_Radar/blob/0bc3e37a6c62edcf4852363e55874bceacca22aa/README.md) | Hardware list, dependency versions, topic tables and calibration steps, in Chinese. Some names are out of date. |
| [`src/tdt_vision/launch/radar_all.launch.py`](https://github.com/T-DT-Algorithm-2026/T-DT_Radar/blob/0bc3e37a6c62edcf4852363e55874bceacca22aa/src/tdt_vision/launch/radar_all.launch.py) | One container with both cameras, Foxglove, `Detect`, `Resolve`, `DetectFly` and `Lock`. |
| [`src/lidar/dynamic_cloud/launch/lidar.launch.py`](https://github.com/T-DT-Algorithm-2026/T-DT_Radar/blob/0bc3e37a6c62edcf4852363e55874bceacca22aa/src/lidar/dynamic_cloud/launch/lidar.launch.py) | Container with `Localization`, `DynamicCloud`, `Cluster` and `KalmanFilter`. |
| [`src/interface/`](https://github.com/T-DT-Algorithm-2026/T-DT_Radar/tree/0bc3e37a6c62edcf4852363e55874bceacca22aa/src/interface) | Custom messages: `DetectResult`, `MatchInfo`, `Radar2Sentry`, `FlyPoints`, `GimbalAngle`, radio `Position` and others. |
| [`src/fusion/kalman_filter/src/kalman_filter.cpp`](https://github.com/T-DT-Algorithm-2026/T-DT_Radar/blob/0bc3e37a6c62edcf4852363e55874bceacca22aa/src/fusion/kalman_filter/src/kalman_filter.cpp) | Core fusion: LiDAR tracks, camera ID voting, radio filters, source choice and 0.4 s prediction. |
| [`src/fusion/kalman_filter/include/`](https://github.com/T-DT-Algorithm-2026/T-DT_Radar/tree/0bc3e37a6c62edcf4852363e55874bceacca22aa/src/fusion/kalman_filter/include) | `filter_plus.h`: track filter and matching. `kalman_filter.h`: timeouts and `solve_hungarian`, a simplified assignment that can leave tracks unmatched. |
| [`src/fusion/debug_map/debug_map.cpp`](https://github.com/T-DT-Algorithm-2026/T-DT_Radar/blob/0bc3e37a6c62edcf4852363e55874bceacca22aa/src/fusion/debug_map/debug_map.cpp) | Map window and the only shown live publisher of `/Radar2Sentry`. |
| [`src/lidar/`](https://github.com/T-DT-Algorithm-2026/T-DT_Radar/tree/0bc3e37a6c62edcf4852363e55874bceacca22aa/src/lidar) | Localization, moving-point extraction and clustering. Only `cluster.h` and the launch file were shown for this tour. |
| [`src/tdt_vision/detect/`](https://github.com/T-DT-Algorithm-2026/T-DT_Radar/tree/0bc3e37a6c62edcf4852363e55874bceacca22aa/src/tdt_vision/detect) | Three-stage robot, armor plate and number detection. `detect_compress.cpp` sends JPEG debug images. |
| src/tdt_vision/resolve/ and src/tdt_vision/utils/ | Pixel to field position. Region heights are set in `radar_utils.cpp`. |
| src/tdt_vision/calibrate/ and src/tdt_vision/calibrate_fly/ | `calibrate`: five-point camera calibration that writes `config/out_matrix.yaml`, per the README. `calibrate_fly`: separate calibration for the drone side. Sources not shown. |
| [`src/tdt_vision/detect_fly/`](https://github.com/T-DT-Algorithm-2026/T-DT_Radar/tree/0bc3e37a6c62edcf4852363e55874bceacca22aa/src/tdt_vision/detect_fly) | Drone detection on camera 2 and the aim point overlay. |
| [`src/lock/`](https://github.com/T-DT-Algorithm-2026/T-DT_Radar/tree/0bc3e37a6c62edcf4852363e55874bceacca22aa/src/lock) | Drone lock: `lock.cpp` for control and fire logic, `read_config.cpp` for settings, plus its own Chinese README. |
| [`config/`](https://github.com/T-DT-Algorithm-2026/T-DT_Radar/tree/0bc3e37a6c62edcf4852363e55874bceacca22aa/config) | Camera list, intrinsics, extrinsics, model paths, field regions, laser aim calibration and lock gains. |
| [`src/tdt_vision/infer/`](https://github.com/T-DT-Algorithm-2026/T-DT_Radar/tree/0bc3e37a6c62edcf4852363e55874bceacca22aa/src/tdt_vision/infer) | CUDA and TensorRT wrappers for YOLO and the classifier. Source not shown. |
| [`src/utils/`](https://github.com/T-DT-Algorithm-2026/T-DT_Radar/tree/0bc3e37a6c62edcf4852363e55874bceacca22aa/src/utils) | `rosbag_player` for replay inside the process and `onnx2trt.py` for model conversion. |

## To run it on your robot

- Camera driver: `TDT_CameraApi.h` is not in the repository. Replace `tdt_camera_node.cpp` with your own driver that publishes `bgr8` images on `camera1/image` and `camera2/image`.
- Cameras: set `guid`, size, exposure and gain in `config/config.json`, camera 1 intrinsics in `config/camera_params.yaml`, and camera 2 focal lengths (about 20245 px) in `config/f.yaml`. Image center `cx` 720, `cy` 540 is fixed in `lock.h`.
- Serial link: write a node that publishes `/match_info` and `gimbalUsartData` (angles in degrees) and forwards `/Radar2Sentry` and `GimbalPub` (subscribe best effort). `lock.cpp` uses `match_time`, `mark_progress` and `sentry_go_kill` from `MatchInfo`.
- Camera pose: redo the five-point calibration at each setup with `calibrate_radar.launch.py`. It writes `config/out_matrix.yaml`, which `radar_utils.cpp` loads at start-up.
- Field: for a new season, change `RM2026_Points.yaml`, `config/RM2026.png`, `config/RM2026.pcd` and the region heights in `radar_utils.cpp`. The 28 x 15 m size is hard-coded in `kalman_filter.cpp`, `resolve.cpp` and `debug_map.cpp`.
- Drone gimbal: in `lock.cpp` change the camera offset (0.065, 0.052, 0.048 m) and fallback angle (yaw -10, pitch -4.5 degrees). Set gains and first-lock offsets in `lock_config.yaml`, and aim points at exactly 12, 16, 20 and 24 m in `fly_target.yaml`.
- GPU: put `trtexec` on PATH or set `TRTEXEC_PATH`. `detect.cpp` and `detect_fly.cpp` convert ONNX models only when the `.engine` file is missing, so delete old engines after changing the GPU or a model.
- LiDAR and replay: set `broadcast_code` in `livox_lidar_config.json` (the driver uses Livox SDK 1). Change the `/home/robot/ros2bag/...` path in `calib_rosbag.launch.py`, and check the other rosbag launch files.

## Worth reusing

- `src/lock/include/kalman_cv.h`: constant-velocity yaw and pitch filter with reset after a 0.1 s gap. Needs Eigen, OpenCV types and `rclcpp::Time`. Do not include it with `kalman_ca.h`; both define the same class names.
- `radar_utils.cpp` and `radar_utils.h`: single-camera pixel to field position with terrain heights. Needs only OpenCV and three YAML files in `config/`.
- `filter_plus.h`: track class with ID voting, plus `generalEKF` using Ceres automatic derivatives. `predict` multiplies the Jacobian by the state, so use it for linear motion only.
- `rosbag_player.cpp`: ROS 2 component that replays bags in process with new time stamps and pause control. Needs rosbag2, OpenCV and this repository's message packages.
- `detect_compress.cpp`: background JPEG publisher that keeps only the newest waiting frame, so debug video does not block detection. Needs `cv_bridge` and OpenCV.
- `src/utils/onnx2trt.py`: small command-line wrapper around `trtexec` with minimum, best and maximum batch sizes. Needs a TensorRT install.

## Watch out

- Unsafe default: `lock.cpp` starts with `is_fire` true and sets it true again if `/match_info` is silent for 2 s. It sends fire commands even while scanning with no target. Disable this for bench tests.
- Camera-only use: the README says it works, but `kalman_filter.cpp` outputs only LiDAR or radio positions. Camera-only points reach the `debug_map` window, not `/Radar2Sentry`.
- In `debug_map.cpp` the LiDAR drone position is written to index 4 of `Radar2Sentry`, then the loop over 0 to 5 overwrites it with `/kalman_detect` data. The LiDAR drone position is therefore lost.
- `rosbag_player.cpp` turns recorded `/Radar2Sentry` data into `/robot_position`. Fusion treats it as radio and prefers it over LiDAR, so replay results can be old outputs fed back in.
- Team color: `self_color` 0 means own team blue, and it is also the value before any `/match_info` arrives. Without that message, positions are mirrored as if you were blue.
- README mismatches: code uses `camera1/image`, not `camera_image`; `/livox/lidar_cluster`, not `livox/cluster`; YOLO type V8 and `densenet121`, not yolov5s and resnet18. Start `calib_rosbag.launch.py` with `ros2 launch`, not `ros2 run`.
- `livox_lidar_config.json` as shown has line breaks inside the `enable_connect` key, which is invalid JSON, and an empty `broadcast_code`. Repair it before starting the LiDAR driver.
- If `fly_target.yaml` is incomplete, nodes log an error but keep running. `lock.h` then aims at pixel x 1053 while `detect_fly.h` uses 845, so the drawn aim point is not the real one.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
