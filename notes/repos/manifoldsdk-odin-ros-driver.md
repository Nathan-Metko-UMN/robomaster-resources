# odin_ros_driver: ROS 1 and ROS 2 driver for the Manifold Tech Odin1 sensor module

<!-- source: https://github.com/manifoldsdk/odin_ros_driver -->
<!-- section: parts/lidar-imu -->
<!-- about: Vendor ROS 1 and ROS 2 driver for the Manifold Tech Odin1 module, with point clouds, images, odometry, mapping and relocalization. -->

Vendor driver (v0.14.5) from Manifold Tech for its Odin1 module. It publishes IMU, RGB image, point cloud, odometry and depth topics, and offers odometry, SLAM mapping and relocalization modes. ROS services adjust camera exposure and white balance at runtime. It is not written for a specific RoboMaster robot. The README is in English, partly with Chinese.

[Repository](https://github.com/manifoldsdk/odin_ros_driver) · C++ · license: Apache-2.0 · last change 2026-12-02

## What you need

- Manifold Tech Odin1 module with device firmware v0.14.0
- Ubuntu 20.04 with ROS Noetic or ROS 2 Foxy, or Ubuntu 22.04 with ROS 2 Humble
- Ubuntu 18.04 is not supported; 24.04 is not officially supported and may need modifications
- Host computer with USB; a USB 3.0 link check can be turned on or off in the config
- AMD or ARM host platform (a static SDK library is supplied for each)
- OpenCV 4.2.0 or newer, 4.5.5 or 4.8.0 recommended, only one version installed
- yaml-cpp, libusb-1.0, OpenSSL, Eigen3

## Build and run

1. Install packages: `sudo apt-get install build-essential cmake git libgtk2.0-dev pkg-config libavcodec-dev libavformat-dev libswscale-dev libyaml-cpp-dev libusb-1.0-0-dev libopencv-dev`, plus ROS.
2. Create `/etc/udev/rules.d/99-odin-usb.rules` with: `SUBSYSTEM=="usb", ATTR{idVendor}=="2207", ATTR{idProduct}=="0019", MODE="0666", GROUP="plugdev"`
3. Run `sudo udevadm control --reload` and `sudo udevadm trigger`, then replug the device.
4. Clone into the `src/` folder of a ROS workspace: `git clone https://github.com/manifoldsdk/odin_ros_driver.git catkin_ws/src/odin_ros_driver`. Other locations cause build errors.
5. Source ROS, then from the driver folder run `./script/build_ros.sh` (ROS 1) or `./script/build_ros2.sh` (ROS 2).
6. In `config/control_command.yaml`, choose the topics and set `custom_map_mode`: 0 odometry, 1 SLAM with loop closure, 2 relocalization (also set `relocalization_map_abs_path`).
7. Source the workspace, then run `roslaunch odin_ros_driver odin1_ros1.launch` or `ros2 launch odin_ros_driver odin1_ros2.launch.py`.
8. In SLAM mode, save the map with `./set_param.sh save_map 1` from the driver folder. Wait at least 5 seconds between saves.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/manifoldsdk/odin_ros_driver/blob/main/README.md) | Setup, topic list, point cloud fields, camera tuning and FAQ |
| [`config/control_command.yaml`](https://github.com/manifoldsdk/odin_ros_driver/blob/main/config/control_command.yaml) | Main settings: topic switches, operation mode, time sync, map paths |
| [`RELOCALIZATION_GUIDE.md`](https://github.com/manifoldsdk/odin_ros_driver/blob/main/RELOCALIZATION_GUIDE.md) | Separate guide for relocalization |
| [`docs/runtime_service_operations.md`](https://github.com/manifoldsdk/odin_ros_driver/blob/main/docs/runtime_service_operations.md) | Runtime services and `set_param.sh` usage |
| [`src/host_sdk_sample.cpp`](https://github.com/manifoldsdk/odin_ros_driver/blob/main/src/host_sdk_sample.cpp) | Example source code that uses the device SDK |
| [`include/lidar_api.h`](https://github.com/manifoldsdk/odin_ros_driver/blob/main/include/lidar_api.h) | SDK function declarations |
| [`include/lidar_api_type.h`](https://github.com/manifoldsdk/odin_ros_driver/blob/main/include/lidar_api_type.h) | SDK data structures |
| [`lib/`](https://github.com/manifoldsdk/odin_ros_driver/tree/main/lib) | Prebuilt static SDK libraries for AMD and ARM |
| [`srv/`](https://github.com/manifoldsdk/odin_ros_driver/tree/main/srv) | 10 service definitions: exposure, white balance, maps, SLAM mode, reset, logs |
| [`launch_ROS2/odin1_ros2.launch.py`](https://github.com/manifoldsdk/odin_ros_driver/blob/main/launch_ROS2/odin1_ros2.launch.py) | ROS 2 launch file |
| [`launch_ROS1/odin1_ros1.launch`](https://github.com/manifoldsdk/odin_ros_driver/blob/main/launch_ROS1/odin1_ros1.launch) | ROS 1 launch file |
| [`CHANGELOG.md`](https://github.com/manifoldsdk/odin_ros_driver/blob/main/CHANGELOG.md) | Version history |

## Good to know

- The low-level device SDK is supplied as prebuilt static libraries in `lib/`, so that part cannot be read or changed here. The repository is listed as Apache-2.0.
- If no device connects within 60 seconds, or RViz stops responding, power-cycle the Odin1 and start the driver again. A "get version failed" error means the device firmware is too old.
- For relocalization, start within about 1 m and 10 degrees of a pose on the mapped path. If it fails, the driver runs fallback SLAM without map saving and keeps trying in the background.
- `cloud_slam`, odometry and path are published in the odom frame. Apply the odom-to-map TF to get map coordinates.
- `cloud_raw` includes a confidence value per point. The README suggests a filter threshold of 30 to 35, adjusted to the scene.
- On ROS 2, a complex network such as office Wi-Fi can block publishing and disconnect the device. Set `ROS_LOCALHOST_ONLY=1`, or use a small dedicated network if several machines must communicate.
- If the driver dies right after streaming starts, test with `sendrgb = 0`. If that helps, multiple OpenCV versions are the likely cause: keep one and rebuild.
- Dense depth output is a demo with high computing demand. MindCloud recording used 9.5 GB for 10 minutes in the vendor's test.
- The README gives no RoboMaster example, sensor range, accuracy figures or price. It says users must optimize and adapt the driver for their own use.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
