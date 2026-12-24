# Hust_Sentry_SLAM: ROS Noetic sentry navigation stack, HUST, RoboMaster 2023

<!-- source: https://github.com/WWho22/Hust_Sentry_SLAM -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: HUST's 2023 sentry navigation stack for ROS Noetic and a Livox MID360, using Point-LIO mapping, DLO localization and move_base with TEB planning. -->

Navigation code for the 2023 sentry of Huazhong University of Science and Technology. Point-LIO builds the field map, DLO localizes the robot, and move_base with TEB plans paths around obstacles. It covers lidar input through serial output and match decisions, with known gaps such as no relocalization.

[Repository](https://github.com/WWho22/Hust_Sentry_SLAM) · C++ · LANGYA (Huazhong University of Science and Technology) · 2023 · license: not stated · last change 2023-09-22

## What you need

- Ubuntu 20.04
- ROS Noetic (ROS 1)
- Eigen and other dependencies the README does not list
- Livox MID360 lidar
- Livox-SDK2 (included) and livox_ros_driver2
- Team's onboard computer: Intel NUC (Phantom Canyon), i7-1165G7, RTX 2060
- Serial link to the embedded controller for navigation; a second one serves auto-aim
- Omni wheel or mecanum wheel chassis (the team built both)

## Build and run

1. Install ROS Noetic and the dependencies on Ubuntu 20.04, then build the navigation workspace: `cd SLAM_2d`, `catkin_make`.
2. Build DLO and the lidar driver by following their upstream guides: `vectr-ucla/direct_lidar_odometry` and `Livox-SDK/livox_ros_driver2` on GitHub.
3. Start the lidar: `roslaunch livox_ros_driver2 MID360.launch`. It publishes `/livox/lidar` and `/livox/imu`.
4. Make the map: run Point-LIO to save a PCD point cloud, then convert it to a 2D grid map with the `pcd_to_map` package. The README gives no build or launch commands for either.
5. Place the robot at its starting position in the patrol zone, then start localization: `roslaunch direct_lidar_odometry dlo.launch`.
6. Flatten the cloud to a 2D scan: `roslaunch pointcloud_to_laserscan point_to_scan.launch`. Remove returns from the robot's own gimbal: `roslaunch laser_filters angularBounds.launch`.
7. Start serial communication with `robotStart.launch`. The README spells the package `rm_uasrt`, but the folder is `rm_usart`, so try `roslaunch rm_usart robotStart.launch`.
8. Start navigation: `roslaunch auto_navigation move_base_Teb01.launch`. For matches, `ALL_SLAM.sh` starts localization, filtering, navigation and serial at boot.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/WWho22/Hust_Sentry_SLAM/blob/main/README.md) | Overview, launch commands and the team's list of planned improvements (Chinese) |
| [`ALL_SLAM.sh`](https://github.com/WWho22/Hust_Sentry_SLAM/blob/main/ALL_SLAM.sh) | Autostart script; shows which parts are launched together |
| [`software_Overview.png`](https://github.com/WWho22/Hust_Sentry_SLAM/blob/main/software_Overview.png) | Software diagram, judging by its name |
| [`overview.png`](https://github.com/WWho22/Hust_Sentry_SLAM/blob/main/overview.png) | Hardware block diagram, judging by its name |
| `SLAM_2d/src/auto_navigation` | move_base navigation package with the TEB planner |
| `SLAM_2d/src/rm_usart` | Serial communication and match decision code |
| `SLAM_2d/src/pointcloud_to_laserscan` | Projects the 3D point cloud onto a 2D plane |
| `SLAM_2d/src/laser_filters-noetic-devel` | Scan filters, used to remove the robot's own gimbal |
| `SLAM_3d/DLO` | DLO lidar odometry, used for localization |
| `SLAM_3d/ws_livox` | Workspace for the Livox lidar driver |
| `pointlio/src/Point-LIO` | Point-LIO mapping algorithm |

## Good to know

- Mostly an integration of open-source packages. The team says it chose mature frameworks because of schedule and planning limits.
- No relocalization: DLO needs the robot to start at a set position in the patrol zone. The team suggests adding relocalization, possibly with help from the radar station.
- The point cloud filter lets slopes through as obstacles. Suggested fixes include voxel filtering, surface normals and clustering of robot point clouds.
- Decisions use a simple state machine fed by referee system and drone operator data, with states such as taking the outpost, patrolling with auto-aim and returning to defend the base. The team says it adapts poorly to changing matches.
- Motion control ignores how the chassis responds. The team suggests an LQR or MPC trajectory tracker as future work.
- The sentry had two designs: an omni wheel chassis with two gimbals for more firepower and all-round auto-aim, and a lighter mecanum wheel chassis with one gimbal and a lower center of mass.
- For another robot, expect to replace the map, the angular filter for gimbal blockage, the serial code and the TEB settings. The README does not document the serial protocol or tuning parameters.
- The README gives no measured localization error, speed or CPU load. It only links a video of an uphill navigation test.
- No license is stated for the repository as a whole. Check the bundled third-party packages separately. The last change was in September 2023.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
