# PolySTAR 2023 computer vision workspace (ROS, darknet, DeepStream on Jetson)

<!-- source: https://github.com/PolySTAR-mtl/robomaster-2023-cv -->
<!-- section: vision/auto-aim -->
<!-- about: Known problems and fixes from the issue threads of PolySTAR-mtl/robomaster-2023-cv. -->

ROS Melodic/Noetic workspace for robot detection, plus dataset preprocessing and darknet training scripts. Runs on a Jetson through DeepStream. Includes systemd services for autostart and recording. The datasets section is still a TODO.

[Repository](https://github.com/PolySTAR-mtl/robomaster-2023-cv) · C · PolySTAR (Polytechnique Montréal) · 2023 · license: not stated · last change 2023-10-16

## Known problems and fixes

- **How to fuse wheel speed, IMU and turret feedback into a robot position?** Suggested: the ROS robot_localization package, which has a configurable EKF for any number of sensors. A custom node must first convert the serial messages to nav_msgs/Odometry and sensor_msgs/IMU. ([issue 9](https://github.com/PolySTAR-mtl/robomaster-2023-cv/issues/9))
- **What do the HP fields hold in the Game status message (0x01) when a robot is absent, e.g. hero or sentry in 1v1?** Treat them as undefined. The team said it depends on the referee system and that the CV side ignores those values anyway. ([issue 2](https://github.com/PolySTAR-mtl/robomaster-2023-cv/issues/2))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
