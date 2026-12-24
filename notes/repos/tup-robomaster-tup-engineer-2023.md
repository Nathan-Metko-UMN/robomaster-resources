# TUP_Engineer: ROS 2 engineer robot vision and arm planning, TUP, season 2023

<!-- source: https://github.com/tup-robomaster/TUP-Engineer-2023 -->
<!-- section: vision/engineer-vision -->
<!-- about: ROS 2 Galactic C++ code from TUP's 2023 engineer robot that detects the ore exchange station and ore blocks and plans arm trajectories; test stage. -->

Vision and arm-control software for the 2023 engineer robot of team TUP, Shenyang Aerospace University. ROS 2 C++ nodes locate the ore exchange station, recognize ore blocks, plan arm trajectories and talk to the embedded controller over serial. Marked V1.0, but the GitHub description says "test_stage".

[Repository](https://github.com/tup-robomaster/TUP-Engineer-2023) · C++ · TUP (Shenyang Aerospace University) · 2023 · license: not stated · last change 2023-08-30

## What you need

- ROS 2 Galactic
- USB camera
- Serial link to the embedded controller
- OpenVINO 2022.1 (offline installer)
- OpenCV 4.2.0 with opencv_contrib (4.x branch linked)
- Ceres (latest stable), built before Eigen 3.4.0
- yaml-cpp 0.5.3, built as a shared library
- glog 0.5.0
- ROS packages `ros-galactic-camera-info-manager` and `ros-galactic-tf2-geometry-msgs`

## Build and run

1. Install the libraries, then run `sudo apt install ros-galactic-camera-info-manager ros-galactic-tf2-geometry-msgs`.
2. Give your user serial port access: `sudo usermod -aG dialout username`.
3. Set the camera number `cam_id` in `src/global_user/config/stone_station.yaml` to match your camera.
4. To work with the embedded controller, set `using_imu` to true in both that YAML file and `src/global_user/launch/engineer_exchange_stone_bringup.launch.py`.
5. Build the shared packages first: `colcon build --symlink-install --packages-up-to global_user global_interface`, then `. install/setup.bash`.
6. Build the rest: `colcon build --symlink-install`, then `. install/setup.bash`.
7. Start it: `ros2 launch global_user engineer_exchange_stone_bringup.launch.py`.
8. Optional start at login: make your shell script executable and add `gnome-terminal -- bash your_shell_script_path` to the startup applications.

## Where things are

| Path | What is there |
|---|---|
| `src/global_user/README.md` | Explanation of the configuration parameters |
| `src/global_user/config/stone_station.yaml` | Main parameter file, including cam_id and using_imu |
| `src/global_user/launch/engineer_exchange_stone_bringup.launch.py` | Launch file for the exchange station program |
| [`src/`](https://github.com/tup-robomaster/TUP-Engineer-2023/tree/main/src) | All ROS 2 packages: the README also names engineer_stone_station_detector, engineer_arm_control, engineer_adjust_stone, serialport, camera_driver and global_interface |
| [`WatchDog.sh`](https://github.com/tup-robomaster/TUP-Engineer-2023/blob/main/WatchDog.sh) | Shell script at the top level; the README does not explain it |

## Good to know

- Topics: `/stone_pub` carries the target ore (Stone.msg), `/target_pub` the target exchange station (Target.msg) and `/serial_msg` the serial data (Serial.msg). An April 2023 log entry says custom messages were replaced with geometry_msgs types, so check the code.
- Mode 0 publishes live detections continuously. Mode 1 processes several frames and publishes one fixed value, added because the embedded controller needed a steady target.
- After repeated camera recalibration the team reports a position error of about 1 cm (March 2023). They traced the earlier error to wrong camera intrinsics, so calibrate your own camera.
- The first detector was trained on 2,000 images from an Unreal Engine 5 model and performed poorly. In May 2023 the team still wanted more labeled data. The README does not mention a dataset download.
- The May 2023 log reports angle and position errors because embedded control and vision used different initial angles. The proposed fix was a constant offset, which another robot would need to set again.
- TF2 links the camera, exchange station, vehicle and arm frames. Another robot needs its own transforms.
- MoveIt 2 appears in the log as a trial: the team built a URDF and tried planning in RViz. The README does not say whether planning ran on the real arm.
- The README does not name the camera model, computer, arm layout or motors, and its module flowchart is empty. The development log ends on 2023-05-20; the last repository change was 2023-08-30.
- No license is stated, so ask the team before reusing code.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
