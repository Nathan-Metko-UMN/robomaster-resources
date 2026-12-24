# rm_vision2025: ROS 2 auto-aim stack, 2025 season study version (team not known)

<!-- source: https://github.com/liangbeisong/rm_vision2025 -->
<!-- section: vision/auto-aim -->
<!-- about: ROS 2 Humble auto-aim stack with armor plate detection, number classification, EKF tracking, serial link, MindVision and Hikrobot camera drivers, and a Unity simulator project. -->

ROS 2 Humble auto-aim system that finds armor plates in camera images, reads their numbers, tracks the target and sends the result to embedded control over serial. The GitHub description calls it a study version for the 2025 season. No team or robot type is named.

[Repository](https://github.com/liangbeisong/rm_vision2025) · C · 2025 · license: not stated · last change 2026-10-02

## What you need

- Ubuntu 22.04
- ROS 2 Humble Desktop
- C++14 compiler
- OpenCV and Eigen3
- ROS 2 `serial_driver` package (`ros-humble-serial-driver`)
- MindVision or Hikrobot industrial camera
- Camera vendor SDK library matching the computer (x86_64 or aarch64)
- Embedded controller on a serial port, default `/dev/ttyACM0`

## Build and run

1. Clone into a workspace: `mkdir -p ~/ros_ws/src && cd ~/ros_ws/src && git clone https://github.com/liangbeisong/rm_vision2025.git rm_vision`
2. Put the vendor camera library for your architecture in the camera driver's SDK folder: `mvsdk/lib/` (MindVision) or `hikSDK/lib/` (Hikrobot), subfolder `amd64` or `arm64`.
3. In `~/ros_ws`: `source /opt/ros/humble/setup.bash`, then `rosdep update` and `rosdep install --from-paths src --ignore-src -r -y`. On first rosdep use, run `sudo rosdep init` before `rosdep update`.
4. Build and load: `colcon build --symlink-install`, then `source install/setup.bash`
5. In `rm_vision/rm_vision_bringup/config/`, set `camera` (`mv` or `hik`) and `odom2camera` (meters, radians) in `launch_params.yaml`; set exposure, serial port and thresholds in `node_params.yaml`.
6. Calibrate with `ros2 run camera_calibration cameracalibrator --size 8x6 --square 0.025 image:=/image_raw camera:=/` (use your board's size) and save the result in `camera_info.yaml`.
7. Full system: `ros2 launch rm_vision_bringup vision_bringup.launch.py`, or `./src/rm_vision/run_vision.sh` from the workspace root. For serial access: `sudo usermod -aG dialout "$USER"`, then log in again.
8. Without camera or serial: `ros2 launch rm_vision_bringup no_hardware.launch.py`, and supply `/image_raw` and `/camera_info` from a rosbag (`ros2 bag play <bag_directory>`), camera or simulator.

## Where things are

| Path | What is there |
|---|---|
| `rm_vision/rm_vision_bringup` | Launch files and shared settings: launch_params.yaml, node_params.yaml, camera_info.yaml |
| `rm_auto_aim/armor_detector` | Armor plate detection from light bars, MLP number classification, PnP position |
| `rm_auto_aim/armor_tracker` | Target matching and EKF tracking |
| `rm_auto_aim/auto_aim_interfaces` | Custom ROS 2 messages |
| [`rm_serial_driver/`](https://github.com/liangbeisong/rm_vision2025/tree/main/rm_serial_driver) | Serial link between vision and embedded control, with its own README |
| [`rm_gimbal_description/`](https://github.com/liangbeisong/rm_vision2025/tree/main/rm_gimbal_description) | URDF/Xacro description of gimbal and camera frames |
| [`ros2_mindvision_camera/`](https://github.com/liangbeisong/rm_vision2025/tree/main/ros2_mindvision_camera) | MindVision camera driver |
| [`ros2_hik_camera/`](https://github.com/liangbeisong/rm_vision2025/tree/main/ros2_hik_camera) | Hikrobot camera driver |
| [`rm_vision_simulator/`](https://github.com/liangbeisong/rm_vision2025/tree/main/rm_vision_simulator) | Unity simulator project |
| [`run_vision.sh`](https://github.com/liangbeisong/rm_vision2025/blob/main/run_vision.sh) | Script that starts the full system |

## Good to know

- Only the arm64 Hikrobot library is included. An x86_64 computer, or any MindVision camera, needs the vendor SDK library added before the build.
- Data flow: camera, `armor_detector`, `/detector/armors`, `armor_tracker`, `/tracker/target`, `rm_serial_driver`, embedded control. The serial node also publishes the gimbal attitude as TF.
- `detect_color` is the enemy color: 0 is red, 1 is blue. On a real robot, the color received over serial overrides the value in the file.
- If any core process exits, the launch file shuts down the whole system. If the tracker gives no output, check that `/detector/armors` has data and that the TF from `odom` to `camera_link` is complete.
- For another robot, change the camera offset `odom2camera`, the camera calibration, exposure, gain, `binary_thres`, the serial port and baud rate, and the EKF noise values.
- Debug images `/detector/result_img` and `/detector/binary_img` appear only when `armor_detector.debug` is enabled in `node_params.yaml`.
- The main README gives no accuracy, range, frame rate or latency results, and does not mention power rune support. It does not explain the serial packet format or how to use the Unity simulator.
- No license is stated for the whole repository. The README says licenses may differ by submodule: check each folder's `LICENSE` and `package.xml`. Camera SDKs follow the vendors' terms.
- The top-level `Camera/` folder is not explained in the README.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
