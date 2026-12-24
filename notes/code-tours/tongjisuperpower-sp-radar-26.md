# Code tour: sp_radar_26: ROS 2 radar station with camera and LiDAR fusion (SuperPower, Tongji, RM2026)

<!-- source: https://github.com/TongjiSuperPower/sp_radar_26 -->
<!-- section: vision/radar -->
<!-- about: ROS 2 radar station code that detects, locates and tracks enemy robots with a camera and Livox LiDAR, then reports to the referee system. -->

ROS 2 radar station code for an Ubuntu 22.04 PC with an NVIDIA GPU (CUDA 12.0, TensorRT 8.6.1). It finds enemy robots with a camera and a Livox LiDAR, tracks them on the field map and sends results to the referee system. No radio receiver node is listed, and the README hardware section is empty.

[Repository](https://github.com/TongjiSuperPower/sp_radar_26) · SuperPower (Tongji University) · 2026 · license: not stated · commit `286a4dc` of 2026-11-27

## How it runs

1. Start: each node is launched separately with the README commands. Nodes load YAML by relative path such as `./src/main/decision/config/decision.yaml`, so run them from the workspace root after `source install/setup.bash`.
2. Camera: `ros2 run camera image_creator` (`src/main/camera/src/`, source not shown) takes a camera, video or image, chosen by `input` in `src/main/camera/config/config.yaml`. Detection reads images from `camera/image_compressed`.
3. Detection: `Detection::Detecter` in `src/main/detection/src/detection.cpp` decodes each image, calls `DetectorManager::detect_once` and publishes `radar_msgs/CarBbox` on `car_bbox`.
4. Classification: `src/main/detection/src/detector_manager.cpp` loads one car model and three armor plate models. Worker threads run `process_armor` on car crops and keep the highest-scoring class as the robot ID.
5. LiDAR: `livox_ros2_driver` supplies the point cloud (`livox/lidar`). The filter node (`src/main/filter/src/`) and cluster node (`src/main/cluster/src/`) process it next. Their main sources are not shown.
6. Relocalization: `ros2 run relocalization icp` (`src/main/relocalization/src/`, not shown) matches the cloud to the map PCD, starting from `init_params` in its `config.yaml`. With `listen_game_status: true` it waits for the game to start.
7. Fusion: `ros2 run locate locate` (`src/main/locate/src/`, not shown) combines image and LiDAR results using the calibration in `src/main/locate/configs/locate.yaml`. The decision node reads fused cars from `/map_both_data_pc`.
8. Tracking: `TrackerManager::callback` in `src/main/decision/src/tracker.cpp` predicts a Kalman filter per car, then runs Hungarian matching twice: first cars with a matching ID, then the rest by distance. Each ID gets one position.
9. Decision: `src/main/decision/src/decision.cpp` publishes `/map_robot_data` every 200 ms. Every 35 ms `pubRadarCmd` sends one queued item: radar command, sentry positions, dart warning, combined ally data, or drone-countered state.
10. Referee link: `src/main/communication/sp_referee/src/main.cpp` loops on `Referee::read()` and `spin_some`. The class uses a serial port, publishes game data such as game status and robot HP, and subscribes to the decision topics to write frames.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/TongjiSuperPower/sp_radar_26/blob/286a4dc847da9c56349be7884ab32e40bf7c7852/README.md) | Install steps, model conversion from .pt to ONNX to TensorRT engine, and the run commands for the main nodes |
| [`src/main/decision/config/decision.yaml`](https://github.com/TongjiSuperPower/sp_radar_26/blob/286a4dc847da9c56349be7884ab32e40bf7c7852/src/main/decision/config/decision.yaml) | Enemy color, tracker noise, gate and ID ownership settings, with long Chinese comments on most of them |
| [`src/main/decision/include/decision.hpp`](https://github.com/TongjiSuperPower/sp_radar_26/blob/286a4dc847da9c56349be7884ab32e40bf7c7852/src/main/decision/include/decision.hpp) | Message types, timers and queues of the decision node, robot and client IDs, and text bytes for operator messages |
| [`src/main/decision/src/decision.cpp`](https://github.com/TongjiSuperPower/sp_radar_26/blob/286a4dc847da9c56349be7884ab32e40bf7c7852/src/main/decision/src/decision.cpp) | `DecisionNode`: topics, send priorities, double-vulnerability timing, dart warnings, combined ally data |
| [`src/main/decision/src/tracker.cpp`](https://github.com/TongjiSuperPower/sp_radar_26/blob/286a4dc847da9c56349be7884ab32e40bf7c7852/src/main/decision/src/tracker.cpp) | Field-map tracker `TrackerManager`: association, ID voting, frozen last positions, diagnostic log. `DECISION_TRACKER_CONFIG` can point it to a test YAML |
| [`src/dart_alertion/`](https://github.com/TongjiSuperPower/sp_radar_26/tree/286a4dc847da9c56349be7884ab32e40bf7c7852/src/dart_alertion) | Dart warning package: image region, contour and flash thresholds in `config/config.yaml`; source not shown. The decision node reads `/dart_gate_status` |
| [`src/main/detection/config/run_detect.yaml`](https://github.com/TongjiSuperPower/sp_radar_26/blob/286a4dc847da9c56349be7884ab32e40bf7c7852/src/main/detection/config/run_detect.yaml) | Model paths, input method, camera matrix, camera-to-LiDAR transform |
| [`src/main/detection/src/`](https://github.com/TongjiSuperPower/sp_radar_26/tree/286a4dc847da9c56349be7884ab32e40bf7c7852/src/main/detection/src) | `Detection` node, `DetectorManager` worker threads, and an image-space box tracker |
| [`src/main/detection/yolo_detection/`](https://github.com/TongjiSuperPower/sp_radar_26/tree/286a4dc847da9c56349be7884ab32e40bf7c7852/src/main/detection/yolo_detection) | TensorRT YOLO inference library (`deploy::DeployDet`) and NVIDIA NMS plugins |
| [`src/main/filter/`](https://github.com/TongjiSuperPower/sp_radar_26/tree/286a4dc847da9c56349be7884ab32e40bf7c7852/src/main/filter) | Point cloud filter node, plus `static_scan` and `pcd_process` for making your own background map |
| [`src/main/relocalization/config/config.yaml`](https://github.com/TongjiSuperPower/sp_radar_26/blob/286a4dc847da9c56349be7884ab32e40bf7c7852/src/main/relocalization/config/config.yaml) | Map PCD path, ICP settings and the starting LiDAR pose for each side |
| [`src/main/locate/configs/locate.yaml`](https://github.com/TongjiSuperPower/sp_radar_26/blob/286a4dc847da9c56349be7884ab32e40bf7c7852/src/main/locate/configs/locate.yaml) | Calibration and enemy color for the fusion node |
| [`src/main/communication/sp_referee/include/`](https://github.com/TongjiSuperPower/sp_radar_26/tree/286a4dc847da9c56349be7884ab32e40bf7c7852/src/main/communication/sp_referee/include) | Packed referee structs (`data.h`), command IDs and CRC tables (`protocol.h`), `Referee` class |
| [`src/main/communication/radar_msgs/msg/`](https://github.com/TongjiSuperPower/sp_radar_26/tree/286a4dc847da9c56349be7884ab32e40bf7c7852/src/main/communication/radar_msgs/msg) | The 19 ROS 2 message files used between nodes; build this package first |
| [`src/calibration/`](https://github.com/TongjiSuperPower/sp_radar_26/tree/286a4dc847da9c56349be7884ab32e40bf7c7852/src/calibration) | Camera capture and calibration, LiDAR-camera calibration, TF broadcast window, PCD transform tool |
| [`src/debug_toolbox/`](https://github.com/TongjiSuperPower/sp_radar_26/tree/286a4dc847da9c56349be7884ab32e40bf7c7852/src/debug_toolbox) | Minimap drawer, image viewer and point cloud debugger |

## To run it on your robot

- Enemy color is set per node: `enemy` in `decision.yaml` and `locate.yaml`, `enemy_color` in `filter.yaml` and `minimap_drawer.yaml`. All are "blue" now. Change all of them for each match.
- `src/main/relocalization/config/config.yaml`: pick the `init_params` line for your side (x, y, z in m, then yaw, pitch, roll in degrees). The active one is `[-1, 7.5, 4, 0, -2, 0.0]` for a blue enemy. Measure your own mounting pose.
- Field map: `RMUC26_national.pcd` is named in both the relocalization config and `filter.yaml`. For another field, scan with `static_scan`, run `pcd_process`, and set `use_static_scan: true` in `filter.yaml`.
- Camera: `src/main/camera/camera_io/configs/camera.yaml` selects `hikrobot_sn` with serial `DA4614038`, exposure 15 ms and gain 23.981199. Enter your own serial number and exposure.
- Calibration: replace `camera_matrix`, `distort_coeffs` and `TUM_camera2lidar` in both `locate.yaml` and `run_detect.yaml`. The tools are in `src/calibration/`; the board there is 10 x 7 with 40 mm spacing.
- LiDAR: put your own Livox broadcast codes in `src/livox_ros2_driver/livox_ros2_driver/config/livox_lidar_config.json`. The two listed codes both have `enable_connect: false`.
- Models: convert the `.pt` files to `.engine` files on your own PC, then set `car_engine_file` and `armor_engine_file` in `run_detect.yaml`. `src/main/camera/config/config.yaml` also holds engine paths.
- University League: `gameStatusCallback` in `decision.cpp` returns early unless `game_type_` is `0x01` (RMUC), so the timed double-vulnerability trigger does not run in other match types.

## Worth reusing

- `src/main/decision/src/tracker.cpp` and `tracker.hpp`: multi-robot map tracker with ID voting. Needs rclcpp, Eigen, yaml-cpp, `radar_msgs`, `hungarian_optimizer.h` and `tools/extended_kalman_filter.hpp`.
- `hungarian_optimizer.h` with `secure_matrix.h` in `src/main/decision/include/`: header-only assignment solver. Needs only Eigen.
- `data.h`, `protocol.h` and `check.h` in `sp_referee/include/`: referee structs, IDs and CRC interface with no ROS types. Check every field against the current protocol manual.
- `DetectorManager::submit_car` and `set_thread` in `detector_manager.cpp`: thread pool that classifies car crops in parallel. Needs OpenCV and the `deploy` TensorRT library.
- `src/main/filter/src/static_scan.cpp`: merges 50 LiDAR frames (`scann_count`) into one PCD file. Needs PCL, yaml-cpp and a `PointCloud2` topic.
- `src/calibration/coordinate_transform/src/main.cpp`: moves and rotates a PCD file. `tvec_and_rvec_YPR` is read as x, y, z, roll, pitch, yaw in radians. Needs PCL, Eigen, yaml-cpp, OpenCV and rclcpp.

## Watch out

- No license is stated for the team's code. The Livox driver files carry MIT headers and the NVIDIA plugin files carry Apache-2.0 headers. Ask the team before reusing their parts.
- `blind_hold_time: -1.0` in `decision.yaml` keeps sending a lost robot's last position with no time limit. The comment reports up to 200 s in testing. Set a positive number of seconds to expire old positions.
- `decision.cpp` listens to `/rmuc/rx/packet_0x0a01` to `0x0a06` for radio-decoded data and the key. The listed tree has message definitions for these but no obvious receiver node.
- Trigger times in `gameStatusCallback` do not match their comments: the code uses 3:45 to 3:35 and 2:35 to 2:25 remaining, while the comments say 3:05 to 2:55 and 2:05 to 1:55.
- LiDAR-box detection (`input_for_method: [1]`) looks unfinished: creation of the publisher in `DetectorManager` is commented out, so the visible code never sends `car_bbox` there. It also accepts a 5 s time mismatch.
- `TUM_camera2lidar` differs between `locate.yaml` and `run_detect.yaml` (read only when `input_for_method` has 1). One is probably out of date. `locate.yaml` also has `debug: true`, which skips the LiDAR-camera time check.
- The README converts `car_12s.pt`, but `run_detect.yaml` loads `car_11s_27.engine` and the camera config names `car_11s.engine`. Fix the names before the first run.
- In `src/main/detection/src/tracker.cpp` the start-up covariance is raised on odd indexes, but velocities sit at indexes 4 to 7. `sigma_m` is 5e-12 with 0.05 in a comment. Review both before use. Visible code calls this tracker only for LiDAR boxes.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
