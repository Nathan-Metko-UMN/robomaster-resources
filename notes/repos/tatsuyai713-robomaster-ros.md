# robomaster_ros (tatsuyai713 fork): ROS 2 driver for DJI RoboMaster S1 and EP

<!-- source: https://github.com/tatsuyai713/robomaster_ros -->
<!-- section: s1-ep/ros -->
<!-- about: ROS 2 Humble/Jazzy driver for DJI RoboMaster S1 and EP, with two S1 Wi-Fi backends, PS5 and keyboard teleop, video, audio and URDF models; Japanese README. -->

ROS 2 driver, messages, URDF models and teleop for DJI's off-the-shelf RoboMaster S1 and EP, not for competition robots. This fork by tatsuyai713 adds two Wi-Fi backends for the S1, SOLO and LAB. Speed control, video, audio and battery work on both; other functions are partial or missing.

[Repository](https://github.com/tatsuyai713/robomaster_ros) · Python · license: MIT · last change 2026-08-04

## What you need

- DJI RoboMaster S1, or EP through DJI's official Python SDK
- Ubuntu 22.04 with ROS 2 Humble, or Ubuntu 24.04 with ROS 2 Jazzy
- Python 3.10 or later, `colcon`, `rosdep`
- Wi-Fi network shared by PC and S1, with AP/client isolation turned off
- Git submodule `robomaster_s1_wifi_sdk` (contains the SOLO SDK and LAB-SDK)
- apt packages including `python3-av`, `python3-numpy`, `python3-qrcode`, `libopus-dev`, and ROS `cv-bridge`, `xacro`, `joy`
- Optional: PS5 DualSense controller over USB or Bluetooth
- Optional: WSL 2 with mirrored networking on Windows 11 22H2 or later

## Build and run

1. Install the apt packages listed in `README.md`, then in `~/ros2_ws/src` run `git clone --recurse-submodules https://github.com/tatsuyai713/robomaster_ros.git`.
2. From `~/ros2_ws`, source ROS 2 and run `rosdep install --from-paths src/robomaster_ros --ignore-src -r -y`.
3. Run `colcon build --symlink-install --packages-select robomaster_msgs robomaster_description robomaster_ros`, then `source install/setup.bash`.
4. Run `ros2 launch robomaster_ros wifi_qr_gui.launch.py`. Enter SSID and password, generate an AppID with the button beside `Header8 hex`, note `QR AppID`, then generate the QR code.
5. Power on the S1, press its Wi-Fi button and show the QR code to its camera. Close the DJI app if it is running.
6. Set `export RM_APPID=<your 8-digit value>`. Leave `RM_ROBOT_IP` unset for automatic discovery, or set it to a fixed IP.
7. Lift the wheels and unload projectiles for the first test. Start one driver: `ros2 launch robomaster_ros s1_solo.launch` or `s1_lab.launch`. Check it with `ros2 topic echo /connected --once`.
8. Drive with `ros2 launch robomaster_ros s1_joy.launch device_id:=0`, or by keyboard with `ros2 run robomaster_ros s1_teleop --ros-args -p use_joy:=false -p use_keyboard:=true`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/tatsuyai713/robomaster_ros/blob/main/README.md) | Japanese guide: setup, backends, teleop, topics, troubleshooting |
| [`robomaster_ros/`](https://github.com/tatsuyai713/robomaster_ros/tree/main/robomaster_ros) | Driver, function modules, launch files and teleop |
| [`robomaster_msgs/`](https://github.com/tatsuyai713/robomaster_ros/tree/main/robomaster_msgs) | Custom messages, services and actions |
| [`robomaster_msgs/msg/GimbalCommand.msg`](https://github.com/tatsuyai713/robomaster_ros/blob/main/robomaster_msgs/msg/GimbalCommand.msg) | Message type for `/cmd_gimbal` |
| [`robomaster_description/urdf/robomaster_s1.urdf.xacro`](https://github.com/tatsuyai713/robomaster_ros/blob/main/robomaster_description/urdf/robomaster_s1.urdf.xacro) | S1 robot model |
| [`robomaster_description/urdf/robomaster_ep.urdf.xacro`](https://github.com/tatsuyai713/robomaster_ros/blob/main/robomaster_description/urdf/robomaster_ep.urdf.xacro) | EP robot model |
| [`docs/robomaster_driver_node.rst`](https://github.com/tatsuyai713/robomaster_ros/blob/main/docs/robomaster_driver_node.rst) | Driver node documentation |
| [`docs/robomaster_ros_modules/`](https://github.com/tatsuyai713/robomaster_ros/tree/main/docs/robomaster_ros_modules) | One page per module: chassis, gimbal, camera, blaster, arm and others |
| [`docker/humble/`](https://github.com/tatsuyai713/robomaster_ros/tree/main/docker/humble) | Dockerfile, with S1 and EP compose files in subfolders |
| [`docker.md`](https://github.com/tatsuyai713/robomaster_ros/blob/main/docker.md) | Docker notes |

## Good to know

- SOLO sends app-compatible UDP straight from the PC to the S1. LAB uploads and starts a bridge program on the robot. The official backend (`s1.launch`, `ep.launch`) uses DJI's Python SDK and is meant for the EP.
- SOLO and LAB provide no measured IMU, ESC or chassis status data, and the driver does not fill gaps with estimates. The affected modules or subscriptions are disabled.
- Chassis distance/angle and gimbal angle actions are unsupported on SOLO and partial on LAB. Armor, blaster and LED functions are partial on both. EP arm, gripper and servo need the official backend.
- Do not run `s1_lab_gui.launch.py` and `s1_lab.launch` against the same robot together: both use the same control session and bridge.
- Network ports: UDP 45678 for discovery, UDP 40923 and 40924 for the LAB host bridge, FTP 21 for uploading it. WSL 2 may need the Hyper-V firewall rules given in the README.
- Teleop defaults: 1.5 m/s linear, 2.0 rad/s turning, 3.0 rad/s gimbal. Zero speed is sent if controller messages stop for 0.3 s. R1 or `F` fires the infrared blaster only.
- Both S1 SDKs use the Python package name `robomaster`, so they are not installed. Launch files add the source folder to the path; set `backend_path` if the clone is not in `~/ros2_ws/src/robomaster_ros`.
- The Wi-Fi QR image contains the network name and password, so do not share or commit it.
- MIT license; fork of jeguzzi's robomaster_ros. The project states it is not official DJI software. The README gives no latency or range measurements.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
