# TUP2023-Sentry-Framework: ROS 2 sentry stack, TUP (Shenyang Aerospace University), 2023

<!-- source: https://github.com/tup-robomaster/TUP2023-Sentry-Framework -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: TUP's 2023 ROS 2 Galactic sentry framework with Mid-360 navigation, auto-aim, perception and decision in submodules; mapping is documented, running navigation is not. -->

Top-level repository of TUP's 2023 sentry software on ROS 2 Galactic: auto-aim, decision, navigation and 360 degree perception. This is the LIO branch, which navigates with a Mid-360 lidar. It holds the README, four scripts and submodule links. Mapping is documented; running navigation is not.

[Repository](https://github.com/tup-robomaster/TUP2023-Sentry-Framework) · Shell · TUP (Shenyang Aerospace University) · 2023 · license: GPL-3.0 · last change 2023-09-22

## What you need

- Ubuntu 20.04 LTS with ROS 2 Galactic (apt)
- CMake 3.22, OpenCV 4.6.0, Ceres 2.1.0, Eigen 3.4.0, matplotlib-cpp
- OpenVINO toolkit 2022.3 LTS, built from source
- Livox Mid-360 lidar, 1 unit, for navigation
- Daheng MER-139 industrial camera, 1 unit, for auto-aim
- KS2A543 USB cameras, 4 units, for all-around perception
- Intel NUC11 with RTX 2060 as onboard computer (table lists 1, text says 2)
- Network switch between the NUC and the Mid-360
- Embedded controller connected by USB-CDC virtual serial port

## Build and run

1. Start mapping: `cd scripts`, then `bash octo_mapping_fastlio.sh`, or `bash octo_mapping_liosam.sh` for LIO-SAM. Watch the result in rviz2.
2. After mapping, open a new terminal in the workspace, run `source install/setup.bash`, then save the octree map: `ros2 launch octomap_server octomap_saver.launch.xml`. View it with octovis.
3. In the same mapping session save the point cloud. FAST-LIO: `ros2 service call /map_save std_srvs/srv/Trigger`. LIO-SAM: `ros2 service call /lio_sam/save_map lio_sam/srv/SaveMap`
4. Set `pcd_file_path`, `map_frame_id` and the filters in `TUP2023-Sentry-Nav/grid_map/grid_map_demos/config/pcd_to_gridmap_demo.yaml`.
5. If the cloud must be flipped, shifted or filtered first, edit `pcl_grid_config.yaml` in the same config folder.
6. Make the 2.5D elevation map: `ros2 launch grid_map_demos pcd_to_gridmap_demo_launch` (name as printed in the README). View `/elevation_grid` and `slope_grid` in rviz.
7. Save the grid map: `ros2 run nav2_map_server map_saver_cli -f your_map_name -t /your_map_topic_name`
8. Clean stray pixels in the saved grid map with GIMP. The README says it can then be used directly by Nav2.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/tup-robomaster/TUP2023-Sentry-Framework/blob/lio_wip/README.md) | Hardware list, software versions, layer design, serial packet tables and mapping steps |
| [`.gitmodules`](https://github.com/tup-robomaster/TUP2023-Sentry-Framework/blob/lio_wip/.gitmodules) | Submodule list; the module code is not in this repository |
| [`scripts/octo_mapping_fastlio.sh`](https://github.com/tup-robomaster/TUP2023-Sentry-Framework/blob/lio_wip/scripts/octo_mapping_fastlio.sh) | Starts mapping with FAST-LIO |
| [`scripts/octo_mapping_liosam.sh`](https://github.com/tup-robomaster/TUP2023-Sentry-Framework/blob/lio_wip/scripts/octo_mapping_liosam.sh) | Starts mapping with LIO-SAM |
| [`scripts/totalbringup_fastlio.sh`](https://github.com/tup-robomaster/TUP2023-Sentry-Framework/blob/lio_wip/scripts/totalbringup_fastlio.sh) | By its name, full system start with FAST-LIO; not explained in the README |
| [`scripts/totalbringup_liosam.sh`](https://github.com/tup-robomaster/TUP2023-Sentry-Framework/blob/lio_wip/scripts/totalbringup_liosam.sh) | By its name, full system start with LIO-SAM; not explained in the README |
| [`pic/`](https://github.com/tup-robomaster/TUP2023-Sentry-Framework/tree/lio_wip/pic) | Seven files, by the folder name the README pictures |

## Good to know

- The README gives no clone, submodule or build commands. The save commands assume a workspace that is already built.
- The navigation chapter is commented out in the README source and stops at the heading for relocalization setup. The `totalbringup` scripts are not described either.
- Three layers: Task (Autoaim, Decision, Navigation, Perception), Interface (ROS device drivers, serial link) and Hardware. The split separates hardware from application code so the program is easier to port.
- The three packets sent to the embedded controller are 64 bytes: byte 0 is the header, byte 1 the mode, byte 2 CRC8, bytes 62-63 CRC16. Headers are 0xA5 aim, 0xB5 navigation, 0xC5 decision.
- Aim packets carry pitch, yaw, distance and four flags. Navigation packets carry linear and angular velocity (XYZ). Decision packets carry a gimbal angle. Packets coming back from the controller are not documented.
- Four maps are involved: the octree map for relocalization, the point cloud as source for the 2.5D elevation map, and the grid map made from that as the global map for Nav2.
- Open items named by the team: heavy point cloud to 2.5D conversion, relocalization cost and error handling, a proper launch and URDF package, better FAST-LIO support and a fuller tutorial.
- No performance figures are given; a LIO-SAM and FAST-LIO comparison is still on the to-do list. The team says the program has many shortcomings because it had few developers.
- License is GPL-3.0. The last change was in September 2023. Module details are in the README of each submodule repository.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
