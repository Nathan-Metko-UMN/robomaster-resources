# Cartographer source code walkthrough (2D SLAM, Chinese notes)

<!-- source: https://github.com/xuankuzcr/Cartographer_ICRA -->
<!-- section: autonomy/localization-mapping -->
<!-- about: Chinese line-by-line reading of Google Cartographer's 2D SLAM code, from the ROS node down to the pose graph. -->

A 219-page annotated reading of Google's Cartographer and cartographer_ros C++ code, compiled in April 2019 and shared in a RoboMaster AI Challenge localization simulation repository. It is general SLAM study material, not a robot report, and covers the code as it stood around 2019.

[Chinese PDF](https://raw.githubusercontent.com/xuankuzcr/Cartographer_ICRA/master/Cartographer%E6%BA%90%E7%A0%81%E5%88%86%E6%9E%90.pdf) · [Repo](https://github.com/xuankuzcr/Cartographer_ICRA) · 219 pages

## Key points

- Follows the code from the ROS node inward: cartographer_node, then MapBuilderBridge and SensorBridge, then MapBuilder, local SLAM and the pose graph. The first two layers are only wrappers and contain no SLAM algorithm.
- Local SLAM builds submaps from filtered laser scans using Ceres scan matching. Global SLAM then optimizes submap and scan poses together to close loops.
- The pose extrapolator trusts the IMU for rotation and wheel odometry for translation. Without odometry it falls back to velocity estimated from the recent pose queue; it does not use IMU linear velocity.
- The motion filter drops scans that add little information. The limits quoted are 5 s, 0.2 m and 1 degree, so a scan is skipped only while it stays inside all of them.
- Grid resolution is 0.05 m (5 cm) in the settings described, and a new submap grid starts at 100 cells per side. Two active submaps are maintained at the same time.
- IMU and odometry messages are only queued. Arrival of laser range data is what triggers pose prediction, scan matching and submap insertion.
- A constraint is the relative pose between a scan node and a submap. When a submap is finished, constraints are computed against older nodes; optimization runs after a set number of new nodes (optimize_every_n_nodes).
- Online correlative scan matching and landmarks are both off in the configuration files the author read. Landmark support exists in the code, and the author is keen to use it.
- Install tip: the ceres-solver download failed from mainland China, so the author switched to another download link. This should not matter to teams elsewhere.
- Limits: the author admits not following the gravity correction math, skips the scan matcher internals, and marks several pose graph comments as guesses. Check these parts against the official docs.

## Where to look

| Pages | Topic |
|---|---|
| 4-6 | Algorithm summary, installation, running ROS nodes and topics |
| 7-13 | Overall framework, topics and source folder layout |
| 14-36 | cartographer_ros node: startup, topics, services, subscribers |
| 37-70 | MapBuilderBridge and SensorBridge: how sensor messages enter |
| 71-93 | MapBuilder: trajectories, pure localization option, saving and loading state |
| 94-127 | Submaps, 2D probability grid, ray casting updates |
| 128-132 | TrajectoryBuilder interface: local SLAM result callback, sensor types, sensor data functions |
| 133-137 | LocalTrajectoryBuilder2D members and motion filter thresholds |
| 137-156 | Pose extrapolator and IMU tracker: IMU and odometry fusion |
| 156-171 | Scan processing: voxel filter, scan matching, submap insertion |
| 172-182 | Local SLAM wrap-up and sensor data callback flow |
| 183-197 | Global SLAM theory, constraints, pose graph data structures |
| 198-219 | PoseGraph2D functions: adding nodes, computing constraints, sensor data |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
