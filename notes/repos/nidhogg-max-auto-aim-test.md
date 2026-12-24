# Auto_aim_test: ROS2 Humble armor plate auto-aim based on Chen Jun's stack, 2024 version

<!-- source: https://github.com/Nidhogg-max/Auto_aim_test -->
<!-- section: vision/auto-aim -->
<!-- about: Modified copy of Chen Jun's ROS2 Humble auto-aim with armor plate detection, ONNX number classifier, PnP pose, EKF tracking and a Hikrobot camera driver. -->

Auto-aim software that finds armor plates in a camera image, reads their number, solves 3D pose and tracks the target with an EKF. Nidhogg-max modified it from Chen Jun's open-source rm_auto_aim. It outputs target state; the README does not describe trajectory or firing control.

[Repository](https://github.com/Nidhogg-max/Auto_aim_test) · C · 2024 · license: MIT · last change 2026-05-08

## What you need

- Ubuntu 22.04
- ROS2 Humble
- colcon and ament_cmake
- OpenCV
- Eigen3
- tf2
- Hikrobot camera, if the included `ros2-hik-camera` driver is used (model not stated)

## Build and run

1. Clone the repository into `~/ros2_ws/src`. The README's clone address is a placeholder, so use `https://github.com/Nidhogg-max/Auto_aim_test`.
2. From `~/ros2_ws`, install dependencies: `rosdep install --from-paths src --ignore-src -r -y`
3. Build: `colcon build --symlink-install --packages-up-to auto_aim_bringup`. If that package is not found, look for the real launch package in `rm_vision/`.
4. Set `detect_color` (0 red, 1 blue), `binary_thres` and the tracker values in the `config` folders and launch files.
5. Load the workspace: `source install/setup.bash`
6. Start: `ros2 launch auto_aim_bringup bringup.launch.py`
7. To debug, set `debug:=true` at launch and open RViz to see the binary image, number crops, annotated result and 3D markers.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Nidhogg-max/Auto_aim_test/blob/master/README.md) | Chinese overview: pipeline stages, build commands and main parameters |
| [`rm_auto_aim/`](https://github.com/Nidhogg-max/Auto_aim_test/tree/master/rm_auto_aim) | Main auto-aim code; the README lists `armor_detector`, `armor_tracker` and `auto_aim_interfaces` here |
| [`rm_vision/`](https://github.com/Nidhogg-max/Auto_aim_test/tree/master/rm_vision) | Launch files and parameter configuration, according to the README |
| [`ros2-hik-camera/`](https://github.com/Nidhogg-max/Auto_aim_test/tree/master/ros2-hik-camera) | Hikrobot camera driver for ROS2 |
| [`rm_gimbal_description/`](https://github.com/Nidhogg-max/Auto_aim_test/tree/master/rm_gimbal_description) | Gimbal description package, judging by its name; the README does not explain it |
| [`LICENSE`](https://github.com/Nidhogg-max/Auto_aim_test/blob/master/LICENSE) | MIT license text |

## Good to know

- Detection thresholds a grayscale image, filters light bars by shape, compares red and blue channel sums for color, then pairs bars by distance, length ratio and tilt.
- Numbers are read by a small MLP network in ONNX format after a perspective transform and Otsu threshold. Pose comes from OpenCV `SOLVEPNP_IPPE` on the four plate corners.
- The EKF assumes constant linear velocity and estimates position, velocity and plate rotation radius. Tracker states are LOST, DETECTING, TRACKING and TEMP_LOST, and it handles jumps between plates on a rotating target.
- It handles targets with 4 plates (standard), 2 plates (listed for balancing infantry and sentry) and 3 plates (outpost).
- Listed defaults: `binary_thres` 160, `detect_color` red, `classifier_threshold` 0.7, `tracker.max_match_distance` 0.15 m, `ekf.sigma2_q_xyz` 20.0.
- The README is inconsistent about the launch package: commands use `auto_aim_bringup`, but its layout lists `rm_vision`, which is a separate top-level folder. Check package names before building.
- The README gives no accuracy, frame rate or latency figures, no computer or camera model, and no steps for camera calibration or the link to the embedded controller.
- The README does not list what was changed from Chen Jun's original (`https://github.com/chenjunnn/rm_auto_aim`). Compare the two before choosing this copy.
- The repository is MIT licensed. The team is not stated.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
