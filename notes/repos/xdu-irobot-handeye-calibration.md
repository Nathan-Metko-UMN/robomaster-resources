# handeye_calibration: ROS 2 hand-eye calibration workspace, IRobot (Xidian University)

<!-- source: https://github.com/XDU-IRobot/handeye_calibration -->
<!-- section: vision/camera-calibration -->
<!-- about: ROS 2 Humble workspace that finds the camera pose relative to the end effector from chessboard images and serial IMU orientation, using OpenCV hand-eye solvers. -->

ROS 2 Humble workspace from IRobot (Xidian University) that finds the camera pose relative to the end effector. It covers camera capture, chessboard detection, a serial IMU pose reader, sample recording and an OpenCV solver. No target robot or accuracy result is stated.

[Repository](https://github.com/XDU-IRobot/handeye_calibration) · C · IRobot (Xidian University) · license: not stated · last change 2025-11-30

## What you need

- Ubuntu 22.04 with ROS 2 Humble
- ROS packages: rclpy, tf2-ros, cv-bridge, image-geometry, rclcpp-components
- Python: `opencv-python`, `numpy`, `python3-serial`
- Daheng industrial camera with the vendor SDK, or a Video4Linux USB camera
- Serial IMU on `/dev/ttyACM0`, 115200 baud, custom 25-byte frame with a quaternion
- Chessboard; defaults are 8 x 6 inner corners and 0.025 m squares
- Camera intrinsics in a `camera_info.yaml` file or on a CameraInfo topic

## Build and run

1. Install the ROS and Python dependencies, plus the Daheng SDK if used. Put the packages in `~/easy_handeye2_ws/src`, run `colcon build`, then `source install/setup.bash`.
2. Start the camera: `ros2 launch rmos_cam cam.launch.py camera_type:=usb` (or `daheng`). For Daheng, `LD_LIBRARY_PATH` must include the SDK.
3. Start detection: `ros2 run my_robot_driver chessboard_detector --ros-args -p image_topic:=<topic> -p camera_info_yaml:=<file> -p square_size:=0.025`. Set the board size to match yours.
4. Check the corners: `ros2 run rqt_image_view rqt_image_view /chessboard/debug_image`.
5. Start the IMU pose: `ros2 run my_robot_driver robot_tf_publisher`. Verify with `ros2 run tf2_ros tf2_echo robot_base_frame robot_effector_frame`.
6. From the workspace root, run `python3 src/handeye_sampler.py`. Wait for "Transforms stable", type `save`, and repeat for at least 10 varied poses. Type `quit` to finish.
7. Solve: `python3 handeye_solver.py --input handeye_samples.json --method park --save-yaml effector_to_camera.json`. The README omits the `src/` prefix here, so adjust the paths.
8. Add the resulting translation and quaternion to the robot TF tree, or publish them with `static_transform_publisher`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/XDU-IRobot/handeye_calibration/blob/main/README.md) | Setup, node parameters, workflow and troubleshooting, in Chinese |
| [`my_robot_driver/`](https://github.com/XDU-IRobot/handeye_calibration/tree/main/my_robot_driver) | ROS 2 package with the chessboard detector and the serial IMU TF publisher |
| `my_robot_driver/robot_tf_publisher.py` | IMU reader as named in the README; serial port and SOF/EOF markers are set here |
| `my_robot_driver/scripts/imu_frame_inspector.py` | Debug tool that shows raw quaternions and incremental angles from the IMU |
| [`rmos_cam/`](https://github.com/XDU-IRobot/handeye_calibration/tree/main/rmos_cam) | Component-based camera drivers for Daheng and USB cameras |
| [`handeye_sampler.py`](https://github.com/XDU-IRobot/handeye_calibration/blob/main/handeye_sampler.py) | Watches both TF transforms and saves stable pose pairs to JSON |
| [`handeye_solver.py`](https://github.com/XDU-IRobot/handeye_calibration/blob/main/handeye_solver.py) | Runs the OpenCV hand-eye solver and exports the result |
| [`handeye_samples_viz.py`](https://github.com/XDU-IRobot/handeye_calibration/blob/main/handeye_samples_viz.py) | Plots the saved samples to check pose coverage |

## Good to know

- The IMU node publishes rotation only; end effector translation defaults to zero. If your camera mount also translates relative to the base, you need another pose source.
- The IMU node hard-codes one mounting: pitch and yaw are negated, with a 135 degree yaw offset and a 180 degree roll flip. Change this for another robot.
- Default frame names differ in the README: the IMU node publishes `robot_base_frame` and `robot_effector_frame`, while the sampler expects `robot_base` and `robot_effector`. Override the sampler's `base_frame` and `effector_frame` parameters if so.
- Camera topics may not match: the detector listens on `/image_raw`, but the cameras publish `/daheng_node/image_raw` or `/usb_node/image_raw`. Set `image_topic` or remap.
- Daheng settings are said to come from `rmos_bringup/config/daheng_node.yaml`, but no `rmos_bringup` folder appears at the top level of this repository.
- The solver offers `tsai` (default), `park`, `horaud` and `andreff` through `cv2.calibrateHandEye`. Fewer than 3 samples gives an error, and poses that are too similar give unstable results.
- The sampler calls a pose stable below 0.0008 m and 0.15 degrees of change, polls at 30 Hz, and exits at 30 samples. It appends to the existing JSON by default, so remove old data before a new calibration.
- The README gives no calibration accuracy, test results or IMU frame byte layout; it refers to the struct in the code for the layout.
- No license is stated. The repository was created and last changed on 2025-11-30.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
