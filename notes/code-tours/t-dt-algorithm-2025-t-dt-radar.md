# Code tour: T-DT_Radar: ROS 2 LiDAR and camera fusion for a radar station (T-DT, season 2025)

<!-- source: https://github.com/T-DT-Algorithm-2025/T-DT_Radar -->
<!-- section: vision/radar -->
<!-- about: ROS 2 radar station code that tracks robots with a Livox Avia, names them with a three-network camera detector and publishes enemy field positions. -->

ROS 2 Jazzy C++ nodes for an Ubuntu 24.04 PC with an NVIDIA GPU. They locate robots on the 28 x 15 m field with a Livox Avia and one camera, then publish enemy coordinates. The perception chain is complete; the camera driver, serial link to the referee system and training code are not included.

[Repository](https://github.com/T-DT-Algorithm-2025/T-DT_Radar) · TDT (Northeastern University, China) · 2025 · license: MIT · commit `eae6d99` of 2025-09-02 · [README notes](../repos/t-dt-algorithm-2025-t-dt-radar.md)

## How it runs

1. Input: `livox_lidar_launch.py` starts the Livox driver, which publishes `livox/lidar` at 10 Hz. For tests, `src/utils/rosbag_player/rosbag_player.cpp` replays `/livox/lidar`, `/compressed_image` (sent out as `camera_image`) and `/match_info` in a loop.
2. Registration: `localization.cpp` collects 20 clouds, keeps the farthest point per 0.1 degree cell, aligns them to `config/RM2025.pcd` with GICP and broadcasts the TF `rm_frame` to `livox_frame`. It stops aligning once the fitness score is below 0.2.
3. Moving points: `dynamic_cloud.cpp` moves each cloud to `rm_frame`, crops it, keeps points over about 0.32 m from the map and merges the last 3 frames into `/livox/lidar_dynamic`. Fixed boxes set `dart_state` and `fly_state` (drone) on `/lidar_detect`.
4. Clustering: `cluster.cpp` runs Euclidean clustering (0.25 m tolerance, 5 to 1000 points) and publishes the cluster centers on `/livox/lidar_cluster`.
5. Camera detection: `detect.cpp` runs three TensorRT networks in turn: robots (1280x1280), armor plates (192x192), number (224x224). Color comes from comparing mean blue and red. Pixel centers go out on `detect_result`.
6. Pixel to field: `resolve.cpp` calls `parser::parse` in `radar_utils.cpp`, which picks a ground height from the region polygons and applies a perspective transform. Field positions in meters go out on `resolve_result`.
7. Fusion: `kalman_filter.cpp` runs one `Kalman_filter_plus` per track. Camera results within 1 m and 1 s of a track's history add color and number votes (last 20 kept). Tracks unmatched for over 1.5 s are erased; named ones go out on `/kalman_detect`.
8. Output: `debug_map.cpp` draws the 2D map, uses camera positions when a robot has had no fused result for 5 s, and publishes enemy positions on `/Radar2Sentry`. It sends a robot less often (every 0.35 s) once its `marks` value reaches 117, until it is below 105.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/T-DT-Algorithm-2025/T-DT_Radar/blob/eae6d9988e17e3c04979d152182db71cbb4ee06e/README.md) | Chinese overview: hardware, dependencies, topic tables, launch commands, test rosbag link, calibration steps |
| [`src/tdt_vision/launch/run_rosbag.launch.py`](https://github.com/T-DT-Algorithm-2025/T-DT_Radar/blob/eae6d9988e17e3c04979d152182db71cbb4ee06e/src/tdt_vision/launch/run_rosbag.launch.py) | Best first run: rosbag player, `Detect`, `Resolve`, Foxglove bridge and map server |
| [`src/lidar/dynamic_cloud/launch/lidar.launch.py`](https://github.com/T-DT-Algorithm-2025/T-DT_Radar/blob/eae6d9988e17e3c04979d152182db71cbb4ee06e/src/lidar/dynamic_cloud/launch/lidar.launch.py) | Starts the four LiDAR side nodes: localization, dynamic cloud, cluster, Kalman filter |
| [`src/interface/vision_interface/msg/`](https://github.com/T-DT-Algorithm-2025/T-DT_Radar/tree/eae6d9988e17e3c04979d152182db71cbb4ee06e/src/interface/vision_interface/msg) | Messages between nodes: `DetectResult`, `MatchInfo`, `Radar2Sentry`, `RadarWarn` and others (definitions not reviewed for this tour) |
| [`src/lidar/localization/src/localization.cpp`](https://github.com/T-DT-Algorithm-2025/T-DT_Radar/blob/eae6d9988e17e3c04979d152182db71cbb4ee06e/src/lidar/localization/src/localization.cpp) | GICP registration of the LiDAR to the field map |
| [`src/lidar/dynamic_cloud/src/dynamic_cloud.cpp`](https://github.com/T-DT-Algorithm-2025/T-DT_Radar/blob/eae6d9988e17e3c04979d152182db71cbb4ee06e/src/lidar/dynamic_cloud/src/dynamic_cloud.cpp) | Field crop, map subtraction, dart and drone detection boxes |
| [`src/lidar/cluster/src/cluster.cpp`](https://github.com/T-DT-Algorithm-2025/T-DT_Radar/blob/eae6d9988e17e3c04979d152182db71cbb4ee06e/src/lidar/cluster/src/cluster.cpp) | Euclidean clustering into robot candidates |
| [`src/tdt_vision/detect/src/detect.cpp`](https://github.com/T-DT-Algorithm-2025/T-DT_Radar/blob/eae6d9988e17e3c04979d152182db71cbb4ee06e/src/tdt_vision/detect/src/detect.cpp) | Three-network camera detector and automatic ONNX to TensorRT conversion |
| [`src/tdt_vision/infer/`](https://github.com/T-DT-Algorithm-2025/T-DT_Radar/tree/eae6d9988e17e3c04979d152182db71cbb4ee06e/src/tdt_vision/infer) | TensorRT and CUDA wrappers for the detector and classifier (`.cu` files not reviewed for this tour) |
| [`src/tdt_vision/calibrate/`](https://github.com/T-DT-Algorithm-2025/T-DT_Radar/tree/eae6d9988e17e3c04979d152182db71cbb4ee06e/src/tdt_vision/calibrate) | Five-point camera extrinsic calibration tool; the field points are in `calibrate.h` |
| [`src/tdt_vision/utils/src/radar_utils.cpp`](https://github.com/T-DT-Algorithm-2025/T-DT_Radar/blob/eae6d9988e17e3c04979d152182db71cbb4ee06e/src/tdt_vision/utils/src/radar_utils.cpp) | `parser` and `Parser_Points`: region heights and pixel to field conversion |
| [`src/tdt_vision/resolve/src/resolve.cpp`](https://github.com/T-DT-Algorithm-2025/T-DT_Radar/blob/eae6d9988e17e3c04979d152182db71cbb4ee06e/src/tdt_vision/resolve/src/resolve.cpp) | Applies `parser` to detections, publishes field positions and a debug cloud |
| [`src/fusion/kalman_filter/`](https://github.com/T-DT-Algorithm-2025/T-DT_Radar/tree/eae6d9988e17e3c04979d152182db71cbb4ee06e/src/fusion/kalman_filter) | `filter_plus.h` holds the single-track filter, `kalman_filter.cpp` the matching and fusion |
| [`src/fusion/debug_map/debug_map.cpp`](https://github.com/T-DT-Algorithm-2025/T-DT_Radar/blob/eae6d9988e17e3c04979d152182db71cbb4ee06e/src/fusion/debug_map/debug_map.cpp) | 2D map window, hero zone warning on `/hero_state`, final `/Radar2Sentry` output |
| [`config/`](https://github.com/T-DT-Algorithm-2025/T-DT_Radar/tree/eae6d9988e17e3c04979d152182db71cbb4ee06e/config) | Camera intrinsics, extrinsics, region polygons and model paths; the nodes also load the field cloud and map image from here |
| [`src/livox_driver/`](https://github.com/T-DT-Algorithm-2025/T-DT_Radar/tree/eae6d9988e17e3c04979d152182db71cbb4ee06e/src/livox_driver) | Livox ROS 2 driver, its messages and SDK wrapper; mostly third-party code |

## To run it on your robot

- Camera driver: write a node that publishes `bgr8` images on `camera_image`, stamped with system time (fusion drops results over 1 s off). Use it instead of `tdt_vision::NodeCamera` in `radar.launch.py` and `calibrate_radar.launch.py`.
- Camera intrinsics: replace `camera_matrix` and the distortion values in `config/camera_params.yaml`. `mousecallback` in `calibrate.cpp` scales clicks by 2.667 from a 1536x1125 window, which fits only a 4096x3000 image.
- Camera extrinsics: run `calib_rosbag.launch.py` or `calibrate_radar.launch.py` at each setup. Press Enter, click the five points in README order, adjust with w/a/s/d, save each with n. The result overwrites `config/out_matrix.yaml`.
- Referee link: write a node that publishes `/match_info` (`self_color`, `marks`) with reliable QoS and forwards `/Radar2Sentry`, subscribed with `SensorDataQoS`. In `debug_map.cpp`, `self_color` 0 makes red the enemy; 1 or 2 makes blue the enemy.
- New field: replace the `RM2025` cloud, image and points files in `config/`, the heights in `radar_utils.cpp`, points in `calibrate.h`, boxes in `dynamic_cloud.cpp`, hero zones in `debug_map.cpp` and every hard-coded 28 and 15 (field size in m).
- LiDAR: check `livox_lidar_config.json` for your unit. The crop in `localization.cpp` (x 5 to 30 m, y -10 to 8 m, z below 7 m, in the LiDAR frame) assumes T-DT's mounting position and direction.
- Models: paths are in `config/detect_params.yaml`, but ONNX names, input sizes and batch limits are hard-coded in `detect.cpp`. `src/utils/onnx2trt.py` expects `/usr/src/tensorrt/bin/trtexec`.
- Paths: set `rosbag_file` in `run_rosbag.launch.py` and `calib_rosbag.launch.py`; both point to `/home/mozihe/...`. Start every node from the repository root, because config and model paths are relative.

## Worth reusing

- `localization.cpp`: automatic LiDAR to field registration. Needs PCL, TF2, a field point cloud and a roughly known mounting position.
- `dynamic_cloud.cpp` with `cluster.cpp`: map subtraction and clustering for a fixed LiDAR. Needs PCL, a field cloud and a TF to `rm_frame`.
- `filter_plus.h`: small 2D constant-velocity track with color and number voting. Needs OpenCV, PCL and rclcpp. Its motion model stays at 0.1 s steps even though the real step is measured.
- `radar_utils.cpp` with `calibrate.cpp`: camera-only positioning from five clicked points and height regions. Needs OpenCV and the YAML files in `config/`.
- `src/tdt_vision/infer/`: TensorRT inference for YOLOv8 and a classifier with batching. Needs CUDA and TensorRT 10.
- `rosbag_player.cpp`: in-process bag replay that decodes compressed images and re-stamps clouds and images. Topic names are hard-coded.

## Watch out

- Lens distortion is never loaded: `config/camera_params.yaml` names the key `dist_coeff`, but `radar_utils.cpp` and `calibrate.cpp` read `dist_coeffs`. Rename the key, then calibrate again.
- `detect_callback` in `kalman_filter.cpp` runs `continue` when the red robot of a number is missing, so the blue robot with that number is skipped too. Blue votes are lost unless both colors are seen in the same message.
- `debug_map` is required, not only a viewer: it alone publishes `/Radar2Sentry` for both sides (`/radar2sentry` from `kalman_filter.cpp` works only for `self_color` 0). It sends only when LiDAR clusters arrive, so camera-only use gives no output.
- `radar.launch.py` loads `tdt_vision::NodeCamera`, `tdt_vision::NodeDebug` and `BagRecorderNode` from `databag_tool`. None of them appears in the file list, so the live launch needs editing first.
- `localization.cpp` never aligns again after the first fitness score below 0.2. If the LiDAR is moved, restart the node. Before that it also broadcasts transforms from failed alignments.
- Several members have no initial value: `debug` in `detect.h`, and `hero_count1`, `hero_count2`, `relax` and the time arrays in `debug_map.cpp`. Set them before relying on the hero warning or output timing.
- `livox_lidar_config.json` as shown has a line break inside the `enable_connect` key, which is not valid JSON. `broadcast_code` is empty and `enable_connect` is false, so check both for your LiDAR.
- README and code differ: clusters are on `/livox/lidar_cluster`, not `livox/cluster`, and warnings on `/lidar_detect`, not `livox/lidar_detect`. The README says the classifier is resnet18; `detect.cpp` loads it as `densenet121`.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
