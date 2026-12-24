# Changkong Yufeng (NUAA) RM2022 Radar Station: Livox LiDAR and Camera Fusion Report

<!-- source: https://bbs.robomaster.com/article/9103 -->
<!-- section: vision/radar -->
<!-- about: How NUAA's RM2022 radar station fuses a Livox Mid-70 with cameras to locate robots, cue the sentry and range hero lob shots. -->

Open-source report from Nanjing University of Aeronautics and Astronautics on its RoboMaster 2022 radar station, which fuses a Livox Mid-70 LiDAR with two industrial cameras to locate robots. It dates from September 2022, so check the field and radar rules against the current season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202209/23/193800yw0bnvhii9yr9hcc.attach/livox%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A%20.pdf) · [Forum post](https://bbs.robomaster.com/article/9103) · 13 pages · Changkong Yufeng, Nanjing University of Aeronautics and Astronautics · 2022

## Key points

- Sensors: one Livox Mid-70 LiDAR, left and right MV-SUA134GC-T cameras with 8 mm lenses, and a RealSense D435i as a top camera that is not used in the position solution.
- Software: ROS on Ubuntu 20.04, split into driver, data processing, function logic and display layers. It uses YOLOv5 6.0 through TensorRT (tensorrtx), CUDA 10.2 and OpenCV 4.5.4. Code: github.com/nuaa-rm/radar_station2022
- Minimap positions come from back-projecting a detected pixel to field coordinates, using camera intrinsics, camera pose and LiDAR depth. The LiDAR distance stands in for camera-axis depth; the team found this accurate enough.
- Camera pose is solved in the 3-minute setup period: the operator clicks 4 preselected field points whose coordinates come from the rule manual, and OpenCV solvePnPRansac returns rotation and translation.
- LiDAR-camera calibration has two stages. Livox's manual corner-clicking tool gives a first result limited by few images and click error; HKU's targetless livox_camera_calib then refines it automatically.
- A long LiDAR integration time gives denser clouds but slows the message rate. The team instead keeps a queue of recent clouds and drops the oldest when it is full.
- Depth lookup starts with the newest depth image inside the robot's detection box and steps back to older ones until it finds points. The statistic used to get the distance depends on the number of points.
- Sentry cueing: the radar station sends the relative position of the nearest enemy. With the sentry's own auto-aim off, aim error was within 1 m, enough to point the gimbal before auto-aim takes over.
- Admitted gap: radar cueing and the sentry's own auto-aim were never tested together. The team expects the sentry may wrongly rely on cueing alone.
- Hero lob-shot ranging to the outpost had up to 1.5 m error, too much for the drop compensation. A fixed offset measured before each match kept it mostly within 1 m, which the hero's program accepts.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Project goals and sensor list |
| 4 | Software layers, dependencies and flow chart |
| 5-7 | Projection and back-projection math for the minimap |
| 7-8 | Camera intrinsic calibration and pre-match pose solving |
| 8 | LiDAR-camera joint calibration tools |
| 9 | Point cloud queue, depth images and depth lookup |
| 9-10 | Sentry aiming assistance and its accuracy |
| 10 | Hero distance measurement and offset correction |
| 11-12 | Code repository and references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
