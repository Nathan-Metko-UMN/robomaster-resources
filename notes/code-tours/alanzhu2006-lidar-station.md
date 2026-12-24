# Code tour: LIDAR_Station: LiDAR and camera radar station in ROS 2, NYU Robotics, season 2026

<!-- source: https://github.com/AlanZhu2006/LIDAR_Station -->
<!-- section: vision/radar -->
<!-- about: ROS 2 radar station code that tracks opponent robots with a Livox Mid-360 LiDAR and adds color and number labels from a Hikvision camera. -->

ROS 2 Humble radar station for an Ubuntu 22.04 PC with an NVIDIA GPU. It tracks opponent robots with a Livox Mid-360 LiDAR and labels them by color and number from a Hikvision camera. The camera path is set up for a 6.79 x 3.82 m test field and needs a separate NYUSH repository.

[Repository](https://github.com/AlanZhu2006/LIDAR_Station) · NYUSH Robotics (New York University Shanghai) · 2026 · license: MIT · commit `9dca29d` of 2026-04-13

## How it runs

1. Start-up: the README names `scripts/start_fusion.sh` as the main entry point (script not shown). The visible launch files are `lidar.launch.py` or `lidar_tilt.launch.py`, `nyush_integration.launch.py` and `camera.launch.py`.
2. LiDAR input: `src/livox_ros_driver2/` publishes `/livox/lidar`. For a tilted mount, `src/lidar/pointcloud_transform/src/pointcloud_transform_node.cpp` rotates the cloud into `livox_frame_ground` and publishes `/livox/lidar_corrected`.
3. LiDAR container: `lidar.launch.py` publishes a start-up `rm_frame` to `livox_frame` TF, waits 0.5 s, then loads `Localization`, `DynamicCloud`, `Cluster` and `KalmanFilter`. `Localization` aligns the cloud to the map and replaces that TF.
4. Moving points: `src/lidar/dynamic_cloud/` compares the cloud with the PCD field map through a KD-tree (squared distance threshold 0.15, about 0.39 m). `src/lidar/cluster/` groups the rest with 0.25 m tolerance. Both sources are not shown.
5. Camera: `src/hik_camera/src/hik_camera_node.cpp` opens the first USB camera, polls every 20 ms, requests 30 FPS, converts to BGR, applies a brightness table and publishes `camera_image`.
6. Detection: `src/tdt_vision/detect/scripts/nyush_world_node.py` finds cars, then one armor plate per car, at 12 FPS at most by launch default. It maps a point just below the plate to field meters and publishes `/resolve_result`.
7. Alignment: if `apply_testmap_rm_alignment` is true, the same node converts test map meters to `rm_frame` with the YAML made by `calibrate_testmap_lidar_alignment.py`.
8. Tracking: `src/fusion/kalman_filter/src/kalman_filter.cpp` reads `/livox/lidar_cluster`, predicts every track, then updates the nearest one or starts a new one. Each `Kalman_filter_plus` in `filter_plus.h` holds x, vx, y, vy.
9. Fusion: `camera_match()` in `filter_plus.h` compares a detection with the track history closest in time (0.25 s, 1.0 m limits). Color and number come from a majority vote over the last 20 matches.
10. Output: `kalman_filter.cpp` publishes `/livox/lidar_kalman`, `/kalman_detect` and `/radar2sentry`. `src/fusion/debug_map/debug_map.cpp` draws opponents on `/map_2d` and repeats the sentry message on `/Radar2Sentry`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/AlanZhu2006/LIDAR_Station/blob/9dca29df48b8dac8150bf5ef70b9167bef801c91/README.md) | English overview, topic list, install steps and the workflow from mapping to fusion. |
| [`docs/`](https://github.com/AlanZhu2006/LIDAR_Station/tree/9dca29df48b8dac8150bf5ef70b9167bef801c91/docs) | 14 files, including `RADAR_STATION_INTEGRATED_WORKFLOW.md`, `CURRENT_BUG.md` and a camera and LiDAR time alignment audit (contents not shown). |
| [`scripts/`](https://github.com/AlanZhu2006/LIDAR_Station/tree/9dca29df48b8dac8150bf5ef70b9167bef801c91/scripts) | Shell and Python helpers: `start_fusion.sh`, `start_mapping.sh`, `rotate_pcd.py`, `check_latency.sh`, `check_radar_setup.sh` (contents not shown). |
| [`src/lidar/dynamic_cloud/launch/lidar.launch.py`](https://github.com/AlanZhu2006/LIDAR_Station/blob/9dca29df48b8dac8150bf5ef70b9167bef801c91/src/lidar/dynamic_cloud/launch/lidar.launch.py) | Best single file for the LiDAR side: every node, parameter, default value and an English description of each. |
| [`src/lidar/dynamic_cloud/launch/lidar_tilt.launch.py`](https://github.com/AlanZhu2006/LIDAR_Station/blob/9dca29df48b8dac8150bf5ef70b9167bef801c91/src/lidar/dynamic_cloud/launch/lidar_tilt.launch.py) | Same pipeline for a LiDAR pitched forward, 50 degrees by default. Adds the static TF and the point cloud transform node. |
| [`src/fusion/kalman_filter/include/filter_plus.h`](https://github.com/AlanZhu2006/LIDAR_Station/blob/9dca29df48b8dac8150bf5ef70b9167bef801c91/src/fusion/kalman_filter/include/filter_plus.h) | One track: Kalman matrices, noise values, history, motion test, color and number vote, `camera_match()`. |
| [`src/fusion/kalman_filter/src/kalman_filter.cpp`](https://github.com/AlanZhu2006/LIDAR_Station/blob/9dca29df48b8dac8150bf5ef70b9167bef801c91/src/fusion/kalman_filter/src/kalman_filter.cpp) | Tracker node: association, camera detection queue, stationary target filter, coordinate mirroring, output messages. |
| [`src/tdt_vision/launch/nyush_integration.launch.py`](https://github.com/AlanZhu2006/LIDAR_Station/blob/9dca29df48b8dac8150bf5ef70b9167bef801c91/src/tdt_vision/launch/nyush_integration.launch.py) | Parameters for the camera path: NYUSH path, map mode, field size, thresholds, alignment switch. Some descriptions are in Chinese. |
| [`src/tdt_vision/detect/scripts/nyush_world_node.py`](https://github.com/AlanZhu2006/LIDAR_Station/blob/9dca29df48b8dac8150bf5ef70b9167bef801c91/src/tdt_vision/detect/scripts/nyush_world_node.py) | Current camera node: two-stage detection, homography, alignment, `/resolve_result`. Part of this file was not visible for this tour. |
| [`src/tdt_vision/detect/scripts/calibrate_testmap_lidar_alignment.py`](https://github.com/AlanZhu2006/LIDAR_Station/blob/9dca29df48b8dac8150bf5ef70b9167bef801c91/src/tdt_vision/detect/scripts/calibrate_testmap_lidar_alignment.py) | Click tool that matches landmarks on the test map and the LiDAR map, then solves scale, rotation and shift with RANSAC. |
| [`src/hik_camera/src/hik_camera_node.cpp`](https://github.com/AlanZhu2006/LIDAR_Station/blob/9dca29df48b8dac8150bf5ef70b9167bef801c91/src/hik_camera/src/hik_camera_node.cpp) | Hikvision MVS SDK camera driver node. |
| [`src/fusion/debug_map/debug_map.cpp`](https://github.com/AlanZhu2006/LIDAR_Station/blob/9dca29df48b8dac8150bf5ef70b9167bef801c91/src/fusion/debug_map/debug_map.cpp) | 2D map view of fused opponent positions, with quality checks on the alignment file. |
| [`src/tdt_vision/detect/src/detect.cpp`](https://github.com/AlanZhu2006/LIDAR_Station/blob/9dca29df48b8dac8150bf5ef70b9167bef801c91/src/tdt_vision/detect/src/detect.cpp) | Older T-DT detector in C++: car YOLO, armor plate YOLO and a DenseNet121 number classifier on TensorRT. |
| [`src/tdt_vision/resolve/src/resolve.cpp`](https://github.com/AlanZhu2006/LIDAR_Station/blob/9dca29df48b8dac8150bf5ef70b9167bef801c91/src/tdt_vision/resolve/src/resolve.cpp) | Older T-DT step from pixels to field coordinates. Uses `radar_utils/radar_utils.cpp` and the YAML files in `config/`. |
| [`src/interface/vision_interface/msg/`](https://github.com/AlanZhu2006/LIDAR_Station/tree/9dca29df48b8dac8150bf5ef70b9167bef801c91/src/interface/vision_interface/msg) | Custom messages, including `DetectResult`, `MatchInfo`, `Radar2Sentry` and `RadarWarn` (definitions not shown). |
| [`src/livox_ros_driver2/config/MID360_config.json`](https://github.com/AlanZhu2006/LIDAR_Station/blob/9dca29df48b8dac8150bf5ef70b9167bef801c91/src/livox_ros_driver2/config/MID360_config.json) | Network addresses and ports for the Mid-360 and the host PC. |

## To run it on your robot

- NYUSH repository: set `NYUSH_PATH` or the `nyush_path` argument in `nyush_integration.launch.py`. The node imports `detect_function` from there and loads `models/car.engine`, `models/armor.engine` and the YAML files.
- LiDAR network: `src/livox_ros_driver2/config/MID360_config.json` has the LiDAR at 192.168.1.3 and the host at 192.168.1.5. The README gives 192.168.1.114 or 192.168.1.182 for the LiDAR. Set your own addresses.
- Field map: pass `map_file` to `lidar.launch.py`. The default is `config/RM2024.pcd`, while the README calls `mapping_ws/test.pcd` the active map. Record your own field with `scripts/start_mapping.sh`.
- LiDAR mount: set `lidar_pitch_deg` in `lidar_tilt.launch.py` (default 50.0). Its header says the recorded map must also be corrected with `rotate_pcd.py`.
- Field size: `field_width_m` 6.79 and `field_height_m` 3.82 in `nyush_integration.launch.py` describe the test field. For a full field also change `map_mode`, the map images and the calibration array.
- Camera to LiDAR alignment: run `calibrate_testmap_lidar_alignment.py` with your map paths, then set `apply_testmap_rm_alignment` to true and `alignment_config_path` to the new YAML.
- Team color: set `self_color` in `lidar.launch.py` and in the `debug_map` node (both default R), and `state` in `nyush_integration.launch.py` (default B). The defaults disagree. `/match_info` overrides only the two `self_color` values.
- Older T-DT path: replace the lens values in `config/camera_params.yaml`, camera pose in `config/out_matrix.yaml`, 2024 field outlines in `config/RM2024_Points.yaml` and the 3.82 x 6.79 m default field size in `resolve.h`.

## Worth reusing

- `src/hik_camera/`: small ROS 2 node for Hikvision USB cameras with resize and frame rate options. Needs the MVS SDK, OpenCV and `cv_bridge`.
- `src/lidar/pointcloud_transform/`: moves any `PointCloud2` topic into another TF frame and keeps the time stamp. Needs only `tf2_ros` and `tf2_sensor_msgs`.
- `filter_plus.h`: 2D constant-velocity track with label voting and time-matched camera association. Needs OpenCV, PCL point types and `rclcpp`.
- `calibrate_testmap_lidar_alignment.py`: aligns an image map to a PCD map from clicked point pairs and reports the error. Needs Open3D, OpenCV, NumPy and PyYAML.
- `display_aligner_node.py`: fits the ground plane with RANSAC and publishes a TF that levels the map in RViz. Needs only NumPy, `rclpy` and `tf2_ros`.
- `src/utils/onnx2trt.py`: command-line wrapper that builds a TensorRT engine with a variable batch size. Expects `/usr/src/tensorrt/bin/trtexec`.

## Watch out

- Missing files: the supplied tree shows four YAML files in `config/` and no `model/ONNX/`. `RM2024.pcd`, `RM2024.png`, `config/local/`, `mapping_ws/test.pcd` and the ONNX models named in the code or README may need another source.
- `apply_testmap_rm_alignment` defaults to false unless the variable `APPLY_TESTMAP_RM_ALIGNMENT` is set. Camera positions then stay in test map meters and may not match LiDAR tracks in `rm_frame`.
- `kalman_filter.cpp` writes fixed opponent engineer positions, such as (9.027, 10.838) m, when `/lidar_detect` reports `engine_state` 1 or 2. For one team color it also mirrors all positions on a fixed 28 x 15 m field, wrong for a smaller test field.
- Brightness: comments say gamma below 1 brightens, but the code raises pixels to 1/gamma. The default 0.7 therefore darkens midtones before the bias of 20 is added. `hik_camera_node.cpp` does this to the detector's input.
- One camera detection is tested against every track, so two tracks within 1.0 m of it can both take the same color and number.
- The tracker callback returns early on an empty cluster cloud, so tracks are not predicted and nothing is published for that frame.
- No visible file publishes `/match_info` or `/lidar_detect`, or sends results to the referee system. Check for that link before relying on this in a match.
- `nyush_detect_node.py` hard-codes `/home/nyu/Desktop/NYUSH_Robotics_RM_RadarStation`. If the camera fails to open, `hik_camera_node.cpp` logs an error but keeps running without images.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
