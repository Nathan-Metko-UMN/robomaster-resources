# YH_Sentry_nav_2026: ROS 2 sentry navigation stack, Yiheng (BIT Zhuhai), RM2026

<!-- source: https://github.com/normaldreammaker/YH_Sentry_nav_2026 -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble navigation stack for a 2026 sentry with a Livox MID-360: Point-LIO odometry, A* and MINCO planning, and an MPC that sends chassis velocity over serial. -->

Autonomous navigation for the RoboMaster 2026 sentry of team Yiheng (Beijing Institute of Technology, Zhuhai). It covers the full chain from Livox MID-360 lidar through odometry, path planning and MPC to velocity commands for an omni wheel chassis. The README gives no test or match results.

[Repository](https://github.com/normaldreammaker/YH_Sentry_nav_2026) · C++ · YIHENG (Beijing Institute of Technology, Zhuhai) · 2026 · license: Apache-2.0 · last change 2026-09-02

## What you need

- Livox MID-360 lidar
- Omnidirectional chassis whose embedded controller accepts velocity commands over serial
- Ubuntu 22.04 with ROS 2 Humble
- Livox SDK2 (version not stated)
- OSQP 0.6.3 and osqp-eigen 0.8.0, both built from source
- Eigen3 3.3 or newer, PCL 1.12 or newer, CMake 3.8 or newer
- navigation2 and nav2_bringup
- Onboard computer: model not stated

## Build and run

1. Clone: `git clone https://github.com/normaldreammaker/YH_Sentry_nav_2026.git`. Check that `src/livox_ros_driver2` and `src/small_point_lio` are not empty, since the README calls them submodules.
2. Install Livox SDK2 (no steps given). Clone OSQP with `--recursive -b release-0.6.3`, then osqp-eigen with `-b v0.8.0`. Build each in its own `build` folder: `cmake ..`, `make`, `sudo make install`.
3. From the workspace root, install ROS packages: `rosdep install --from-paths src --ignore-src -r -y`
4. Edit the lidar settings for your own unit in `src/livox_ros_driver2/config/MID360_config.json`.
5. First build: in `src/livox_ros_driver2` run `./build.sh humble`. Later builds: run `colcon build` in the workspace root.
6. Set the map offset, height filters and grid size in `path_planning.params.yaml`, and patrol points and speeds in `src/go_go_go/config/`. Field point clouds go in `src/small_point_lio/pcd/`.
7. Start everything, including RViz2: `source install/setup.bash`, then `ros2 launch nav_bringup start.launch.py`
8. Test with `ros2 topic pub /target_number std_msgs/msg/Int16 "data: 1"` (go to resupply point), send `data: 0` to stop, or click a target with the `2D Goal Pose` tool in RViz2.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/normaldreammaker/YH_Sentry_nav_2026/blob/main/README.md) | Chinese only: architecture diagram, topics, parameter tables, build steps |
| `src/nav_bringup/launch/` | `start.launch.py`, which starts the driver, odometry, planner, controller and RViz2 |
| `src/path_planning/include/` | Headers for A*, GridMap, MINCO and SafeCorridor |
| `src/path_planning/src/` | Planner node: perception, search and trajectory optimization |
| `src/path_planning/config/` | Planner parameters: map offset, height filters, grid size |
| `src/go_go_go/src/` | MPC controller and command dispatch |
| `src/go_go_go/include/` | SerialPort code for the link to the embedded controller |
| `src/go_go_go/config/` | Patrol point coordinates and speed settings |
| `src/livox_ros_driver2/` | Livox ROS 2 driver, including `config/MID360_config.json` |
| `src/small_point_lio/` | Point-LIO odometry and mapping, `config/mid360.yaml`, and `pcd/` for field maps |

## Good to know

- Planning runs A* with integer costs, extracts key points, builds a safe corridor of convex polygons, then optimizes with MINCO. A static map from a PCD file and live obstacles from the point cloud are kept separate.
- The controller is a linear MPC over x, y and yaw solved with OSQP: 20-step horizon at 0.1 s. Look-ahead distance adapts to path curvature and speed.
- Default limits are slow: 0.7 m/s and 0.8 m/s^2, with an early stop threshold of 0.15 m. Raise and retune them for a faster chassis.
- The embedded controller picks targets through `/target_number` (Int16): 0 emergency stop, 1 resupply, 2 power rune, 3 left, 4 right, 5 rear and 6 front patrol point. Decision logic is not described as part of this stack.
- Values tied to their robot and field: map to odom offset (3.5, 7.5), lidar 0.3 m above base_link, obstacle height filter -0.25 to 0.8 m, grid 280 x 150 (scaled by 10), all patrol points.
- The map to odom transform is static, and the README describes no relocalization. The start position must match the configured offset, and odometry drift would go uncorrected.
- The README does not document the serial protocol, the onboard computer, CPU load, or how to record a new field map. Expect to read the `go_go_go` source to connect your own chassis.
- License: the README says Apache-2.0 for the project and MIT for `small_point_lio`; `livox_ros_driver2` has its own license file. GitHub shows no license and the top level has no LICENSE file, so ask the authors before reuse.
- `small_point_lio` comes from a self-hosted Gitea server (yanceymc.cn), not GitHub. The top-level list shows no `.gitmodules` file, so a recursive clone may not fetch the two submodules.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
