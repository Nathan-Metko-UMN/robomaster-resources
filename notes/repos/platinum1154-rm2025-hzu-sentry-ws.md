# rm2025_hzu_sentry_ws: ROS 2 sentry navigation with two 2D lidars (2025 season)

<!-- source: https://github.com/Platinum1154/rm2025_hzu_sentry_ws -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble sentry navigation workspace using two YDLIDAR X3 2D lidars, Gmapping, rf2o odometry and Nav2, with HP-based patrol or resupply goals. -->

ROS 2 Humble workspace that lets a RoboMaster sentry map a field, patrol set points and retreat to resupply at low HP. It merges two YDLIDAR X3 scans, drives with Nav2 and sends speed commands to the embedded controller over serial. The name suggests a team called HZU; the README names no team and gives no test results.

[Repository](https://github.com/Platinum1154/rm2025_hzu_sentry_ws) · C++ · 2025 · license: MIT per README (no LICENSE file in repo) · last change 2026-05-18

## What you need

- Ubuntu 22.04
- ROS 2 Humble with colcon and Python 3
- Nav2 (`ros-humble-navigation2`, `ros-humble-nav2-bringup`)
- Two YDLIDAR X3 2D lidars, one front and one rear
- YDLIDAR SDK (a zip is in the repository) and the bundled `ydlidar_ros2_driver`
- Gmapping and rf2o laser odometry, both included in `src/`
- Serial link to an embedded controller that uses the same data format
- gnome-terminal, used by the launch script

## Build and run

1. Install ROS 2 Humble, then use apt to add `ros-humble-navigation2`, `ros-humble-nav2-bringup`, `ros-humble-rviz2`, `ros-humble-tf2-tools` and `python3-colcon-common-extensions`. The README's full list also has slam-toolbox and rqt tools.
2. In the workspace root run `source /opt/ros/humble/setup.bash`, `colcon build`, then `source install/setup.bash`.
3. Replace `/home/dt46/rm2025_hzu_sentry_ws` in `begin.sh` with your own path, for both the setup file and the map. Check lidar serial port names and permissions.
4. Start lidars, transforms and related nodes with `ros2 launch bot_navigation2 test_all.launch.py`.
5. To map, also run `ros2 launch slam_gmapping test_gmapping.launch.py`, watch in `rviz2`, then save with `ros2 run nav2_map_server map_saver_cli -t map -f slam_map`.
6. To navigate, run `ros2 launch bot_navigation2 navigation2.launch.py use_sim_time:=False slam:=False map:=<path to slam_map.yaml>`.
7. Start each in its own terminal with `ros2 run map_tools <node>`: `odo`, `nav2_to_goal`, `cmd_vel2serial.py`, `serial_port`. Run `clear_cost_map` to clear false obstacles.
8. Once each module works alone, run `chmod +x begin.sh` and `./begin.sh` to start the full navigation set in terminal tabs.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/Platinum1154/rm2025_hzu_sentry_ws/blob/master/readme.md) | Main guide in Chinese: modules, build, mapping, navigation and debug commands |
| [`begin.sh`](https://github.com/Platinum1154/rm2025_hzu_sentry_ws/blob/master/begin.sh) | One-step start script for navigation; contains fixed paths |
| `src/bot_navigation2/` | Nav2 launch files, cost map and planner settings, RViz setup |
| `src/map_tools/` | Lidar merging, static transforms, goal selection, odometry, serial output, cost map clearing |
| `src/slam_gmapping/` | ROS 2 wrapper and launch files for Gmapping |
| `src/openslam_gmapping/` | Underlying Gmapping code |
| `src/rf2o_laser_odometry-ros2/` | Odometry from matching consecutive laser scans |
| `src/rm_serial_python/` | Python serial node, for debugging or replacing some C++ serial nodes |
| `src/rm_interfaces/` | Custom ROS 2 messages for navigation, decisions and serial data |
| `src/ydlidar_ros2_driver-master/` | YDLIDAR driver with a launch file for each X3 |
| [`slam_map.yaml`](https://github.com/Platinum1154/rm2025_hzu_sentry_ws/blob/master/slam_map.yaml) | Settings for the current navigation map; the image is `slam_map.pgm` |
| [`readme_old.md`](https://github.com/Platinum1154/rm2025_hzu_sentry_ws/blob/master/readme_old.md) | Older README, not reviewed for this note |

## Good to know

- Data flow: two lidars, merged scan, Gmapping or rf2o odometry, Nav2, `/cmd_vel`, `cmd_vel2serial.py`, `serial_port`, embedded controller.
- `nav2_to_goal` picks patrol or resupply points from robot state, HP and match stage. The README gives no HP thresholds or point coordinates, so look for them in the source.
- The README does not document the serial packet format. The embedded controller must match what the nodes send, so expect to read the code and adapt one side.
- Another robot will need its own lidar transforms, serial device names, map, goal points and probably Nav2 settings.
- `begin.sh` launches `navigation2_copy.launch.py`, while the manual steps use `navigation2.launch.py`. The README does not explain the difference.
- The README warns against mixing mapping and navigation with the wrong map frame. Check the transform tree before starting.
- No speed, localization accuracy, computer model or match results are given.
- The README says MIT License and points to a `LICENSE` file, but no such file is in the top-level list and GitHub shows no license. Ask the author before reuse.
- The README's folder tree lists `begin2.sh`, which is absent from the top-level file list. `Camera/`, `vis_begin.sh` and the three point cloud files are present but not explained.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
