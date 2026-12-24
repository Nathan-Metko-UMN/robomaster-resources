# ROS2_navigation_littlecar: ESP32-S3 and Nav2 practice car, QDU VRobot, 2025

<!-- source: https://github.com/QDU-VRobot/ROS2_navigation_littlecar -->
<!-- section: learning/robotics-courses -->
<!-- about: Practice ROS 2 car from Qingdao University's VRobot: ESP32-S3 motor control over micro-ROS, with a NUC running slam_toolbox and Nav2 with an RPLIDAR. -->

A small four-motor car that maps a room and drives to goals with ROS 2 Nav2. An ESP32-S3 handles motor control and odometry; a NUC runs mapping and navigation. It is a learning project from VRobot (Qingdao University) based on FishROS code, not a competition robot.

[Repository](https://github.com/QDU-VRobot/ROS2_navigation_littlecar) · C++ · WEILAI (Qingdao University) · 2025 · license: not stated · last change 2025-06-18

## What you need

- ESP32-S3 board (embedded controller)
- NUC (onboard computer) with ROS 2; the micro-ROS packages are cloned from their `humble` branches
- Car chassis with four motors (models not stated)
- RPLIDAR lidar (model not stated; driver package `rplidar_ros` is included)
- Serial link between NUC and ESP32, default 115200 baud on USB0
- PlatformIO to build and flash the ESP32 code
- `micro-ROS-Agent` and `micro_ros_msgs`, cloned separately
- ROS 2 packages used by the commands: `slam_toolbox`, Nav2, `nav2_map_server`, `teleop_twist_keyboard`, rviz2

## Build and run

1. In `upper_computer/src/`, run `git clone https://github.com/micro-ROS/micro-ROS-Agent.git -b humble` and `git clone https://github.com/micro-ROS/micro_ros_msgs.git -b humble`.
2. Build the workspace with `colcon build`, then `source install/setup.bash`. The README does not name the directory; `upper_computer/` is the one that holds `src/`.
3. Flash `lower_computer/` to the ESP32 over serial with PlatformIO. If your wiring differs, change the control pins in the main program first.
4. Start the base with `ros2 launch mybot_bringup bringup.launch.py`, then reset the ESP32 so it reconnects to the NUC.
5. To map, run `ros2 launch slam_toolbox online_async_launch.py use_sim_time:=False` in a new terminal and drive with `ros2 run teleop_twist_keyboard teleop_twist_keyboard`.
6. In `upper_computer/src/mybot_navigation2/maps`, save the map with `ros2 run nav2_map_server map_saver_cli -f room`. If you use another name, update it in `mybot_navigation2/launch/navigation2.launch.py`.
7. With the base still running, start navigation with `ros2 launch mybot_navigation2 navigation2.launch.py use_sim_time:=False`.
8. In rviz2, set the starting pose with `2D Pose Estimate`, then send a target with `Nav2 Goal`.

## Where things are

| Path | What is there |
|---|---|
| `lower_computer/src/` | ESP32 main program, including the control pin settings |
| `lower_computer/lib/` | Libraries, including the Kalman filter and PID control |
| `lower_computer/platformio.ini` | PlatformIO build configuration |
| `upper_computer/src/mybot_bringup/` | Base startup launch file and chassis coordinate transforms |
| `upper_computer/src/mybot_description/` | URDF model of the car |
| `upper_computer/src/mybot_navigation2/config/nav2_params.yaml` | Nav2 tuning parameters |
| `upper_computer/src/mybot_navigation2/launch/navigation2.launch.py` | Navigation launch file; sets which map is loaded |
| `upper_computer/src/mybot_navigation2/maps` | Saved maps (`.pgm` and `.yaml`) |
| `upper_computer/src/rplidar_ros/` | RPLIDAR driver package |

## Good to know

- Control split: the ESP32 publishes the `odom` topic and subscribes to `cmd_vel`, then uses kinematics, PID and a Kalman filter to set the four motor speeds. Nav2 on the NUC publishes `cmd_vel`.
- The README does not give the wheel type, motor models, motor drivers, wiring diagram, chassis dimensions or parts list, so the car cannot be reproduced from the README alone.
- No measured results are given for speed, odometry drift or navigation accuracy.
- The README describes no RoboMaster functions such as referee system, gimbal, shooter or auto-aim.
- For another robot, expect to change the ESP32 pins, the kinematics, the URDF, the transforms in `mybot_bringup` and `nav2_params.yaml`.
- The README does not state the ROS 2 or Ubuntu version. The `humble` branches of the micro-ROS packages point to ROS 2 Humble.
- No license is stated. The README says related code comes from FishROS open-source work and links its teaching code at https://gitee.com/ohhuo/ros2bookcode.
- The repository was created and last changed on the same day, 2025-06-18, so it shows no later maintenance.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
