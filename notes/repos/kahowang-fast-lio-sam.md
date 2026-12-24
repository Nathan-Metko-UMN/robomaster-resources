# FAST_LIO_SAM: LiDAR-inertial SLAM, FAST-LIO2 front end with LIO-SAM back end (2022)

<!-- source: https://github.com/kahowang/FAST_LIO_SAM -->
<!-- section: autonomy/localization-mapping -->
<!-- about: ROS 1 LiDAR-inertial SLAM that adds LIO-SAM's GTSAM optimization, loop closure and GPS constraints to FAST-LIO2; a general project, not specific to RoboMaster. -->

ROS 1 mapping package by Jiahao Wang (kahowang). It moves the GTSAM optimization of LIO-SAM into the FAST-LIO2 code, adding loop closure, GPS constraints and map saving. It is a general SLAM project, not made for a RoboMaster robot, and is shown on recorded datasets.

[Repository](https://github.com/kahowang/FAST_LIO_SAM) · Makefile · license: not stated · last change 2024-01-04

## What you need

- Ubuntu 18.04 with ROS Melodic
- PCL 1.8 or newer
- Eigen 3.3.4 or newer
- GTSAM 4.0.0 or newer (tested on 4.0.0-alpha2)
- GeographicLib (converts GPS coordinates)
- livox_ros_driver (appears in the committed build files, not in the README prerequisites)
- 3D LiDAR and IMU data; the indoor example uses `/velodyne_points` at 10 Hz and `/imu/data` at 400 Hz
- Optional: GPS
- Optional: evo, to plot trajectories

## Build and run

1. Install the libraries listed under needs. The README gives versions but no install commands.
2. Clone into a catkin workspace: `cd YOUR_WORKSPACE/src`, then `git clone https://github.com/kahowang/FAST_LIO_SAM.git`.
3. Build from the workspace root: `cd ..`, then `catkin_make`.
4. Indoor loop closure test: `roslaunch fast_lio_sam mapping_velodyne16.launch`, then `rosbag play T3F2-2021-08-02-15-00-12.bag`. The README links the dataset.
5. Outdoor test with the LIO-SAM walking dataset: `roslaunch fast_lio_sam mapping_velodyne16_lio_sam_dataset.launch`, then `rosbag play walking_dataset.bag`.
6. GPS test with the LIO-SAM park dataset: `roslaunch fast_lio_sam mapping_velodyne16_lio_sam_parking_dataset.launch`, then `rosbag play parking_dataset.bag`.
7. Set `savePCDDirectory`, then save the map, keeping the line break: `rosservice call /save_map "resolution: 0.0 destination: ''"`. Use the same arguments with `/save_pose` for trajectories.
8. Compare trajectories: `evo_traj kitti optimized_pose.txt without_optimized_pose.txt -p`. For the GPS test, compare `gnss_pose.txt` with `optimized_pose.txt`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/kahowang/FAST_LIO_SAM/blob/master/README.md) | Main guide, mixed English and Chinese: prerequisites, build, dataset tests, settings, known problems |
| Update log (.md file with a Chinese name, top level) | List of bug fixes and code changes made after user reports |
| [`README_CSDN.md`](https://github.com/kahowang/FAST_LIO_SAM/blob/master/README_CSDN.md) | Second README; its content was not reviewed for this note |
| [`FAST_LIO_SAM/`](https://github.com/kahowang/FAST_LIO_SAM/tree/master/FAST_LIO_SAM) | The ROS package; holds 1056 of the 1061 listed files |
| [`FAST_LIO_SAM/CMakeLists.txt`](https://github.com/kahowang/FAST_LIO_SAM/blob/master/FAST_LIO_SAM/CMakeLists.txt) | Build definition of the package |
| [`FAST_LIO_SAM/README.md`](https://github.com/kahowang/FAST_LIO_SAM/blob/master/FAST_LIO_SAM/README.md) | README inside the package folder; not reviewed for this note |
| [`FAST_LIO_SAM/LICENSE`](https://github.com/kahowang/FAST_LIO_SAM/blob/master/FAST_LIO_SAM/LICENSE) | License file; read it before reusing code |
| [`FAST_LIO_SAM/Log/`](https://github.com/kahowang/FAST_LIO_SAM/tree/master/FAST_LIO_SAM/Log) | Log text files, `guide.md`, and plotting scripts `plot.py` and `fast_lio_time_log_analysis.m` |
| [`FAST_LIO_SAM/build/`](https://github.com/kahowang/FAST_LIO_SAM/tree/master/FAST_LIO_SAM/build) | Committed CMake output from the author's machine, not source code |

## Good to know

- The optimizer runs inside the FAST-LIO2 code. FAST_LIO_SLAM and FAST_LIO_LC, which the author compares against, attach a separate pose graph module instead.
- Loop closure example settings: 4.0 Hz, 1.5 m search radius, keyframes at least 30 s older, 20 keyframes per submap, ICP fitness threshold 0.3. `recontructKdTree` (spelled this way) controls rebuilding of the map tree.
- Handheld rotation in one place can save many near-identical keyframes. The author saw this make ISAM2 degenerate and odometry diverge on the walking dataset. Tune the keyframe thresholds; a spinning robot may face the same risk.
- GPS constraints cover X, Y and Z, but height is off by default (`useGpsElevation: false`) because GPS height is noisy. A comment says to set `useImuHeadingInitialization` to true with GPS data, though the example shows false.
- Open GPS problems: covariance is not converted to the world frame, and converted coordinates come out as X east, Y north, Z negative down, which the author had not explained.
- The README examples all use Velodyne 16-line launch files. For another LiDAR, expect to change topics and settings; the README does not explain how. The file list given for this note was cut off, so other launch files could not be checked.
- `savePCDDirectory` is a path in your home folder that starts and ends with `/`. Its comment warns that the code deletes and recreates a "LOAM" folder, so keep other files elsewhere. The README gives no accuracy figures or computer requirements.
- GitHub states no license, but `FAST_LIO_SAM/LICENSE` exists. Its terms were not reviewed.
- The stated target is ROS Melodic on Ubuntu 18.04; the README gives no ROS 2 instructions. Last change was 2024-01-04. The library index says a RoboMaster 2025 adaptation is based on this project.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
