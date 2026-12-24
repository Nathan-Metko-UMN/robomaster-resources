# ROS2_RM_Navigation: ROS 2 Nav2 navigation for RoboMaster, simulation and real robot (2026)

<!-- source: https://github.com/laohao78/ROS2_RM_Navigation -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble and Nav2 workspace for a Livox Mid360 omnidirectional robot, with Fast-LIO or Point-LIO, TEB planning, Gazebo RMUL/RMUC maps and a real-robot setup guide. -->

A ROS 2 Humble workspace that maps, localizes and navigates an omnidirectional robot with a Livox Mid360 lidar and IMU. It runs in Gazebo Classic on RMUL/RMUC maps or on a real robot through separate launch files. Published by GitHub user laohao78; the README names no team and shows no test results.

[Repository](https://github.com/laohao78/ROS2_RM_Navigation) · C++ · 2026 · license: MIT · last change 2026-04-23

## What you need

- Ubuntu 22.04 LTS
- ROS 2 Humble
- Gazebo Classic 11.10.0 or later (simulation)
- GCC 11 or later
- Livox Mid360 lidar (real robot)
- 9-axis IMU
- Livox-SDK2, built from source
- ROS packages: navigation2, nav2-bringup, slam-toolbox, pointcloud-to-laserscan

## Build and run

1. Install dependencies: `sudo apt install ros-humble-navigation2 ros-humble-nav2-bringup ros-humble-slam-toolbox ros-humble-pointcloud-to-laserscan gazebo-classic`
2. Clone `https://github.com/Livox-SDK/Livox-SDK2.git`, then in a `build` folder run `cmake .. && make -j && sudo make install`
3. In the workspace root run `colcon build --symlink-install`, then `source install/setup.bash`
4. Map in simulation: `ros2 launch rm_nav_bringup bringup_sim.launch.py world:=RMUL2026H mode:=mapping lio:=fastlio lio_rviz:=False nav_rviz:=True`
5. Navigate on a known map: same launch file with `mode:=nav localization:=slam_toolbox` (or `amcl`, `icp`). `lio:=pointlio` selects Point-LIO.
6. Real robot: under `src/rm_nav_bringup/config/reality/` set the lidar IP in `MID360_config.json`, the lidar offset in `measurement_params_real.yaml` and `sensor_height` in `segmentation_real.yaml`
7. Real robot: run `bringup_real.launch.py` with `world:=YOUR_MAP_NAME` and `mode:=mapping`, later `mode:=nav`; other arguments as in simulation
8. Save the point cloud: set `pcd_save_en: true` and `pcd_path` in `fastlio_mid360_real.yaml`, then `ros2 service call /map_save std_srvs/srv/Trigger`. Save the grid map from the SLAM Toolbox panel in RViz.

## Where things are

| Path | What is there |
|---|---|
| `src/rm_nav_bringup/` | Launch files, configuration, maps and point clouds; start here |
| `src/rm_nav_bringup/config/reality/` | Real-robot settings: lidar IP, lidar pose, ground segmentation, Fast-LIO |
| `src/rm_nav_bringup/map/` | Grid maps (.yaml and .pgm), named after the world argument |
| `src/rm_nav_bringup/PCD/` | Point cloud maps (.pcd) |
| `src/driver/` | Livox driver and SDK, and rm_serial_driver for serial communication |
| `src/gazebo/` | RoboMaster simulation worlds and Livox lidar simulation |
| `src/localization/` | FAST_LIO, point_lio and icp_registration |
| `src/navigation/` | TEB local planner, costmap_converter and the Nav2 integration package rm_navigation |
| `src/processing/` | IMU complementary filter, ground segmentation, point cloud to laser scan |
| [`mainuse.md`](https://github.com/laohao78/ROS2_RM_Navigation/blob/master/mainuse.md) | Top-level document not described in the README; contents not reviewed |
| [`sh/`](https://github.com/laohao78/ROS2_RM_Navigation/tree/master/sh) | Top-level folder, probably shell scripts; not described in the README |

## Good to know

- Global planning uses Dijkstra through NavfnPlanner; local planning uses TEB. The costmap combines static, obstacle, inflation and spatio-temporal voxel layers.
- The README gives about 10 Hz output for Fast-LIO and 100+ Hz for Point-LIO. It reports no localization accuracy, driving speed or competition results.
- World names listed in the README are `RMUL`, `RMUC` and `RMUL2026H`. For a real robot, `world` is the name of your own map files.
- The README does not document the serial protocol to the embedded controller, so expect to read or adapt `rm_serial_driver` for your robot.
- Build commands use the author's path `/home/ros2/Desktop/MY_nav`; replace it with your workspace path. The README has no clone command for this repository.
- Paths are inconsistent: the velocity test script is given under `src/rm_driver/`, but the project tree puts `rm_serial_driver` under `src/driver/`.
- The README's lidar detection advice checks `/dev/ttyACM*` and `/dev/ttyUSB*`, yet the Mid360 is configured by IP address. Check the network settings as well.
- For localization drift, the README suggests adjusting the LIO motion model, checking the ground segmentation height and raising the SLAM Toolbox loop closure threshold.
- The repository is MIT licensed. It bundles other projects such as Fast-LIO, Point-LIO and TEB, so check the license of each package before reuse.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
