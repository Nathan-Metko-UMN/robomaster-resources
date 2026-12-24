# Adaptive-LIO: LiDAR-IMU odometry for sentry robots on ROS 2 Jazzy (ECUST Origin)

<!-- source: https://github.com/ECUST-Origin-Sentry-Team/Adaptive-LIO -->
<!-- section: autonomy/localization-mapping -->
<!-- about: ROS 2 Jazzy LiDAR-IMU odometry for a RoboMaster sentry with Livox LiDAR, by ECUST Origin; local odometry only, October 2026 rework not robot-tested. -->

Local LiDAR-IMU odometry for a RoboMaster sentry, reworked by the ECUST Origin Sentry Team from the original Adaptive-LIO. It publishes `/odom`, TF and registered point clouds. It has no global localization, navigation or chassis control, and the final October 2026 version had no full bag or robot test.

[Repository](https://github.com/ECUST-Origin-Sentry-Team/Adaptive-LIO) · C++ · Origin (East China University of Science and Technology) · license: not stated · last change 2026-12-11

## What you need

- Ubuntu 24.04
- ROS 2 Jazzy, colcon, rosdep
- C++17 compiler and CMake
- Livox LiDAR (AVIA or Mid-360) with IMU; Velodyne, Ouster, Robosense and Pandar formats are also selectable
- Livox SDK library matching the target machine's architecture
- Ceres 2.x, Eigen, PCL
- glog, gflags, yaml-cpp, OpenCV, SuiteSparse
- rosbag2 with the mcap storage plugin

## Build and run

1. Install ROS 2 Jazzy and the README's apt packages, then clone: `git clone --branch ljb https://github.com/ECUST-Origin-Sentry-Team/Adaptive-LIO.git adalio_ws`
2. In a new terminal with no other ROS workspace sourced: `cd adalio_ws`, then `source /opt/ros/jazzy/setup.bash`
3. Run `sudo rosdep init` if never done, then `rosdep update` and `rosdep install --from-paths src --ignore-src -r -y --rosdistro jazzy`
4. Build: `CMAKE_BUILD_PARALLEL_LEVEL=2 colcon build --symlink-install --packages-up-to adaptive_lio --cmake-args -DBUILD_TESTING=ON`, then `source install/setup.bash`
5. Edit `src/Adaptive-LIO/config/mapping_m.yaml`: LiDAR and IMU topics, `preprocess.lidar_type`, `common.gnorm`, and the mounting transform `common.fusion_aft_to_base_xyzrpy`
6. Live: start the LiDAR driver separately, then `ros2 launch adaptive_lio run.launch.py`. Open `rviz2` yourself; the launch file starts neither.
7. Replay: run `./start_bag_odometry.sh` in one terminal and `./play_bag_163.sh /absolute/path/to/rosbag_directory` in another. Match the topics in the YAML and the script to your bag.
8. Check: look for `init successful` in the log, then `ros2 topic hz /odom` and `ros2 run tf2_ros tf2_echo odom aft_mapped`

## Where things are

| Path | What is there |
|---|---|
| `src/Adaptive-LIO/config/mapping_m.yaml` | Default robot configuration: topics, mounting transform, filter and matching options |
| `src/Adaptive-LIO/src/apps/main_ada.cpp` | ROS node interfaces; the README suggests reading this first |
| `src/Adaptive-LIO/src/lio/lidarodom.cpp` | Per-frame processing: matching, accept or reject, filter update, local map |
| `src/Adaptive-LIO/src/algo/eskf.hpp` | Error-state Kalman filter (ESKF) |
| `src/Adaptive-LIO/src/algo/imu_odom_predictor.h` | IMU odometry predictor, read after the filter |
| `src/Adaptive-LIO/src/apps/imu_odom_output.h` | High-rate odometry output |
| `src/Adaptive-LIO/docs/point_state_contract.md` | Point time and state conventions; use it when migrating older configurations |
| `src/Adaptive-LIO/docs/paper_alignment_report_2026-10-10.md` | Full report on the October 2026 rework and its validation |
| `src/Adaptive-LIO/test/` | Deterministic tests and replay check tools, with a README |
| `src/livox_ros_driver2/` | Livox message types and driver source |
| `start_bag_odometry.sh, play_bag_163.sh` | Start odometry with RViz; replay a recorded bag |
| `benchmark/low_delay_compare/README.md` | Historical low-delay comparison record |

## Good to know

- Two filters run in parallel. The inner ESKF removes motion distortion, matches scans with Ceres and updates the map only from accepted frames. The outer ESKF replays IMU data from the inner state for high-rate `/odom` and TF.
- Not robot-tested in final form: the final R6 code compiled and passed five deterministic test groups on 2026-10-10, but no full bag or robot run followed. The README gives no accuracy figures and says older replay results do not carry over.
- Output is local odometry only. It publishes `odom -> aft_mapped -> base_link` but not `map -> odom`. Nav2 or a relocalization package must supply that transform, and nothing else should publish `odom -> base_link`.
- For another robot, recalibrate `common.fusion_aft_to_base_xyzrpy` and check topics and IMU units. `common.gnorm` is 9.805 and converts g to m/s^2; do not apply it to data already in m/s^2.
- Default topics differ: the README lists device 173 for the YAML, while `play_bag_163.sh` replays device 163. Check both before a replay. No rosbag is included.
- Off by default: second LiDAR fusion, the ScanContext keyframe map, adaptive LiDAR covariance and short IMU hold. The README calls the last two uncalibrated. ScanContext code being present does not mean loop closure works.
- An unrecoverable IMU fault, such as saturation at the configured range, stops both filters and requires a node restart. Plan for this on a match robot.
- `delay_time` defaults to 0.05 s of extra waiting for IMU coverage. The README says 0.0 needs a comparison on the same bag first.
- No license is stated for this repository. The README refers to the upstream chengwei0427/Adaptive-LIO repository and `src/Adaptive-LIO/README.md` for original license terms, so check both before reuse.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
