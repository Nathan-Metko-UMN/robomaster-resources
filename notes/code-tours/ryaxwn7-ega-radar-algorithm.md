# Code tour: EGA_Radar_Algorithm: camera and LiDAR fusion radar station, EGA (Fudan), RM2026

<!-- source: https://github.com/Ryaxwn7/EGA_Radar_Algorithm -->
<!-- section: vision/radar -->
<!-- about: ROS 2 and Python radar station code that fuses a Hikvision camera with a Livox HAP LiDAR to track robots, with models, UI, referee link and replay tools. -->

Radar station software that finds robots with a Hikvision camera and a Livox HAP LiDAR, fuses both and tracks field positions. It runs on Ubuntu 22.04 with ROS 2 Humble and an NVIDIA GPU. Models, fusion code and UI are included; radio-wave decoding and laser aiming are not.

[Repository](https://github.com/Ryaxwn7/EGA_Radar_Algorithm) · EGA (Fudan University) · 2026 · license: MIT · commit `f7869c6` of 2026-08-27 · [README notes](../repos/ryaxwn7-ega-radar-algorithm.md)

## How it runs

1. Start: per the README, `start_fusion.sh` launches only the LiDAR side and the Python program. `run_replay_test.sh` replays recorded data; there you import the suggested extrinsics file in the UI and press the start button. Scripts not shown.
2. LiDAR launch: `lidar_pipeline.launch.py` reads `params.yaml` and `lidar_extrinsics.yaml`, then sets up the Livox driver, `localization_node`, `dynamic_cloud_node` and the cluster stage. Later stages wait `startup_delay_sec` = 2.0 s.
3. Localization: `localization.cpp` aligns `/livox/lidar` with the map `RMUC2026.pcd`. The set backend `gicp_ndt` runs GICP, then coarse NDT (0.5 m), then fine NDT (0.2 m). C++ body not shown; steps are from `params.yaml`.
4. Moving points: `dynamic_cloud.cpp` drops points close to the static map. Near, middle and far zones split at x = 16 m and 22 m and stack 3, 6 and 6 frames. Separate boxes watch for darts and drones.
5. Clustering: `cluster.cpp` groups moving points with a 0.25 m tolerance and publishes `/livox/lidar_cluster`. `LidarClusterSubscriber` in `ros2_lidar_client.py` keeps the latest points with their timestamps.
6. Python start: `main.py` picks the camera from `debug.camera_mode` (`camera`, `ros`, `image`, `replay`), starts `RefereeCommManager`, creates `MainEventLoop`, starts the camera stream and opens the Qt UI with `launch()`.
7. Recognition: the car model runs at 1280 px. `TwoStepArmorDetectorClassifier` in `armor_detector.py` then finds armor plates at 192 px, and `DigitClassifier` reads the number. IDs: 0-4 blue, 5-9 red, 10-14 gray.
8. Projection: `solvepnp.py` finds the camera pose from field keypoints. `ray_renderer.py` and the mesh `RMUC2026.ply` serve to turn pixels into field positions. The ray code was not shown.
9. Fusion: `CascadeMatchTracker` matches camera rays, LiDAR clusters and track history, then filters position with a Kalman filter. Lost enemies fall back to points in `guess_pts.yaml`. Settings are in `Main_ws/config/params.yaml`.
10. Output: `serial_comm.py` and `serial_protocol.py` handle referee frames at 115200 baud. `tx_policy.py` sets 5 Hz for operator map data and 7 Hz for each of four `0x0301` messages. `udp.py` sends local UDP on ports 5005 and 5006 and receives on 5007.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/blob/f7869c6fa178f96517c4819a8d84c84b07a9908e/README.md) | Hardware list, build and run commands, replay data link (Chinese) |
| [`docs/`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/tree/f7869c6fa178f96517c4819a8d84c84b07a9908e/docs) | Two Chinese documents: main program data flow and fusion algorithm, plus a backup copy and a diagram source |
| [`Main_ws/config/params.yaml`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/blob/f7869c6fa178f96517c4819a8d84c84b07a9908e/Main_ws/config/params.yaml) | Models, thresholds, tracker costs, fusion, camera matrix, referee port, UDP and debug settings |
| [`Main_ws/config/device.yaml`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/blob/f7869c6fa178f96517c4819a8d84c84b07a9908e/Main_ws/config/device.yaml) | Camera exposure, gain, resolution, intrinsics, recording settings, LiDAR to camera extrinsics |
| [`Main_ws/main.py`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/blob/f7869c6fa178f96517c4819a8d84c84b07a9908e/Main_ws/main.py) | Python entry point: configs, camera choice, referee link, event loop, UI, shutdown |
| [`Main_ws/main_event_loop.py`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/blob/f7869c6fa178f96517c4819a8d84c84b07a9908e/Main_ws/main_event_loop.py) | `MainEventLoop`, the main processing loop (source not checked for this tour) |
| [`Main_ws/model/`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/tree/f7869c6fa178f96517c4819a8d84c84b07a9908e/Main_ws/model) | Car and armor plate detectors, number classifier, optional YOLOv5 detector |
| [`Main_ws/tracker/CascadeMatchTracker/`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/tree/f7869c6fa178f96517c4819a8d84c84b07a9908e/Main_ws/tracker/CascadeMatchTracker) | Camera and LiDAR matching, Kalman filter, position guessing, match statistics |
| [`Main_ws/transform/`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/tree/f7869c6fa178f96517c4819a8d84c84b07a9908e/Main_ws/transform) | PnP camera pose, field keypoints, ray casting, TF debug output |
| [`Main_ws/driver/`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/tree/f7869c6fa178f96517c4819a8d84c84b07a9908e/Main_ws/driver) | Hikvision, ROS and replay cameras, LiDAR subscriber, referee serial and UDP |
| [`Lidar_ws/src/rm2026_lidar_launch/`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/tree/f7869c6fa178f96517c4819a8d84c84b07a9908e/Lidar_ws/src/rm2026_lidar_launch) | LiDAR launch files, `params.yaml` with all LiDAR tuning, `lidar_extrinsics.yaml` |
| [`Lidar_ws/src/localization/`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/tree/f7869c6fa178f96517c4819a8d84c84b07a9908e/Lidar_ws/src/localization) | C++ node that aligns the LiDAR to the field map |
| [`Lidar_ws/src/dynamic_cloud/`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/tree/f7869c6fa178f96517c4819a8d84c84b07a9908e/Lidar_ws/src/dynamic_cloud) | C++ node that removes the static field and keeps moving points |
| [`Lidar_ws/src/cluster/`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/tree/f7869c6fa178f96517c4819a8d84c84b07a9908e/Lidar_ws/src/cluster) | C++ node that groups moving points into robot candidates |
| [`Main_ws/tests/`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/tree/f7869c6fa178f96517c4819a8d84c84b07a9908e/Main_ws/tests) | Python tests for the pipeline, tracker, referee protocol and replay |
| [`tools/synchronized_replay.py`](https://github.com/Ryaxwn7/EGA_Radar_Algorithm/blob/f7869c6fa178f96517c4819a8d84c84b07a9908e/tools/synchronized_replay.py) | Plays camera video and rosbag together from a shared start time |

## To run it on your robot

- Camera intrinsics: replace `K` and `dist_coeffs` under `transform` in `Main_ws/config/params.yaml`, and the second copy (`camera_matrix`, `dist_coeffs`) in `Main_ws/config/device.yaml`. `PnPSolver` reads the `params.yaml` copy.
- Camera settings: in `device.yaml` set size (4024 x 3036), rate (30 Hz), `exposure_time` (10000) and `gain` (23.0). The Hikvision MVS SDK must be installed separately.
- LiDAR mount: set `translation` (now 0, 6.5, 3.8 m) and `rpy` (0, 10, 0 degrees) in `lidar_extrinsics.yaml`. Set the LiDAR to camera matrix `lidar.extrinsics` in `device.yaml`.
- LiDAR model: `livox_launch_file` points to `launch_ROS2/pcd_HAP_launch.py` for the Livox HAP. Change it for another Livox unit. Set `LIVOX_WS_DIR` if the driver workspace is not beside the project.
- Field: replace `RMUC2026.pcd`, `field/RMUC2026.ply`, `transform/keypoints.txt` and `guess_pts.yaml`. Then redo every `*_roi` box and zone split in the LiDAR `params.yaml`, and `field_length` (28 m) and `field_width` (15 m).
- Models: the `.engine` files depend on the GPU, CUDA and TensorRT version. On another GPU convert again (`utils/convert_pt2tensorrt.py`) and update `weights_path` in `Main_ws/config/params.yaml`.
- Referee port: the default is `/dev/referee` at 115200 baud. Change `referee.port` in `Main_ws/config/params.yaml` or set the environment variable `REFEREE_PORT`.
- Teammate messages: `SubCmdID` in `serial_protocol.py` holds team-made IDs for sentry and dart data (`0x02BB`, `0x0233`, `0x0234`). Your other robots must use the same IDs and byte layouts.

## Worth reusing

- `driver/referee/crc.py`: CRC8 and CRC16 for referee frames in plain Python, no dependencies.
- `driver/referee/serial_protocol.py`: referee message IDs, frame packing and robot IDs. Needs `crc.py`, numpy and pyserial.
- `driver/lidar/ros2_lidar_client.py`: thread-safe point cloud subscriber with snapshots and `.npz` recording. Needs rclpy, numpy and `sensor_msgs_py`.
- `Lidar_ws/src/`: the LiDAR chain publishes `/livox/lidar_cluster` and connects to Python by that topic. Needs PCL, `ndt_omp` and a field map.
- `model/digit_classifier/`: armor plate number classifier with `MobileNetv2.2.pth` and training scripts. Needs PyTorch. Classes are 1, 2, 3, 4, S and Q (outpost).
- `driver/referee/udp.py`: UDP sender and receiver with a local test: `python -m driver.referee.udp test` from `Main_ws`. Needs `udp_protocol.py` and PyYAML.

## Watch out

- `max_registration` is 1 and `accept_unconverged_result` is true, so one alignment result can be used even if it did not converge. The file's own comment advises false for matches. Check the alignment in RViz.
- `PnPSolver` defines `solve` twice, so the brute-force version never runs. With `verbose` false (default is true), a failed solve is retried and can end in a bare `None`, which breaks callers that unpack four values.
- `rosbag_player.launch.py` needs a package named `rosbag_player` that is not in the file list. Use `rosbag_lidar_fusion_test.launch.py` or `run_replay_test.sh` instead.
- The README names `RMUC2026.pcd`, `field_image.PNG` and PT/ONNX weights, but they are not in the file list used for this tour. Check that they exist before building.
- `UdpRecverConfig.from_yaml()` is called with the fixed relative path `config/params.yaml`. It ignores a different `--config` and silently uses defaults if you start outside `Main_ws`.
- Some comments in the LiDAR `params.yaml` are out of date: they describe 60 coarse and 20 fine NDT iterations, but both values are 30. Trust the values.
- `build_dataset.py` has fixed `/home/fallengold/...` paths. Its class list also has 14 entries and does not match the 6 classes used by `DigitClassifier`.
- The repository is MIT, but the tracker and training config files carry Ultralytics AGPL-3.0 headers. Replay data is not in Git; it is on a Quark cloud drive with an access code in the README.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
