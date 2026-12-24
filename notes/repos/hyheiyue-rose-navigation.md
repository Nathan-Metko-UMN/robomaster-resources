# rose_navigation: ROS 2 sentry navigation stack, ChongShi (WUST), season 2026

<!-- source: https://github.com/hyheiyue/rose_navigation -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble navigation stack for a RoboMaster sentry with MID-360 localization, local mapping, A* planning, trajectory optimization and MPC control, by ChongShi (2026). -->

ROS 2 Humble navigation stack for RoboMaster sentries and other small, fast ground robots, by team ChongShi. It covers the full chain from LiDAR and IMU input through localization, local mapping, A* search and trajectory optimization to MPC velocity commands. The README says it is still in development.

[Repository](https://github.com/hyheiyue/rose_navigation) · C++ · ChongShi (Wuhan University of Science and Technology) · 2026 · license: MIT · last change 2026-08-03

## What you need

- Ubuntu 22.04 with ROS 2 Humble
- CMake 3.8+ and a C++20 compiler
- Livox MID-360 LiDAR with IMU data (default configuration)
- Eigen3, OpenCV, yaml-cpp, TBB
- OSQP, plus OsqpEigen built from source
- ROS packages including nav2_msgs, tf2_ros, tf2_geometry_msgs
- A chassis controller that accepts `/cmd_vel` (`geometry_msgs/msg/Twist`)

## Build and run

1. Install with apt: `ros-humble-desktop ros-humble-tf2-ros ros-humble-tf2-geometry-msgs ros-humble-nav2-msgs libeigen3-dev libopencv-dev libyaml-cpp-dev libtbb-dev libosqp-dev`. Build OsqpEigen from source.
2. Put the repository in a ROS 2 workspace, go to the workspace root and run `source /opt/ros/humble/setup.bash`.
3. Build with `colcon build --packages-select rose_navigation --symlink-install`, then run `source install/setup.bash`.
4. Edit the YAML files in `config/`: set `use_sim_time: false` on a real robot, point `static_map_path` to your field map, and set robot size and speed limits.
5. Start localization with `ros2 launch rose_navigation mid360_lm.launch.py`. It reads `/livox/lidar` and `/livox/imu`.
6. Start mapping with `ros2 launch rose_navigation rose_map.launch.py`.
7. Start planning and control with `ros2 launch rose_navigation rose_planner.launch.py`. It outputs `/cmd_vel`.
8. Send a goal to `/rose_goal` as `PoseStamped` or `PointStamped`, using `ros2 topic pub --once` or an RViz2 plugin.

## Where things are

| Path | What is there |
|---|---|
| `config/mid360_lm.yaml` | Localization settings: LiDAR and IMU topics, LiDAR type, filtering, IMU noise, extrinsics, prior point cloud alignment |
| `config/rose_map.yaml` | Map settings: input topics, target frame, local map size, occupancy updates, static map path, ESDF (distance field) |
| `config/rose_planner.yaml` | Planner settings: robot radius, goal topic, planning rate, A* weights, trajectory optimization, MPC, built-in map parameters |
| [`launch/`](https://github.com/hyheiyue/rose_navigation/tree/main/launch) | One launch file each for localization, mapping and planning |
| `src/lm/` | LiDAR-inertial odometry: `small_point_lio`, the estimator and LiDAR adapters |
| `src/map/` | Occupancy map, binary terrain map and ESDF |
| `src/planner/path_search` | Path search code (the README names A* as the method) |
| `src/planner/traj_opt` | Trajectory optimization |
| `src/planner/control` | Control code (the README names MPC as the method) |
| `src/utils/` | Shared helpers such as transforms, point cloud publishing and file I/O, parameters and queues |
| [`3rdparty/`](https://github.com/hyheiyue/rose_navigation/tree/main/3rdparty) | Bundled `backward-cpp` and `lbfgs.hpp` |

## Good to know

- The planner is designed around the sentry and omnidirectional chassis, with frequent replanning, dynamic obstacle updates and velocity prediction.
- For another robot, change `robot_radius`, `safe_radius`, `bottom_z_to_robo_z`, `top_z_to_robo_z`, `max_speed`, `max_accel`, `default_wz` and the MPC weights, plus the LiDAR/IMU extrinsics.
- The README says modules can be used separately over ROS 2 topics and services. The planner lists only `/Odometry` and `/rose_goal` as inputs, and its config has built-in map parameters. How it gets the map is not explained, so check before splitting nodes.
- Services: `map_save` stores the point cloud map, `reset` resets the localization state, `algin` (spelled this way) toggles alignment to a prior point cloud, and `add_static` marks the current map as static.
- The README gives no measured results: no localization error, planning rate, CPU load, tested speed or onboard computer model.
- The README does not cover LiDAR driver setup, OsqpEigen build steps, making a field map or the link from `/cmd_vel` to the embedded controller. The team says some module docs are incomplete.
- The README's build example uses the author's own path, `/home/hy/rose_nav`. Replace it with your workspace path.
- Localization draws heavily on small_point_lio, mapping on ROG-Map, and planning on DDR-opt. The team used rmu_gazebo_simulator for simulation during development.
- GitHub lists the license as MIT. The team's vision code is in a separate repository named awakening.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
