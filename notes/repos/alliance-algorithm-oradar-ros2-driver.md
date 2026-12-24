# oradar_ros2_driver: ROS/ROS 2 driver for the Oradar MS200 LiDAR (Alliance, NJUST)

<!-- source: https://github.com/Alliance-Algorithm/oradar_ros2_driver -->
<!-- section: embedded/drivers -->
<!-- about: ROS and ROS 2 serial driver for the Oradar MS200 LiDAR that publishes LaserScan data, with launch files, viewer configs and the bundled SDK. -->

Serial driver package that reads an Oradar MS200 LiDAR and publishes LaserScan data in ROS or ROS 2. It is hosted by Alliance (Nanjing University of Science and Technology). No specific robot is named. It covers the sensor driver only, with no mapping or navigation described.

[Repository](https://github.com/Alliance-Algorithm/oradar_ros2_driver) · C++ · Alliance (Nanjing University of Science and Technology) · license: MIT · last change 2025-03-21

## What you need

- Oradar MS200 LiDAR on a serial port (default `/dev/ttyACM0`, 230400 baud)
- For ROS 2: Ubuntu 20.04 with ROS 2 Foxy, or later
- For ROS 1: Indigo, Kinetic or Melodic are the versions named
- colcon (ROS 2) or catkin (ROS 1)
- Optional: rviz2 or rviz to view the scan

## Build and run

1. Create a workspace with `mkdir -p ~/lidar_ros_ws/src` and copy the package source into `~/lidar_ros_ws/src/`.
2. At the top of `CMakeLists.txt`, use `set(COMPILE_METHOD COLCON)` for ROS 2 or `set(COMPILE_METHOD CATKIN)` for ROS 1.
3. Copy `package_ros2.xml` (ROS 2) or `package_ros1.xml` (ROS 1) to `package.xml`.
4. ROS 2 build: `cd ~/lidar_ros_ws`, `colcon build`, then `source install/setup.bash`.
5. ROS 1 build: `cd ~/lidar_ros_ws`, `catkin_make`, then `source devel/setup.sh`.
6. Set `port_name`, `baudrate`, angle and range limits in `launch/ms200_scan.launch.py` (ROS 2) or `launch/ms200_scan.launch` (ROS 1).
7. ROS 2 start: `ros2 launch oradar_lidar ms200_scan.launch.py`, or `ms200_scan_view.launch.py` to open rviz2 as well.
8. ROS 1 start: `roslaunch oradar_lidar ms200_scan.launch`, or `ms200_scan_view.launch` to open rviz as well.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Alliance-Algorithm/oradar_ros2_driver/blob/main/README.md) | Setup steps and parameter table, in Chinese |
| [`launch/`](https://github.com/Alliance-Algorithm/oradar_ros2_driver/tree/main/launch) | Launch files where the port, angle, range and motor speed are set |
| [`CMakeLists.txt`](https://github.com/Alliance-Algorithm/oradar_ros2_driver/blob/main/CMakeLists.txt) | Build file with the `COMPILE_METHOD` switch between catkin and colcon |
| [`package_ros1.xml`](https://github.com/Alliance-Algorithm/oradar_ros2_driver/blob/main/package_ros1.xml) | Package manifest to copy to `package.xml` for ROS 1 |
| [`package_ros2.xml`](https://github.com/Alliance-Algorithm/oradar_ros2_driver/blob/main/package_ros2.xml) | Package manifest to copy to `package.xml` for ROS 2 |
| [`src/`](https://github.com/Alliance-Algorithm/oradar_ros2_driver/tree/main/src) | Driver source code |
| [`sdk/`](https://github.com/Alliance-Algorithm/oradar_ros2_driver/tree/main/sdk) | LiDAR SDK bundled with the driver |
| [`oradar.rules`](https://github.com/Alliance-Algorithm/oradar_ros2_driver/blob/main/oradar.rules) | udev rules file for the serial device |
| [`rviz2/`](https://github.com/Alliance-Algorithm/oradar_ros2_driver/tree/main/rviz2) | rviz2 display configuration for ROS 2 |
| [`rviz/`](https://github.com/Alliance-Algorithm/oradar_ros2_driver/tree/main/rviz) | rviz display configuration for ROS 1 |
| [`change notes.md`](https://github.com/Alliance-Algorithm/oradar_ros2_driver/blob/main/change%20notes.md) | Change notes |

## Good to know

- Defaults: frame `laser_frame`, topic `scan`, angles 0 to 360 degrees, range 0.05 to 20.0 m, counterclockwise point order (`clockwise` is false).
- `motor_speed` sets the scan rate from 5 to 15 Hz; the default is 10 Hz.
- The README warns against installing ROS 1 and ROS 2 on the same computer because of version conflicts.
- A `package.xml` is already in the repository. The README does not say which ROS version it matches, so check it and `COMPILE_METHOD` before building.
- The README does not explain how to install `oradar.rules`. Expect to handle serial port permissions yourself.
- The README copies a folder named `oradar_ros`, but this repository is named `oradar_ros2_driver`. Adjust the copy command; the launch commands use the package name `oradar_lidar`.
- The README does not say what Alliance changed from any vendor version, how the LiDAR is used on a robot, or give any test results.
- MIT license. Created 2025-03-16 and last changed 2025-03-21, so activity covers less than a week.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
