# EP_navigation v1.1: ROS 2 Humble mapping and navigation for RoboMaster EP

<!-- source: https://github.com/UEM-Embodied-AI-Lab/EP_navigation_Ros2 -->
<!-- section: s1-ep/ros -->
<!-- about: ROS 2 Humble workspace for mapping and navigation on a RoboMaster EP with a 2D lidar, slam_toolbox, Nav2 and an optional HI12 IMU; map quality is not yet accepted. -->

ROS 2 Humble workspace that drives a DJI RoboMaster EP or EP Core, maps a room with a 2D lidar and navigates on the saved map. Published by UEM-Embodied-AI-Lab. The operator reports correct driving directions after a fix, but map quality and map saving are not yet accepted.

[Repository](https://github.com/UEM-Embodied-AI-Lab/EP_navigation_Ros2) · Python · license: MIT · last change 2026-11-27

## What you need

- RoboMaster EP or EP Core
- 2D lidar: RPLIDAR A2, RPLIDAR A1 or LD19
- HI12 external IMU on a serial port (on by default, can be disabled)
- Ubuntu 22.04 with ROS 2 Humble
- Python 3.10 or newer
- ROS packages: `rplidar-ros`, `slam-toolbox`, `nav2-bringup`, `teleop-twist-keyboard`
- RoboMaster Python SDK from Gitee source, including `libmedia_codec`
- Python packages: `numpy-quaternion`, `scipy`, `opencv-python`, `netaddr`, `netifaces`, `myqr`
- Optional: Jetson that already has the `ros2_robomaster_ep:latest` Docker image

## Build and run

1. Install the ROS packages with apt: `ros-humble-desktop`, `ros-humble-rplidar-ros`, `ros-humble-slam-toolbox`, `ros-humble-nav2-bringup`, `ros-humble-teleop-twist-keyboard`.
2. Download the `release_en` archive of the RoboMaster SDK from Gitee, `pip3 install` it with `--no-deps`, then install its dependencies and build `lib/libmedia_codec` (needs `cmake`, `g++`, `libopus-dev`).
3. Run `pip3 install numpy-quaternion scipy`, then `sudo usermod -a -G dialout $USER` and log in again for serial access.
4. In the workspace (`~/R_v1.1` in the README), run `colcon build` and `source install/setup.bash`.
5. Test driving: `ros2 launch ep_bringup teleop.launch.py`. USB is the default; add `conn_type:=sta` for a router or `conn_type:=ap` for the robot's own Wi-Fi.
6. Build a map: `ros2 launch ep_bringup mapping.launch.py`. Set `lidar_port` and `hi12_port` as needed, `use_hi12:=false` without the IMU, `rviz:=false` without a display.
7. Save the map: `ros2 run nav2_map_server map_saver -f ~/R_v1.1/maps/xxx`.
8. Navigate: `ros2 launch ep_bringup navigation.launch.py map:=<map YAML path>`. Add `autostart:=true` once the configuration is checked, because Nav2 does not activate by default.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/UEM-Embodied-AI-Lab/EP_navigation_Ros2/blob/hi12-ros2/README.md) | Setup, launch commands, safety values, IMU notes and odometry fault history |
| `docs/usage_guide.md` | Operating manual for remote driving and RViz |
| [`Dockerfile.jetson`](https://github.com/UEM-Embodied-AI-Lab/EP_navigation_Ros2/blob/hi12-ros2/Dockerfile.jetson) | Jetson image with HI12, lidar, SLAM and Nav2 dependencies; builds into `/opt/ep-navigation` |
| [`src/`](https://github.com/UEM-Embodied-AI-Lab/EP_navigation_Ros2/tree/hi12-ros2/src) | ROS 2 source. The README lists six packages: `robomaster_msgs`, `robomaster_description`, `robomaster_ros`, `ep_description`, `ep_navigation`, `ep_bringup` |
| [`AGENTS.md`](https://github.com/UEM-Embodied-AI-Lab/EP_navigation_Ros2/blob/hi12-ros2/AGENTS.md) | Listed at the top level; its content was not available for this note |

## Good to know

- With the HI12 on, an EKF fuses chassis speed with the IMU's relative heading and Z rotation rate, and publishes `/odom` and the `odom` to `base_link` transform. With `use_hi12:=false`, the EP's built-in feedback supplies both.
- The README contradicts itself on heading. Its status note says the direction error is fixed and tested by the operator, while older sections still call it unsolved. Check `/odom` while driving forward and turning.
- Sideways speed is forced to zero in the odometry (`linear.y = 0`), so the robot is treated as differential drive and mecanum strafing is not used.
- Default limits: 0.2 m/s linear, 0.5 rad/s angular, stop after 0.5 s without a command. Robot radius is 0.22 m and costmap inflation radius is 0.35 m.
- The lidar is assumed to sit 0.10 m ahead of the chassis center at z = 0. Change the static transform if yours is mounted elsewhere, and set `hi12_yaw` in radians for the IMU mounting angle.
- The lidar and HI12 need separate serial ports. HI12 mode refuses to start if both resolve to the same port, so identify them through `/dev/serial/by-id/` first.
- The Jetson Dockerfile builds on a local image named `ros2_robomaster_ep:latest`. The README does not say how to get or build that image.
- Only one driver process may connect to each robot at a time. Stop any existing EP driver before launching this one.
- The README says MIT, but no license file is listed at the top level and GitHub detects none. It includes a `robomaster_ros` package and credits jeguzzi/robomaster_ros, so check that project's terms too.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
