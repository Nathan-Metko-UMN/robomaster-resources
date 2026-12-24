# Radar station open-source report, Changkong Yufeng (NUAA), RM2022

<!-- source: https://bbs.robomaster.com/wiki/4577/9107 -->
<!-- section: vision/radar -->
<!-- about: NUAA's 2022 radar station: LiDAR-camera positioning, two-stage YOLOv5 detection, calibration steps, operator UI and measured accuracy, with a code link. -->

Open-source report on the 2022 RMUC radar station of team Changkong Yufeng, Nanjing University of Aeronautics and Astronautics. Covers hardware, ROS software, positioning math, neural networks and operator UI. It relies on 2022 rules and serial protocol V1.3, so check both against the current season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202209/24/105128vy1l24z4uuu2envy.attach/%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/wiki/4577/9107) · 28 pages · Changkong Yufeng, Nanjing University of Aeronautics and Astronautics (NUAA) · 2022

## Key points

- Hardware: 5.7 kg with cables, 700 x 700 x 1450 mm, on an ordinary camera tripod with slide rail and ball heads. Two MV-SUA134GC-T industrial cameras (8 mm lenses) split the field, a RealSense D435i gives the operator a wide view, and one Livox Mid-70 LiDAR supplies depth.
- Setup aids: a custom base holds the referee system modules and battery to speed up inspection and entry. Adapter plates join M3 sensor holes to camera screws, and a red-dot sight helps aim the station because the two cameras leave little spare field of view.
- Positioning: LiDAR points are projected into the image, a depth statistic is taken inside each robot's box, and the pixel plus depth is back-projected to field coordinates. LiDAR distance stands in for true camera-axis depth, which the team found accurate enough.
- Calibration: camera intrinsics come from the ROS camera_calibration package. LiDAR-camera extrinsics start with Livox's manual tool, then are refined with HKU's targetless livox_camera_calib, because hand-picked corners were not precise enough.
- Match setup: in the 3-minute setup period the radar crew drags four known field points per camera, and solvePnPRansac gives the pose. Each camera is solved separately to avoid stacking transform errors, and points are saved live so a node restart does not lose them.
- Detection: two YOLOv5s networks run on TensorRT. The first (640 x 640) finds red and blue robots, the second (128 x 128) reads armor numbers. Batching 8 crops made stage two over twice as fast in most scenes, so it adds only about 15% to inference time.
- Data: about 15,000 robot images and 3,000 armor images from DJI ROCO, a community dataset site and their own footage. They hand-labeled a small part, trained, let the model label more, then corrected and retrained.
- Accuracy: robot positions are within 2 m, with the map updating over 10 times per second against a 10 Hz link limit. Wrong detections and bad depth are the main error sources; a fix comparing consecutive frames was still in testing.
- Help for other robots: radar-only cueing put the sentry's aim within 1 m of a target, but it was not tested together with the sentry's own auto-aim. Hero ranging error was within 1.5 m, or about 1 m after adding a fixed offset measured before each match.
- Operator UI (Qt5): live video, minimap with zones flashing at 3 Hz when enemies enter, five-level event log, health bars, and dart replay. The replay records while the dart gate is open and plays three times after it closes, so the operator can correct aim.
- Unsolved bug: on Ubuntu 18.04 the UI slowed after about 30 seconds and then froze. Moving to Ubuntu 20.04 with no code change removed the problem, and the team did not know why.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Main specs and sensor models |
| 5-8 | Tripod, sensors, adapter plates, red-dot sight |
| 8-10 | Software stack, flow chart, main functions |
| 10-11 | Calibration and referee serial link |
| 11-14 | Projection math and how each parameter is obtained |
| 14-18 | Datasets, labeling loop, two-stage network |
| 18-19 | Accuracy, speed, known problems |
| 19-23 | Operator UI, minimap alerts, dart replay, health bars |
| 23-25 | Camera pose setup before a match |
| 26-27 | Code repository link and references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
