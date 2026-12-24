# detect_armor_ros2: OpenCV armor plate detection and pose demo for ROS 2 Jazzy (2026)

<!-- source: https://github.com/luomojim/detect_armor_ros2 -->
<!-- section: vision/armor-detection -->
<!-- about: Small ROS 2 Jazzy C++ demo that detects armor plates in a video with OpenCV, solves pose with solvePnP, filters yaw and displays the result in RViz. -->

A small C++17 ROS 2 workspace by GitHub user luomojim (team not stated). It finds armor plates in a video file with classical OpenCV, solves their pose with `solvePnP`, filters yaw, and shows the result in RViz. It is a vision example, not a full auto-aim system.

[Repository](https://github.com/luomojim/detect_armor_ros2) · CMake · 2026 · license: MIT · last change 2026-03-16

## What you need

- Ubuntu 24.04
- ROS 2 Jazzy
- C++17 compiler
- OpenCV 4
- colcon and ament build tools
- RViz 2, started by the launch file
- No camera needed for the demo: it reads the included `armor.mp4`

## Build and run

1. In `src/armor_tracker_ros2/src/main.cpp`, replace the author's absolute video path with the path to `armor.mp4` on your machine.
2. Load ROS 2: `source /opt/ros/jazzy/setup.bash` (use `setup.zsh` for zsh). The README lists this after the build, but a new shell normally needs it first.
3. From the repository root, run `colcon build`.
4. Load the workspace: `source install/setup.bash`, or `source install/setup.zsh` for zsh.
5. Start everything, including RViz: `ros2 launch armor_tracker_ros2 armor_tracker.launch.py`
6. Or start only the detector: `ros2 run armor_tracker_ros2 armor_tracker_node`
7. To print yaw, filtered yaw, pitch and distance in a second terminal: `ros2 run armor_info_subscriber armor_info_subscriber`

## Where things are

| Path | What is there |
|---|---|
| `src/armor_tracker_ros2/src/main.cpp` | Main program logic, the hard-coded video path, and the OpenCV-to-ROS axis conversion |
| `src/armor_tracker_ros2/include/` | Headers for detection, filtering and drawing |
| `src/armor_tracker_ros2/launch/armor_tracker.launch.py` | Starts the detector, subscriber, static transform, robot state publisher and RViz |
| `src/armor_tracker_ros2/asset/armor.mp4` | Default test video |
| `src/armor_tracker_ros2/urdf/armor.urdf` | Armor plate model shown in RViz |
| `src/armor_tracker_ros2/rviz/armor_tracker.rviz` | Saved RViz layout |
| `src/armor_interfaces/` | Custom message package with `ArmorInfo.msg` |
| `src/armor_info_subscriber/` | Example node that reads `/armor_info` and prints the values |
| [`docs/`](https://github.com/luomojim/detect_armor_ros2/tree/main/docs) | Documentation folder; its contents are not described |

## Good to know

- Detection steps: split color channels, threshold, find contours, filter light bars, pair left and right bars, then pass the corner points to `solvePnP`. The README mentions no neural network or armor number recognition.
- Outputs: `/armor_info` (float64 `yaw`, `kf_yaw`, `pitch`, `distance`), `/center` (`PointStamped`, the computed rotation center) and the TF `camera_frame -> armor_frame`. The README does not give units for these values.
- The Kalman filter is described only for yaw, published as `kf_yaw`.
- The README describes video file input only. Live use would need a camera source and your own camera calibration; it does not say where the calibration values are set.
- The launch file assumes the camera sits 1 m above the `map` origin with no rotation. Change this static transform to match your robot.
- Axis conversion from OpenCV to ROS: x = z_cv, y = -x_cv, z = -y_cv.
- The README describes no trajectory compensation, gimbal control, firing logic or serial link to an embedded controller, and gives no accuracy or frame rate figures.
- The `install/` and `log/` build output folders are committed. If the build behaves oddly, delete them and rebuild, since they may hold paths from the author's computer.
- MIT license. Created 2026-02-24, last changed 2026-03-16.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
