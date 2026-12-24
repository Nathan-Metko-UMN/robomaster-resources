# ROS1 Noetic driver for RoboMaster S1 and EP

<!-- source: https://github.com/jukindle/robomaster_ros -->
<!-- section: s1-ep/ros -->
<!-- about: Known problems and fixes from the issue threads of jukindle/robomaster_ros. -->

Python driver built on DJI's official SDK, developed on ROS Noetic. Launch files cover the driver, Xbox controller teleop and an rviz view with the camera image. Works over WiFi; the S1 must be rooted first.

[Repository](https://github.com/jukindle/robomaster_ros) · Python · license: Apache-2.0 · last change 2022-12-24

## Known problems and fixes

- **ROS 1 Noetic driver cannot find the RoboMaster robot from WSL2 on Windows 11** Owner never tested WSL2 and suspects its isolated network; try a real Ubuntu machine. Also, a consumer S1 does not expose the API unless rooted, while the EP does. Suggested, not confirmed. ([issue 3](https://github.com/jukindle/robomaster_ros/issues/3))
- **Is there an EP URDF in this ROS 1 package?** No, only the S1. The owner cut a Sketchfab S1 mesh into parts with Meshlab and wrote the URDF by hand. He found no EP 3D model but thinks the base is equivalent, so an end-effector model could be added to it. ([issue 2](https://github.com/jukindle/robomaster_ros/issues/2))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
