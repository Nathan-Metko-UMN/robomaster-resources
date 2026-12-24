# EP_navigation_Ros1: RoboMaster EP mapping and navigation on ROS Noetic (UEM Lab)

<!-- source: https://github.com/UEM-Embodied-AI-Lab/EP_navigation_Ros1 -->
<!-- section: s1-ep/ros -->
<!-- about: ROS Noetic workspace for 2D mapping and autonomous navigation on the DJI RoboMaster EP, using an RPLIDAR A2, a HiPNUC HI12 IMU and an optional D435i. -->

ROS 1 workspace that maps a room and drives a DJI RoboMaster EP to goals on its own. It holds the EP driver, robot model and launch files for gmapping, AMCL and TEB, with an external IMU to reduce odometry drift. Published by UEM-Embodied-AI-Lab for the EP education robot, not a competition robot.

[Repository](https://github.com/UEM-Embodied-AI-Lab/EP_navigation_Ros1) · C++ · license: MIT · last change 2026-11-24

## What you need

- DJI RoboMaster EP with mecanum wheels, linked by USB (default) or WiFi
- RPLIDAR A2 lidar on USB, expected at `/dev/rplidar`
- HiPNUC HI12 AHRS module through a USB-TTL adapter at `/dev/hi12_imu`, 115200 baud (default IMU, can be switched off)
- Optional: Intel RealSense D435i on a USB 3.0 port of the onboard computer
- Onboard computer with Ubuntu 20.04, ROS Noetic, Python 3.8+
- `robomaster` Python SDK from pip
- ROS packages: gmapping, amcl, move-base, map-server, robot-localization, teb-local-planner, robot-state-publisher, joint-state-publisher-gui
- For the D435i: `ros-noetic-realsense2-camera`, `ros-noetic-depthimage-to-laserscan`
- For 3D maps: `ros-noetic-octomap-server`, `ros-noetic-octomap-rviz-plugins`

## Build and run

1. Install the ROS packages listed under needs with `sudo apt install`, then run `pip3 install robomaster`.
2. Put the workspace at `~/EP_navigation_Ros1`, then run `cd ~/EP_navigation_Ros1 && catkin_make && source devel/setup.bash`. Source that file in every new terminal.
3. Connect the EP, lidar and HI12 by USB. Check that `/dev/rplidar` and `/dev/hi12_imu` exist, and add your user to the `dialout` group if access is denied.
4. Test the chassis with your own serial number: `roslaunch rm_ep_driver rm_ep_chassis_bringup.launch ep_sn:=YOUR_EP_SN`. For WiFi add `ep_conn_type:=ap` (direct) or `ep_conn_type:=sta` (router).
5. Start mapping with `roslaunch rm_ep_navigation mapping.launch ep_sn:=YOUR_EP_SN`. Drive from a second terminal with `roslaunch rm_ep_driver teleop_keyboard.launch`.
6. Save the map with `rosrun rm_ep_navigation save_map.sh room1`. Without a name, the script uses a timestamp.
7. Navigate with `roslaunch rm_ep_navigation navigation.launch map_name:=room1 ep_sn:=YOUR_EP_SN`, then set the start pose and a "2D Nav Goal" in RViz.
8. Optional 3D map: during navigation, start `roslaunch rm_ep_driver d435i_bringup.launch use_description:=false rviz:=false`, then `roslaunch rm_ep_driver d435i_octomap.launch`. Save with `rosrun octomap_server octomap_saver -f room1.bt`.

## Where things are

| Path | What is there |
|---|---|
| `src/rm_ep_driver/` | EP driver node wrapping the DJI SDK, HI12 IMU node, D435i launch files and point cloud scripts |
| `src/rm_ep_driver/config/rm_ep_params.yaml` | EP connection settings: serial number, connection type, IMU, frame names |
| `src/rm_ep_description/` | URDF/XACRO model of the EP that defines the sensor and wheel frames |
| `src/rm_ep_navigation/` | Mapping and navigation launch files, saved maps and `save_map.sh` |
| `src/rm_ep_navigation/config/ekf.yaml` | Fusion of wheel odometry and IMU |
| `src/rm_ep_navigation/config/teb_local_planner_params.yaml` | Planner speed limits, footprint and obstacle distance |
| `src/rm_ep_navigation/config/amcl_params.yaml` | Localization settings for omnidirectional motion |
| `src/rm_ep_navigation/config/costmap_common_params.yaml` | Robot footprint and inflation radius |
| `src/rplidar_ros/` | RPLIDAR A2 driver |
| `docs/hi12_installation_plan.md` | HI12 IMU installation and setup |
| `docs/details.md` | More detailed troubleshooting, referenced from the D435i section |

## Good to know

- The chassis driver publishes no TF. The robot_localization EKF alone publishes `odom` to `base_link`, so do not add a second publisher for that transform.
- The EKF takes absolute yaw from the HI12 magnetometer (`imu0_relative: false`). To use the EP's built-in IMU instead, launch with `use_hi12:=false enable_imu:=true` and drive slowly while mapping.
- The SDK's y and yaw directions are opposite to ROS, and the driver flips them. Keep odometry and `cmd_vel` mappings consistent if you edit them. HI12 data needs no conversion if the module is aligned with `base_link`.
- Default limits are 0.8 m/s forward, 0.3 m/s sideways and 1.0 rad/s. The footprint is 0.28 x 0.22 m, with 0.15 m minimum obstacle distance and 0.30 m inflation. Change these for another robot.
- The default `ep_sn` is the serial number of one specific robot. Pass your own number or set `ep_ip`.
- The D435i must plug into the onboard computer, not the EP's Type-C port. On USB 2.0 the color image is unavailable and the camera keeps disconnecting.
- The README gives two conflicting map layouts: `maps/2d/<name>/` and `maps/<name>/`. Check where `save_map.sh` writes before passing `map_file`.
- The README reports no measured mapping accuracy, drift or navigation results. It says 3D maps are meant for future 3D navigation; current navigation uses the 2D map.
- MIT license. The driver was ported from a ROS 2 version that the README does not link. The README is in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
