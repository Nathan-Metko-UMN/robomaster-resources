# Horizon radar station LiDAR ROS bags, RMUC 2025 southern regional

<!-- source: https://github.com/BreCaspian/ROBOMASTER-2025-LiDAR-ROSBAG -->
<!-- section: vision/datasets -->
<!-- about: Two ROS 1 LiDAR bags (24.1 GB, about 27 minutes) from the RMUC 2025 southern regional, recorded at 10 Hz with a 128-line LeiShen CH128X1; no labels mentioned and no RGB video. -->

Two ROS 1 bags of point clouds recorded at the RMUC 2025 southern regional by the radar station group of Horizon, North China University of Science and Technology. They total 24.1 GB and about 27 minutes, for point cloud recognition, detection and mapping. The repository holds documentation only; the data is downloaded separately.

[Repository](https://github.com/BreCaspian/ROBOMASTER-2025-LiDAR-ROSBAG) · Horizon (North China University of Science and Technology) · 2025 · license: MIT · last change 2025-12-28

## What you need

- ROS 1 with `roscore`, `rosbag` and `rviz` (distribution not stated)
- About 24.1 GB of disk space for both uncompressed bags
- Enough RAM for dense clouds; the README warns of out-of-memory failures
- No LiDAR needed for playback; the recording sensor was a LeiShen CH128X1

## Build and run

1. Download the bags from Hugging Face, dataset `BreCaspian/ROBOMASTER-2025-LiDAR-ROSBAG`, or from the Baidu Netdisk link in the README (extraction code `RMer`).
2. Start the ROS master: `roscore`
3. In another terminal, play a recording: `rosbag play RM-LiDAR-ROSBAG_01.bag` or `rosbag play RM-LiDAR-ROSBAG_02.bag`
4. For closer inspection, play at half speed: `rosbag play -r 0.5 RM-LiDAR-ROSBAG_01.bag`
5. Start `rviz` and set `Fixed Frame` to `CH128X`.
6. In RViz choose Add, By Topic, then PointCloud2 on `/cloudpoints`.
7. Before feeding your own code, downsample the clouds, for example with `VoxelGrid` or `RandomSample`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/BreCaspian/ROBOMASTER-2025-LiDAR-ROSBAG/blob/main/README.md) | Bag details, sensor specifications, playback steps and download links (in Chinese) |
| [`Doc/`](https://github.com/BreCaspian/ROBOMASTER-2025-LiDAR-ROSBAG/tree/main/Doc) | Documentation folder; its contents are not shown in the file list |
| [`CHANGELOG.md`](https://github.com/BreCaspian/ROBOMASTER-2025-LiDAR-ROSBAG/blob/main/CHANGELOG.md) | Change history |
| [`LICENSE`](https://github.com/BreCaspian/ROBOMASTER-2025-LiDAR-ROSBAG/blob/main/LICENSE) | MIT license text |

## Good to know

- Bag 01: 13 min 22 s, 11.2 GB, 8037 messages, recorded May 14 2025 from 14:31. Bag 02: 13 min 59 s, 12.9 GB, 8399 messages, recorded May 15 2025 from 13:31.
- Each bag has one topic, `/cloudpoints` (`sensor_msgs/PointCloud2`). There are no camera, IMU, transform or referee system topics.
- The matching RGB video was corrupted when recording stopped abnormally under heavy device load. Repair attempts failed and it is not released, so camera and LiDAR fusion cannot be tested with this data.
- Listed sensor specifications: 128 lines, about 760,000 points/s, range up to 200 m (about 160 m at 10% reflectivity), accuracy ±3 cm.
- Listed field of view is about 120° horizontal by 25° vertical. Angular resolution is 0.2° horizontal and 0.125° minimum vertical. Rotation was set to 10 Hz.
- The README mentions no labels, ground truth robot positions, sensor mounting pose or calibration. Expect to annotate and register the clouds yourself.
- The bags are in ROS 1 format. The README gives no ROS 2 instructions, so a ROS 2 team would need to convert them.
- No processing or detection code is listed here. The README links the group's separate repository, `BreCaspian/RoboMaster-Lidar-Lab`, as the data source.
- The repository is under the MIT license.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
