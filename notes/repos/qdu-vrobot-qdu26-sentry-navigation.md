# qdu26_sentry_navigation: ROS 2 Nav2 sentry navigation, Qingdao University Future, 2026

<!-- source: https://github.com/QDU-VRobot/qdu26_sentry_navigation -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble and Nav2 navigation for Qingdao University's 2026 sentry, using Odin1 for odometry and relocalization fused with a Livox MID360 lidar. -->

Autonomous navigation stack for the 2026 sentry of team Future (Qingdao University), adapted from SMBU PolarBear's 2025 code. It fuses Odin1 and Livox MID360 lidar data and drives the chassis through Nav2. It ships launch scripts and maps, but the README lists three unsolved problems.

[Repository](https://github.com/QDU-VRobot/qdu26_sentry_navigation) · C++ · WEILAI (Qingdao University) · 2026 · license: Apache-2.0 (navigation package); CC BY-NC-SA 4.0 (post) · last change 2026-07-21

## What you need

- Ubuntu 22.04 with ROS 2 Humble (no other versions tested)
- Odin1 lidar (odometry and relocalization)
- Livox MID360 lidar (its IMU is used for gimbal rotation compensation)
- `odin_ros_driver`, cloned and built separately
- `ros2_libxr` for the link to the embedded controller, or your own replacement
- Nav2
- git-lfs, python3-pip, and `xmacro` from pip
- Git submodules: robot description, pcd2pgm, sdformat_tools, livox_ros_driver2, pb_nav2_plugins, pursuit controller, pointcloud_to_laserscan

## Build and run

1. Install tools: `sudo apt install -y git python3-pip git-lfs` and `pip3 install xmacro`. Build `odin_ros_driver` and `ros2_libxr` in their own workspaces.
2. Clone with submodules: `git clone --recurse-submodules https://github.com/QDU-VRobot/qdu26_sentry_navigation.git ~/codes/qdu26_sentry_mix`
3. In the repository root: `rosdep install -r --from-paths src --ignore-src --rosdistro $ROS_DISTRO -y`, then `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release`, then `source install/setup.bash`.
4. Edit the robot description package for your robot, and change the absolute paths in the start scripts.
5. New map: set the Odin1 driver to SLAM mode and drive around while `./save_pcd.sh <name>.pcd 0.05` runs. Save Odin1's own map separately (see its driver docs), then stop the script with Ctrl+C.
6. Move the PCD to `src/pcd2pgm/pcd`, set its path in `src/pcd2pgm/config/pcd2pgm.yaml`, and run `ros2 launch pcd2pgm pcd2pgm_launch.py`. If the grid's angle or height is wrong in RViz, adjust that YAML.
7. Save the grid with `ros2 run nav2_map_server map_saver_cli -f <name>` and move the `.pgm` and `.yaml` files to `qdu2026_nav_bringup/map/`.
8. With the driver in relocalization mode and an Odin1 map present, run `./nav_start.sh rmuc`. For odometry only, set the driver to odometry mode and run `./nav_start_wr.sh rmuc`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-VRobot/qdu26_sentry_navigation/blob/master/README.md) | Main document: data flow, TF tree, build, start, mapping, key parameters (Chinese) |
| [`nav_start.sh`](https://github.com/QDU-VRobot/qdu26_sentry_navigation/blob/master/nav_start.sh) | Starts everything; waits for Odin1 relocalization before Nav2 |
| [`nav_start_wr.sh`](https://github.com/QDU-VRobot/qdu26_sentry_navigation/blob/master/nav_start_wr.sh) | Starts without relocalization, using a fixed zero map-to-odom transform |
| [`save_pcd.sh`](https://github.com/QDU-VRobot/qdu26_sentry_navigation/blob/master/save_pcd.sh) | Accumulates the Odin1 SLAM cloud into a PCD file |
| [`src/qdu2026_sentry_nav/qdu2026_nav_bringup/config/nav2_params.yaml`](https://github.com/QDU-VRobot/qdu26_sentry_navigation/blob/master/src/qdu2026_sentry_nav/qdu2026_nav_bringup/config/nav2_params.yaml) | One parameter file for all nodes |
| [`src/qdu2026_sentry_nav/qdu2026_nav_bringup/launch/`](https://github.com/QDU-VRobot/qdu26_sentry_navigation/tree/master/src/qdu2026_sentry_nav/qdu2026_nav_bringup/launch) | Launch files for bringup, localization, navigation, SLAM and RViz |
| [`src/qdu2026_sentry_nav/qdu2026_nav_bringup/behavior_trees/`](https://github.com/QDU-VRobot/qdu26_sentry_navigation/tree/master/src/qdu2026_sentry_nav/qdu2026_nav_bringup/behavior_trees) | Nav2 behavior trees, including recovery behavior |
| [`src/qdu2026_sentry_nav/qdu2026_nav_bringup/map/`](https://github.com/QDU-VRobot/qdu26_sentry_navigation/tree/master/src/qdu2026_sentry_nav/qdu2026_nav_bringup/map) | Grid maps: rmuc, rmul and kongbai |
| [`src/qdu2026_sentry_nav/odin1_integration/src/pointcloud_fusion_node.cpp`](https://github.com/QDU-VRobot/qdu26_sentry_navigation/blob/master/src/qdu2026_sentry_nav/odin1_integration/src/pointcloud_fusion_node.cpp) | Merges both lidar clouds and removes points on the robot's own body |
| [`src/qdu2026_sentry_nav/odin1_integration/src/approach_velocity_controller.cpp`](https://github.com/QDU-VRobot/qdu26_sentry_navigation/blob/master/src/qdu2026_sentry_nav/odin1_integration/src/approach_velocity_controller.cpp) | Slows the robot near the goal to stop it circling the target |
| [`src/qdu2026_sentry_nav/sensor_scan_generation/`](https://github.com/QDU-VRobot/qdu26_sentry_navigation/tree/master/src/qdu2026_sentry_nav/sensor_scan_generation) | Cloud deskew, odom-to-base transform and gimbal rotation compensation |
| [`src/qdu2026_sentry_nav/fake_vel_transform/`](https://github.com/QDU-VRobot/qdu26_sentry_navigation/tree/master/src/qdu2026_sentry_nav/fake_vel_transform) | Converts velocity commands from the gimbal yaw frame to the chassis frame |

## Good to know

- Unsolved: the point cloud rotates while the gimbal scans, and the error grows with gimbal speed. The team's workaround is to stop gimbal scanning while the robot drives.
- Unsolved: Odin1 and MID360 timestamps do not align well, so cloud fusion needs more tuning. The sync window is 0.15 s; a smaller value can drop frames.
- The robot cannot build a map while navigating.
- Odin1 relocalizes against its own private map format. The PCD file is only used to make the PGM obstacle map, so both maps must be made for a new field.
- Terrain analysis covers a 5 m radius for the local costmap and 20 m for the global costmap. An omnidirectional PID pursuit controller follows the path.
- For another robot, check the self-filter box (half-length 0.35 m in x and y, height 0.6 m, bottom at -0.4 m) and the lidar mounting transforms.
- Gimbal compensation (factor 0.35, filter 0.2) uses absolute angular rate from `/livox/imu`. The README warns against joint_states angles, because chassis rotation would then be compensated wrongly.
- GitHub states no license for the repository, but there is a LICENSE file in `src/qdu2026_sentry_nav/`. Read it before reuse.
- The README gives no measured accuracy or speed, no match results, and no onboard computer model.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
