# Thornbots ARC 2026 sentry ROS 2 package: robot model, target tracking, control board link

<!-- source: https://github.com/Thornbots/thornbots_pkg -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: Known problems and fixes from the issue threads of Thornbots/thornbots_pkg. -->

C++ ROS 2 nodes linking a Jetson to the control board: URDF and meshes, odometry, armor target selection, EKF tracker. Uses an RPLIDAR A2M8; AMCL and slam_toolbox live in a sister repo. Some latency and noise values are unmeasured.

[Repository](https://github.com/Thornbots/thornbots_pkg) · C++ · Thornbots (Rose-Hulman Institute of Technology) · 2026 · license: Apache-2.0 · last change 2026-12-13

## Known problems and fixes

- **Python (rclpy) vision nodes handle about 60 Hz detections on the Orin. Should they move to C++?** The plan is to measure first: log callback time and detection to CVTarget latency under a real 60 Hz load, and stop if the chain is not the bottleneck. Measurement was split into issue #2 and comes before any port. No results in the thread. ([issue 1](https://github.com/Thornbots/thornbots_pkg/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
