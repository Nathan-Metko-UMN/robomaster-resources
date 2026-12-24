# Taurus (SCAU) 2023 sentry navigation: 2D LiDAR localization and path tracking in ROS

<!-- source: https://github.com/SCAU-RM-NAV/rm2023_auto_sentry_ws -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS Noetic sentry navigation from Taurus (2023) using a 2D LiDAR, ICP and EKF localization, PID path tracking while spinning, and a simulated RMUC field. -->

ROS Noetic workspace for sentry localization and navigation with a low-cost 2D LiDAR, by team Taurus of South China Agricultural University. It contains ICP localization, a PID path tracker and a Gazebo simulation of the RMUC field. The README says some documentation was left to be added later.

[Repository](https://github.com/SCAU-RM-NAV/rm2023_auto_sentry_ws) · C++ · Taurus (South China Agricultural University) · 2023 · license: not stated · last change 2026-07-23 · **[Code tour](../code-tours/scau-rm-nav-rm2023-auto-sentry-ws.md)**

## What you need

- Ubuntu 20.04
- ROS Noetic
- `ros-noetic-navigation` package
- `ros-noetic-robot-localization` package (EKF)
- 2D LiDAR (the README names no model; the library index lists a Slamtec A2)
- Odometry and IMU data for the EKF
- Team's onboard computer: industrial PC with Intel i7-1165G7

## Build and run

1. Install dependencies: `sudo apt-get install ros-noetic-navigation ros-noetic-robot-localization`. Install any other package the build or launch reports missing the same way.
2. Clone into a catkin workspace: `cd ~/catkin_ws/src`, then `git clone https://github.com/SCAU-RM-NAV/rm2023_auto_sentry_ws.git`
3. Build from the workspace root: `cd ~/catkin_ws`, then `catkin_make`
4. Load the workspace: `source ~/catkin_ws/devel/setup.bash`
5. Start the simulation: `roslaunch simple_meca_car race.launch`
6. Start localization and navigation: `roslaunch auto_nav navi_simple_meca_car_pid.launch`

## Where things are

| Path | What is there |
|---|---|
| `src/scan_to_map/src/scan_to_map_location.cpp` | ICP matching of LiDAR scans against the map |
| `src/scan_to_map/param/icp_params.yaml` | ICP matching parameters |
| `src/scan_to_map/param/robot_localization.yaml` | EKF settings for the robot_localization package |
| `src/scan_to_map/launch/` | Launch files for ICP localization and the EKF |
| `src/auto_nav/src/pid_position_follow.cpp` | PID path tracking code |
| `src/auto_nav/launch/` | Launch files for navigation, the PID tracker and an AMCL setup |
| `src/auto_nav/config/point_pid_params/` | Costmap and TEB local planner parameters |
| `src/auto_nav/map/` | RMUC field map, `rmuc_map_draw.pgm` and `.yaml` |
| `src/roborts_msgs/` | Custom messages and services, including `Relocate.srv` for relocalization |
| `src/simple_meca_car/launch/race.launch` | Simulation launch file |
| `src/simple_meca_car/urdf/waking_robot.xacro` | Simulated robot model |
| `src/simple_meca_car/world/RMUC_world/` | RMUC field model and world file |

## Good to know

- The team moved away from plain AMCL because wheel slip and projectiles on the floor corrupt odometry, and its particle filter converges too slowly while the robot is spinning or moving fast.
- Odometry supplies the odom to base_link transform. ICP matches the scan to the map for a global pose, and an EKF fuses that pose with odometry and IMU data to maintain map to odom.
- The README says 3D LiDAR odometry can also supply the odom to base_link transform, with better results.
- Relocalization rotates the scan and runs ICP in a brute-force search for the best match. The README says it works except in extreme cases such as the robot being stuck on a slope.
- The tracker takes a section of the global path set by a lookahead distance, smooths it with a Bezier curve and follows it with position PID. Angular velocity mapping lets the robot navigate while spinning.
- The README gives no measured accuracy, update rate or CPU load. For detailed algorithms it points to the team's technical report (72 pages per the library index): https://bbs.robomaster.com/article/9453?source=4
- The README documents startup only in simulation. It has no steps for LiDAR drivers, the link to the embedded controller, or tuning on a real robot.
- For another robot or field, expect to change the map, the costmap, ICP and EKF parameters, and the robot model.
- No license is stated, so reuse terms are unclear. The README also links the team's 2022 automatic infantry workspace, `rm2022_auto_infantry_ws`.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
