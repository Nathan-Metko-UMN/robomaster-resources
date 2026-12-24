# Localization and Navigation Handbook: odometry, SLAM, LIO, Nav2 (C-ONE team)

<!-- source: https://github.com/TuxMonkey2004/localization-navigation-handbook -->
<!-- section: autonomy/localization-mapping -->
<!-- about: Full Chinese textbook on robot localization, SLAM, LiDAR-inertial odometry and Nav2, with calibration, tuning and RoboMaster field advice. -->

A 237-page Chinese textbook, version 1.0 (November 2026), by the algorithm group of the RoboMaster team C-ONE for new and advancing members. It runs from basic math to ROS 2 deployment, with exercises in most chapters. This note is based on shortened page text.

[Chinese PDF](https://raw.githubusercontent.com/TuxMonkey2004/localization-navigation-handbook/main/%E5%AE%9A%E4%BD%8D%E4%B8%8E%E5%AF%BC%E8%88%AA%E6%8A%80%E6%9C%AF%E6%96%87%E6%A1%A3.pdf) · [Repo](https://github.com/TuxMonkey2004/localization-navigation-handbook) · 237 pages · C-ONE team (school not stated) · 2027

## Key points

- The book separates three meanings of front end/back end: in SLAM the chain ends in a map and trajectory, in localization it ends in the current pose, and in navigation it ends in a speed command.
- Time sync is called the top cause of LIO that drifts with correct code: a 10 ms stamp error at 2 m/s is 2 cm. Check whether the LiDAR stamps frame start or end, since at 10 Hz that differs by 100 ms.
- Four checks before a calibration goes on the robot: gravity reads 9.81 +/- 0.1 m/s2 at rest, walls stay under 2 cm thick over 20 stacked frames, a loop closes within 5 cm and 1 degree, and points line up with image edges.
- LiDAR-IMU calibration needs rotation about at least two non-parallel axes, over 30 degrees each. Spinning only about the vertical axis leaves part of the answer unobservable.
- FAST-LIO2 updates once per frame (10 Hz) and trusts the IMU for the 100 ms between. Point-LIO updates on every point and can output odometry above 1 kHz, at a higher total cost per frame.
- Tuning method: record a bag, reproduce the fault offline, check data and calibration, then change one parameter and re-measure. Algorithm parameters stay untouched until the data checks pass.
- Cartographer fixes: for double walls, try lowering min_score to 0.5. If the map then tears from false loops, raise min_score and reduce huber_scale. Loops only close if the robot really returns near its old path.
- Nav2 starting values: inflation radius of robot radius plus 0.2-0.4 m and cost scaling factor of 2-5. The map-to-odom transform may jump, but odom-to-base must stay continuous.
- Chapter 23 dissects Z-Localization, the 2026 open-source stack from T-DT (Northeastern University, China): a LiDAR-inertial front end, a factor-graph back end on a prior map, optional UWB and a five-state status machine.
- Match-prep targets: map loop error under 10 cm, field alignment under 5 cm, pose error under 10 cm and 1 degree, 10 of 10 navigation runs without collision, and a 1 hour stress test with hits and occlusion.

## Where to look

| Pages | Topic |
|---|---|
| 17-20 | Overview, front end/back end meanings, book structure |
| 21-36 | Math basics and sensor models |
| 38-59 | Odometry basics, wheel odometry, IMU and error-state Kalman filter |
| 60-83 | LiDAR and visual odometry, sensor fusion, AMCL and relocalization |
| 85-115 | SLAM front end, back end and map types |
| 116-122 | Cartographer 2D SLAM |
| 123-146 | LOAM to FAST-LIO2 and Point-LIO, with formula-to-source table on 145 |
| 148-168 | Nav2, global planning, local planning and control |
| 169-175 | CMU 3D navigation and exploration stack |
| 176-180 | 2D mapping and navigation walkthrough with configs and fault table |
| 181-188 | Z-Localization teardown and comparison with other LIO |
| 189-191 | Research directions: semantic and learned SLAM, multi-sensor fusion |
| 193-200 | ROS 2 practice: colcon, QoS, launch files, TF |
| 201-216 | Calibration, time sync, parameter tuning and troubleshooting |
| 217-221 | Datasets, ATE/RPE metrics and evo commands |
| 222-228 | RoboMaster advice, acceptance targets, 12-month study path |
| 232-237 | Formula sheet and Chinese-English glossary |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
