# HikRobot-camera-MVS-sdk-ROS2: self-contained ROS 2 driver for Hikrobot cameras

<!-- source: https://github.com/YKSilvery/HikRobot-camera-MVS-sdk-ROS2 -->
<!-- section: vision/camera-calibration -->
<!-- about: ROS 2 Humble driver for Hikrobot GigE and USB cameras with bundled MVS SDK 4.6.0, runtime exposure and gain control, and automatic reconnection. -->

A ROS 2 package named `camera` that reads Hikrobot GigE and USB industrial cameras and publishes `/image_raw`. It bundles the MVS SDK 4.6.0 libraries, so no system SDK install is needed. Published by GitHub user YKSilvery; no team, season or robot is named. It covers image capture only, with no auto-aim code.

[Repository](https://github.com/YKSilvery/HikRobot-camera-MVS-sdk-ROS2) · C++ · license: not stated · last change 2025-10-07

## What you need

- Hikrobot GigE or USB industrial camera, or a virtual camera for testing
- Ubuntu 20.04 or 22.04 (recommended by the README)
- ROS 2 Humble or newer
- ROS 2 packages: rclcpp, sensor_msgs, rclcpp_components
- RViz2, which the launch file starts automatically
- MVS SDK 4.6.0, already bundled in `src/camera/third_party`

## Build and run

1. Put the `camera` package (`src/camera` in the repository) in the `src` folder of a ROS 2 workspace, for example `~/ros2_ws/src`.
2. From the workspace root, build with `colcon build --packages-select camera`. The README shows only a `cd` into `src` before this command.
3. Load the environment: `source install/setup.bash`.
4. Connect the camera and close any other program that is using it.
5. Start the driver, FPS monitor and RViz2 together: `ros2 launch camera camera.launch.py`.
6. Set exposure (microseconds) and gain (dB): `ros2 param set /my_node exposure_time 15000.0` and `ros2 param set /my_node gain 3.0`.
7. Switch to color: `ros2 param set /my_node pixel_format "RGB8Packed"`.
8. If RViz2 is blank, set Fixed Frame to `camera` or `map`. To view without RViz2, run `ros2 run rqt_image_view rqt_image_view`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/YKSilvery/HikRobot-camera-MVS-sdk-ROS2/blob/master/README.md) | Chinese README: setup, parameters, pixel formats, troubleshooting |
| [`src/camera/launch/camera.launch.py`](https://github.com/YKSilvery/HikRobot-camera-MVS-sdk-ROS2/blob/master/src/camera/launch/camera.launch.py) | Launch file for the driver, FPS monitor and RViz2 |
| [`src/camera/src/test_node.cpp`](https://github.com/YKSilvery/HikRobot-camera-MVS-sdk-ROS2/blob/master/src/camera/src/test_node.cpp) | Probably the camera driver node, judging by the file list; the README calls the class MyNode |
| [`src/camera/src/image_viewer_node.cpp`](https://github.com/YKSilvery/HikRobot-camera-MVS-sdk-ROS2/blob/master/src/camera/src/image_viewer_node.cpp) | Monitor node: measured FPS, image size and encoding |
| [`src/camera/CMakeLists.txt`](https://github.com/YKSilvery/HikRobot-camera-MVS-sdk-ROS2/blob/master/src/camera/CMakeLists.txt) | Build file; check here how the bundled SDK is linked |
| [`src/camera/package.xml`](https://github.com/YKSilvery/HikRobot-camera-MVS-sdk-ROS2/blob/master/src/camera/package.xml) | ROS 2 package manifest |
| [`src/camera/rviz/camera.rviz`](https://github.com/YKSilvery/HikRobot-camera-MVS-sdk-ROS2/blob/master/src/camera/rviz/camera.rviz) | RViz2 layout showing `/image_raw` |
| [`src/camera/third_party/include/`](https://github.com/YKSilvery/HikRobot-camera-MVS-sdk-ROS2/tree/master/src/camera/third_party/include) | MVS SDK headers, including `MvCameraControl.h` |
| [`src/camera/third_party/lib/64/`](https://github.com/YKSilvery/HikRobot-camera-MVS-sdk-ROS2/tree/master/src/camera/third_party/lib/64) | 64-bit SDK libraries and GigE, USB and frame grabber producers |
| [`src/camera/third_party/lib/32/`](https://github.com/YKSilvery/HikRobot-camera-MVS-sdk-ROS2/tree/master/src/camera/third_party/lib/32) | 32-bit SDK libraries |

## Good to know

- Launch file cannot set parameters, as the author admits. Every start uses the defaults: 1000 fps, 10000 microseconds exposure, 0 dB gain, `Mono8`. Change them with `ros2 param set` or edit the code.
- The default 10000 microsecond (10 ms) exposure is long enough to cap most capture near 100 fps and blur moving targets. Shorten it for auto-aim and raise gain to compensate.
- After a disconnect, the driver stops capture, retries every 2 seconds, then restores the parameters and resumes.
- The driver and the monitor run as composable nodes in one process. The README calls this zero-copy, but it also says image data is copied with `memcpy`. It gives no latency or CPU figures.
- The README says development currently uses a virtual camera and reports no results from a real one. Test exposure, frame rate and reconnection on your own hardware.
- Lists Mono, RGB, BGR, Bayer and YUV formats. A virtual camera may ignore some parameters.
- The README says SDK 4.6.0, but the bundled MVS library files are numbered 4.5.0.1 to 4.6.1.3. Folders are named only `32` and `64`, with no CPU architecture stated. Check the binaries before planning on an ARM computer such as a Jetson.
- The README describes no camera calibration, `camera_info` topic, hardware trigger or way to select one of several cameras.
- No license is stated, and the repository includes Hikrobot SDK binaries. Ask the author before reusing the code. The repository was created on 2025-10-01 and last changed on 2025-10-07.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
