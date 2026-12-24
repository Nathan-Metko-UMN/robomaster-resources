# small_dlio: Livox MID-360 LiDAR-inertial SLAM with loop closure, team not known, 2026

<!-- source: https://github.com/FG-static/small_dlio -->
<!-- section: autonomy/localization-mapping -->
<!-- about: Experimental ROS 2 Jazzy LiDAR-inertial SLAM for the Livox MID-360, with optional loop closure and a back end that also accepts FAST-LIO output. -->

ROS 2 Jazzy package that estimates robot pose and builds a point cloud map from a Livox MID-360 LiDAR and an IMU. A small odometry front end can run alone or with a loop closure and pose graph back end. By GitHub user FG-static; the README calls it experimental.

[Repository](https://github.com/FG-static/small_dlio) · C++ · 2026 · license: not stated · last change 2026-07-16

## What you need

- Livox MID-360 LiDAR, plus IMU data on `/livox/imu`
- Ubuntu 24.04
- ROS 2 Jazzy with colcon
- `livox_ros_driver2` (point clouds arrive as its `CustomMsg` type)
- `small_gicp` for scan matching
- g2o for pose graph optimization
- PCL, Eigen3, OpenCV, OpenMP
- Optional: a separate FAST-LIO install, if used as the front end

## Build and run

1. Edit `quick_source.sh`: replace the `/home/goose/...` paths with your own Livox driver workspace and this repository's `install/setup.bash`.
2. First build: source `/opt/ros/jazzy/setup.bash` and the Livox workspace setup file, then run `colcon build --packages-select dlio --event-handlers console_direct+` in the repository root.
3. In each new terminal, run `source quick_source.sh` from the repository root.
4. Odometry and map only: `ros2 launch dlio full.launch.py rviz:=true backend:=false`
5. With loop closure and pose graph: `ros2 launch dlio full.launch.py rviz:=true backend:=true`
6. For a recorded bag, add `use_sim_time:=true` to the launch and play the bag with `--clock`. Remap its topics to `/livox/lidar` and `/livox/imu` if the names differ.
7. With FAST-LIO publishing `/Odometry` and `/cloud_registered_body`: `ros2 launch dlio fastlio_backend.launch.py backend:=true accumulator:=true`. Start FAST-LIO with `use_sim_time:=true`; this launch sets it by default.
8. Save the map as PCD: `ros2 service call /save_map std_srvs/srv/Trigger {}`. First change `map_save_path` in `config.yaml`; its default is under `/home/goose/`.

## Where things are

| Path | What is there |
|---|---|
| [`quick_source.sh`](https://github.com/FG-static/small_dlio/blob/main/quick_source.sh) | Environment setup script with hard-coded paths; edit first |
| `src/dlio/config/config.yaml` | Front end and map settings: scan accumulation, body exclusion box, submap mode, GICP limits, observer gains |
| `src/dlio/config/backend.yaml` | Loop closure and pose graph settings: thresholds, edge weights, frames |
| `src/dlio/launch/full.launch.py` | Starts the built-in front end and map, with optional back end |
| `src/dlio/launch/fastlio_backend.launch.py` | Starts the map and back end for an external FAST-LIO |
| `src/dlio/src/odom_node.cpp` | LiDAR-inertial odometry node |
| `src/dlio/src/map_node.cpp` | Global map rebuild and PCD saving |
| `src/dlio/src/loop_detector_node.cpp` | Loop detection node |
| `src/dlio/src/pose_graph.cpp` | Pose graph code (g2o) |
| `src/dlio/src/fastlio_keyframe_bridge.cpp` | Converts FAST-LIO odometry and clouds to this project's keyframes |
| `src/dlio/msg/` | Keyframe and optimized keyframe message definitions |
| `src/dlio/third_party/lidar_iris/` | Bundled LiDAR-Iris code |

## Good to know

- No accuracy, CPU load or latency figures are given, so the GitHub description's claim of being faster and lighter is not backed by numbers in the README. No robot type or onboard computer is named.
- Pose graph corrections never go back into the odometry. They reach the rest of the system through the `map->odom` transform, republished at 20 Hz by default, while `odom->body` stays locally continuous. Read poses in the `map` frame for global position.
- The front end matches against at most the latest 20 keyframes by default (`recent_window`). This avoids snapping to old, similar-looking areas, but drift is only corrected when the back end closes a loop. `spatial_knn` searches the full history and can mismatch.
- Loop candidates come from LiDAR-Iris and Cart Context, then GICP checks them. False loops can still occur in repetitive places such as garages and long corridors.
- By default a loop closure corrects only x, y and yaw and keeps the front end's z, roll and pitch. Set `pgo_loop_measurement_mode` to `full_se3` for a full 6-axis correction.
- For another robot, set the `keyframe_exclusion_min_*` and `keyframe_exclusion_max_*` box in `config.yaml` so points on the chassis and sensor mount are removed.
- If the map jumps after optimization, the README suggests lowering `loop_iris_distance_thresh`, disabling `pgo_loop_info_dynamic_enable`, and checking that optimized keyframe ids match the raw ids.
- The README describes mapping and odometry only. It does not mention navigation, path planning or relocalizing in a previously saved map. The test bag it refers to is a local file on the author's machine.
- No license is stated, so ask the author about reuse terms. The README's directory tree puts `livox_scan_accumulator.py` in `tools/`, but the top-level listing has no such folder; check this before using `accumulator:=true`.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
