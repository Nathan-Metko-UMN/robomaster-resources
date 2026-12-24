# rmcs_slam: Fast-LIO based sentry localization for Livox Mid-360, Alliance (NJUST)

<!-- source: https://github.com/Alliance-Algorithm/rmcs_slam -->
<!-- section: autonomy/localization-mapping -->
<!-- about: ROS 2 Humble package based on Fast-LIO that gives a sentry LiDAR odometry, map relocalization and an obstacle grid from a Livox Mid-360. -->

ROS 2 Humble C++ package by Alliance (Nanjing University of Science and Technology) that localizes a sentry with a Livox Mid-360 LiDAR. It is modified from Fast-LIO and has three modules: relocalization on a saved map, LiDAR odometry, and an obstacle grid map. Setup is documented; accuracy is not.

[Repository](https://github.com/Alliance-Algorithm/rmcs_slam) · C++ · Alliance (Nanjing University of Science and Technology) · license: not stated · last change 2025-12-18

## What you need

- Livox Mid-360 LiDAR (one by default, a second is optional)
- Any Linux distribution, with ROS 2 Humble in Docker
- Livox-SDK2, installed system-wide
- Alliance fork of `livox_ros_driver2`, in the same workspace
- PCL: `libpcl-dev`, `libpcl-ros-dev`, `ros-humble-pcl-ros`, `ros-humble-pcl-conversions`
- Eigen: `libeigen3-dev`
- A PCD map of the field, for relocalization

## Build and run

1. Build and install `https://github.com/Livox-SDK/Livox-SDK2.git`: `mkdir build && cd build`, `cmake .. && make -j`, `sudo make install`.
2. In the workspace: `git clone https://github.com/Alliance-Algorithm/livox_ros_driver2.git src/livox_ros_driver2`, then `colcon build --packages-select livox_ros_driver2`. Install the PCL and Eigen packages with apt.
3. In `src/livox_ros_driver2/config/MID360_config.json`, set the host IP (the network card wired to the LiDAR) and the LiDAR IP. The LiDAR IP is `192.168.1.1XX`, where XX is the last two digits of its serial number.
4. Clone `https://github.com/Alliance-Algorithm/rmcs_slam.git` into `src`. In `config/slam.yaml`, set the LiDAR and IMU topic names and the LiDAR pose on the chassis (meters, degrees).
5. Enter the same topics and LiDAR poses again in `config/obstacle.yaml`; the two modules do not share a config file.
6. For relocalization, set `map_path` (PCD file), `default_pose` (red side) and `opposite_pose` (blue side) in `config/location.yaml`.
7. From the workspace root, run `colcon build --merge-install`, or add `--packages-select rmcs_slam` to build only this package.
8. Source `/opt/ros/humble/setup.zsh` and the workspace `install/setup.zsh`, then run `ros2 launch rmcs_slam launch.py`. If Ctrl+C does not stop it, use Ctrl+\.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Alliance-Algorithm/rmcs_slam/blob/union/README.md) | Setup guide in Chinese: dependencies, LiDAR IP, config examples, topic list |
| [`config/`](https://github.com/Alliance-Algorithm/rmcs_slam/tree/union/config) | `slam.yaml`, `obstacle.yaml` and `location.yaml`, all of which need editing for your robot |
| [`launch/`](https://github.com/Alliance-Algorithm/rmcs_slam/tree/union/launch) | `launch.py`, which starts all required programs by default |
| [`src/`](https://github.com/Alliance-Algorithm/rmcs_slam/tree/union/src) | C++ source code |
| [`msg/`](https://github.com/Alliance-Algorithm/rmcs_slam/tree/union/msg) | ROS message definitions |
| [`rviz/`](https://github.com/Alliance-Algorithm/rmcs_slam/tree/union/rviz) | RViz files |
| [`package.xml`](https://github.com/Alliance-Algorithm/rmcs_slam/blob/union/package.xml) | ROS 2 package manifest and dependencies |
| [`CMakeLists.txt`](https://github.com/Alliance-Algorithm/rmcs_slam/blob/union/CMakeLists.txt) | Build configuration |
| [`.gitmodules`](https://github.com/Alliance-Algorithm/rmcs_slam/blob/union/.gitmodules) | Git submodule list; check it before building |

## Good to know

- Odometry starts at the robot's pose at launch. The location module converts it to a fixed world frame and publishes `/rmcs_location/pose`; raw odometry is `/rmcs_slam/pose`. The location module can stay off for ordinary testing.
- The relocalization map must have its origin at the sentry's navigation origin and its floor on the xy plane. The example puts the opposite side's start 21.0 m away in x, rotated 180 degrees about Z.
- The authors advise against dual-LiDAR SLAM: sync and pose errors between the two units make it diverge easily. The second LiDAR is disabled by default in `slam.yaml`.
- With several LiDARs, set `multi_topic` to 1 in the driver's `msg_MID360_launch.py` so that each unit gets its own topic names.
- Leave `extrinsic_parameter` in the driver JSON at zero: it moves only the point cloud, not the IMU data. Set the LiDAR pose in the package's YAML files. The driver also leaves the built-in IMU offset uncorrected: translation `[-0.011, -0.02329, 0.04412]`, no rotation.
- The obstacle module works on raw point clouds to stay real-time and stable, and publishes a grid map on `/rmcs_map/map/grid`.
- Keep the LiDAR on a different subnet from your debugging connection, or routing errors can cut that connection. The LiDAR IP can be changed with Livox Viewer2.
- `.gitmodules` exists, but the README's clone command does not fetch submodules. If the build reports missing files, try `git submodule update --init --recursive`.
- No license is stated. The README gives no accuracy figures, CPU load, computer model or map-making procedure, and does not cover path planning. Last change: 2025-12-18.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
