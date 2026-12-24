# RoboMaster_vision_Armor: ROS 2 armor plate detector with OpenCV and LeNet-5 (hxfhxy)

<!-- source: https://github.com/hxfhxy/RoboMaster_vision_Armor -->
<!-- section: vision/armor-detection -->
<!-- about: ROS 2 Humble armor plate detector using OpenCV light bar matching, a LeNet-5 number model, PnP and a yaw Kalman filter, with serial output to the gimbal. -->

ROS 2 Humble package that finds armor plates in camera or video frames, computes yaw, pitch and distance with PnP, smooths yaw with a Kalman filter and sends angles to the gimbal over serial. Maintainer is listed as hzy; no team or robot type is named. The README describes no trajectory compensation or firing logic.

[Repository](https://github.com/hxfhxy/RoboMaster_vision_Armor) · C · license: not stated · last change 2026-09-28

## What you need

- ROS 2 Humble
- OpenCV 4.5 or newer, including its DNN module
- Eigen3
- ROS packages: rclcpp, sensor_msgs, std_msgs, cv_bridge; the README also lists `opencv_viz`
- Camera: Galaxy (Daheng) industrial camera, USB V4L2 camera, or MindVision camera through the `mindvision_camera` package
- Or an MP4 file instead of a camera
- Embedded controller on `/dev/ttyACM0`, 115200 baud, 8 data bits, 1 stop bit, no parity

## Build and run

1. Install the ROS packages: `sudo apt-get install ros-humble-sensor-msgs ros-humble-cv-bridge`. For other missing packages run `rosdep install --from-paths src -y --ignore-src`.
2. From the repository root, build with `colcon build --packages-select armor_detector`, or `colcon build` for the whole workspace.
3. Load the workspace: `source install/setup.bash`.
4. Test on a video: `ros2 launch armor_detector armor_camera_launch.py video_path:=/path/to/video.mp4`.
5. Run with a Galaxy camera: `ros2 launch armor_detector armor_launch_galaxy.py`.
6. Or start the nodes in two terminals: `ros2 run armor_detector camera_node` and `ros2 run armor_detector detect_node`.
7. Check results with `ros2 topic echo /armor/target`; view images with `ros2 run rqt_image_view rqt_image_view`.
8. If a device fails to open, check that `/dev/ttyACM0` exists and is not in use; for USB cameras run `sudo chmod 666 /dev/video*`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/hxfhxy/RoboMaster_vision_Armor/blob/main/README.md) | Setup, message definition, serial structs, tuning notes (Chinese) |
| [`src/`](https://github.com/hxfhxy/RoboMaster_vision_Armor/tree/main/src) | All source code. The files below are named in the README; their exact subfolders were not listed |
| `armor_detector_preprocess.cpp` | HSV segmentation, morphology, binarization |
| `armor_detector_lightbar.cpp` | Contour search and light bar checks by aspect ratio and area |
| `armor_detector_matching.cpp` | Pairs light bars into candidate armor plates and validates them |
| `armor_detector_core.cpp` | Number recognition or plate classification, PnP pose, angle and distance |
| `armor_detector_tracking.cpp` | Kalman filter on yaw, target tracking and lifetime |
| `armor_detector_visualization.cpp` | Draws light bars, plate boxes, axes and PnP results |
| `armor_detector.cpp` | Where the README says to edit HSV thresholds, morphology kernel and binarization threshold |
| `kalman_filter.hpp` | Process noise Q and measurement noise R |
| `ArmorTarget.msg` | Output message: detected flag, yaw, pitch, filtered yaw, distance, plate center in pixels |

## Good to know

- Serial input is two floats, current gimbal yaw and pitch in degrees. Output is two floats, target yaw and pitch in degrees. The README shows no frame header, checksum, detected flag or fire command, so check the code before writing the embedded side.
- `camera_node` publishes `/armor/image_raw` on a 30 ms period, about 33 frames per second at most. `detect_node` publishes `/armor/target`. Distance is in millimeters.
- The Kalman filter is described only for yaw. The README mentions no target motion prediction, muzzle speed input or gravity compensation, so expect to add these for shooting at moving or distant targets.
- The LeNet-5 number model is pre-trained by Chengfu Zou, from the Number-Classifier-for-RoboMaster repository. The framework follows Chen Jun's rm_vision and rm_auto_aim, which are worth comparing before choosing this one.
- Camera support is unclear. The driver table omits Galaxy, and no Galaxy SDK setup is given. It says the default detector does not link the MindVision SDK, but the CMake excerpt shows `ARMOR_DETECTOR_USE_MVSDK` set to ON.
- The README passes `-DARMOR_DETECTOR_USE_MVSDK=ON` straight to `colcon build`. colcon normally needs `--cmake-args` before such options, so the command probably fails as written.
- Camera calibration is not explained, although PnP depends on it. Find and replace the camera matrix, distortion values and plate dimensions in the code for your own camera.
- No accuracy, frame rate, latency or range results are given, and no test computer is named. Thresholds are edited in source files, so tuning means rebuilding.
- The README states Apache-2.0, but GitHub detects no license and the top level has no LICENSE file. Confirm terms with the author, and check the number model's license separately.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
