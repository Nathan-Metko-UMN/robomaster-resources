# Livox-ROS2: first-generation Livox LiDAR driver for ROS 2, patched for Ubuntu 22.04

<!-- source: https://github.com/shenxw0127/Livox-ROS2 -->
<!-- section: embedded/drivers -->
<!-- about: Copy of Livox's first-generation ROS 2 LiDAR driver with a claimed build fix for Ubuntu 22.04, for units such as the MID-40, MID-100, Horizon and Tele. -->

A copy of Livox's own `livox_ros2_driver` (README version v0.0.1beta) whose title says it fixes a build bug on Ubuntu 22.04. It publishes point clouds from Livox LiDARs, connected directly or through a Livox Hub, to ROS 2. It is a sensor driver only and contains no robot code.

[Repository](https://github.com/shenxw0127/Livox-ROS2) · C++ · license: see repository · last change 2023-11-02

## What you need

- Livox LiDAR; the README names MID-40, MID-100, Horizon and Tele
- Optional: Livox Hub for several LiDARs
- Ubuntu 22.04 according to the README title; the README body says Ubuntu 18.04
- ROS 2 desktop install; the README body names only Dashing
- colcon build tool
- Livox-SDK, installed separately first
- Optional for time sync: GPS with GPRMC/GNRMC serial output at 1 Hz and a PPS signal

## Build and run

1. Install ROS 2 desktop and colcon, then build and install Livox-SDK by following that project's own README.
2. Clone this repository, not the URL in the README: `git clone https://github.com/shenxw0127/Livox-ROS2.git`. It already contains `src/`, so the clone itself is the workspace.
3. In the repository root run `colcon build`, then `source ./install/setup.sh`.
4. For a direct LiDAR connection, edit `src/livox_ros2_driver/config/livox_lidar_config.json`: set your unit's 15-character `broadcast_code` and `enable_connect` to `true`. If all are `false`, it connects to every device found.
5. For a Hub, edit `livox_hub_config.json` in the same folder instead: set the Hub's `broadcast_code` and `enable_connect` to `true` under `hub_config`, and list the LiDARs under `lidar_config`.
6. Go to `src/livox_ros2_driver/launch` and run `ros2 launch livox_lidar_rviz_launch.py`, or `ros2 launch livox_hub_rviz_launch.py` for a Hub. Both also open RViz.
7. To publish Livox's custom message instead of PointCloud2, run `ros2 launch livox_lidar_msg_launch.py`.
8. Adjust `publish_freq` (default 10.0), `multi_topic` (1 gives each LiDAR its own topic) and `xfer_format` (0 PointCloud2, 1 custom message) in the launch file.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/shenxw0127/Livox-ROS2/blob/main/README.md) | Setup, launch files, parameters, point formats and time sync, in Chinese |
| [`src/livox_ros2_driver/config/`](https://github.com/shenxw0127/Livox-ROS2/tree/main/src/livox_ros2_driver/config) | JSON settings for LiDAR and Hub, plus RViz layouts |
| [`src/livox_ros2_driver/launch/`](https://github.com/shenxw0127/Livox-ROS2/tree/main/src/livox_ros2_driver/launch) | Python launch files for LiDAR or Hub, with or without RViz |
| [`src/livox_ros2_driver/livox_ros2_driver/livox_ros2_driver.cpp`](https://github.com/shenxw0127/Livox-ROS2/blob/main/src/livox_ros2_driver/livox_ros2_driver/livox_ros2_driver.cpp) | Main driver source file |
| [`src/livox_ros2_driver/livox_ros2_driver/lds_lidar.cpp`](https://github.com/shenxw0127/Livox-ROS2/blob/main/src/livox_ros2_driver/livox_ros2_driver/lds_lidar.cpp) | Source for directly connected LiDARs |
| [`src/livox_ros2_driver/livox_ros2_driver/lds_hub.cpp`](https://github.com/shenxw0127/Livox-ROS2/blob/main/src/livox_ros2_driver/livox_ros2_driver/lds_hub.cpp) | Source for LiDARs connected through a Hub |
| [`src/livox_ros2_driver/timesync/`](https://github.com/shenxw0127/Livox-ROS2/tree/main/src/livox_ros2_driver/timesync) | GPS time sync over a serial port |
| [`src/livox_interfaces/msg/`](https://github.com/shenxw0127/Livox-ROS2/tree/main/src/livox_interfaces/msg) | Custom message definitions: `CustomMsg.msg` and `CustomPoint.msg` |
| [`src/livox_sdk_vendor/`](https://github.com/shenxw0127/Livox-ROS2/tree/main/src/livox_sdk_vendor) | CMake package that locates Livox-SDK |

## Good to know

- Only the README title mentions the 22.04 fix. It does not say which files changed or which ROS 2 release was tested. The body still says Ubuntu 18.04 with Dashing only and that other releases such as Foxy are unsupported.
- The clone command in the README points to Livox's original repository, so following it literally gets you the code without this fix.
- The broadcast code is the 14-character serial number under the QR code on the LiDAR plus one digit: 1 for MID-40, Horizon, Tele and MID-100 Left, 2 for MID-100 Middle, 3 for MID-100 Right.
- Devices can be selected only in the JSON files, not on the command line. If any device is enabled there, the driver connects only to the listed devices.
- IMU output runs at 200 Hz and works only on Horizon and Tele. The README says the MID series does not support it, so set `imu_rate` to 0 for those units.
- `xfer_format` 2 (standard PCL PointXYZI) is listed as an option, but the README also says it is not supported yet.
- Time sync works only with directly connected LiDARs and a GPS source. It is off by default; the settings are under `timesync_config` in `livox_lidar_config.json`, with 9600 baud as the default.
- To use automatic extrinsic compensation with several LiDARs, first calibrate them in Livox Viewer and save the result to each LiDAR. A Hub does this compensation itself.
- The file `livox_hub_msg_launch .py` has a space before `.py`, so the name given in the README will not match it. GitHub does not recognize the license; read `LICENSE.txt` before reuse. Last change: November 2023.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
