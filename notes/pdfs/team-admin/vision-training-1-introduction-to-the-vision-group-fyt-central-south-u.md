# Vision Training 1: Introduction to the Vision Group, FYT, Central South University (2024)

<!-- source: https://github.com/CSU-FYT-Vision/Vision-Tutorial -->
<!-- section: team-admin/training -->
<!-- about: Intro slides for new vision members at FYT, Central South University: project pipelines, hardware, software stack, training stages and entry test. -->

Opening slides of the FYT vision group's training course for new members in the 2024 season, from Central South University. They outline the group's projects, hardware, software stack, training stages and entry test. It is an overview without code, test results or derivations.

[Chinese PDF](https://raw.githubusercontent.com/CSU-FYT-Vision/Vision-Tutorial/main/%E8%A7%86%E8%A7%89%E5%9F%B9%E8%AE%AD1-%E8%A7%86%E8%A7%89%E7%BB%84%E4%BB%8B%E7%BB%8D.pdf) · [Repo](https://github.com/CSU-FYT-Vision/Vision-Tutorial) · 18 pages · FYT, Central South University · 2024

## Key points

- Auto-aim finds armor plate light bars with classical image processing, chosen for speed, and uses a small neural network only to classify the plate. An extended Kalman filter then predicts target motion.
- Both auto-aim and the power rune code correct for projectile drop with a parabolic trajectory model, then send pitch and yaw angles to the embedded controller.
- Power rune detection is also classical, because a rule update left the team without a dataset. Least squares fits the rune's motion function, which gives its position a set time ahead.
- Sentry navigation: FAST-LIO2 for LiDAR-inertial odometry and mapping, ICP point cloud matching for relocalization, and ROS2 Nav2 for path planning. Decision making with BehaviorTree.CPP was listed as unfinished.
- The radar station detects robots with YOLOv7, locates them on the map with PnP plus stereo vision, and sends the coordinates to the referee system for map marking.
- Onboard computers: Beelink SER6 Pro (Ryzen 7 7735HS, 16 GB), Intel NUC11 (i7-1165G7, 8 GB) and Nvidia Jetson NX (21 TOPS, 8 GB shared memory). Sensors: Livox MID-360, OAK-D Pro and Daheng Mercury II industrial cameras.
- All projects run on ROS2 Humble and Ubuntu 22.04, built with CMake. Main libraries are OpenCV, Eigen, G2O and Ceres (pose optimization and curve fitting), PyTorch, Docker and fmt.
- Training has four stages: Linux, C++ and git; OpenCV and vision theory; ROS2 nodes and launch files; then model training and deployment. Practical projects follow stage two and, over winter break, stage four.
- Entry test for second-year students: train any detector on a supplied dataset, speed it up with TensorRT or OpenVINO, run it on a given video and publish detections to a ROS2 topic. Scoring covers accuracy and speed.
- The group recruits about 20 to 30 people each year and only 3 or 4 stay, a useful reference when planning recruiting numbers.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Vision group tasks, structure and retention |
| 6 | Auto-aim pipeline |
| 7-8 | Power rune algorithm |
| 9 | Sentry localization and navigation |
| 10 | Radar station |
| 12-13 | Onboard computers and sensors |
| 14-15 | Development environment and libraries |
| 17 | Training stages |
| 18 | Entry test |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
