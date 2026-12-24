# RMCS Local Map: near-field obstacle grid for Nav2 on a sentry (Alliance, NJUST)

<!-- source: https://github.com/Alliance-Algorithm/rmcs-local-map -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 C++ package that turns one Livox Mid-360 point cloud plus IMU into a local obstacle grid for the Nav2 local costmap on a sentry. -->

ROS 2 package from Alliance (Nanjing University of Science and Technology) that turns one Livox Mid-360 point cloud plus IMU into a local OccupancyGrid for sentry obstacle avoidance. It was split out of the obstacle module of `rmcs_slam`. It does no global mapping, relocalization or path planning.

[Repository](https://github.com/Alliance-Algorithm/rmcs-local-map) · C++ · Alliance (Nanjing University of Science and Technology) · license: MIT · last change 2026-10-17

## What you need

- Livox Mid-360 lidar with its IMU topic, or a ROS 2 bag of Livox messages
- Any Linux distribution
- ROS 2 Humble or Jazzy (Docker recommended)
- Livox-SDK2, installed system-wide
- `livox_ros_driver2`, Alliance-Algorithm fork, in the same workspace
- PCL with `pcl_conversions` and `pcl_ros`
- Eigen 3

## Build and run

1. Install the lidar SDK: clone `https://github.com/Livox-SDK/Livox-SDK2.git`, then in a `build` folder run `cmake .. && make -j` and `sudo make install`.
2. In the workspace `src` folder, clone `https://github.com/Alliance-Algorithm/livox_ros_driver2.git` and this repository.
3. From the workspace root, install dependencies: `rosdep install --from-paths src --ignore-src -r -y`. The README also lists the apt packages for PCL and Eigen.
4. Build the driver: `colcon build --packages-select livox_ros_driver2`.
5. Edit `config/local_map.yaml`: lidar and IMU topics, lidar mounting pose, output frame, grid size and resolution.
6. Build this package: `colcon build --packages-select rmcs_local_map`.
7. Source `/opt/ros/$ROS_DISTRO/setup.bash` and the workspace `install/setup.bash`, then run `ros2 launch rmcs_local_map launch.py`.
8. To test without a lidar, play a Livox-format bag in a second terminal with `ros2 bag play <bag path>`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Alliance-Algorithm/rmcs-local-map/blob/main/README.md) | Setup, configuration and output topics, in Chinese |
| [`config/`](https://github.com/Alliance-Algorithm/rmcs-local-map/tree/main/config) | Holds `local_map.yaml`: topics, lidar pose, output frame, grid size |
| [`launch/`](https://github.com/Alliance-Algorithm/rmcs-local-map/tree/main/launch) | Launch files; the README starts `launch.py` |
| [`src/`](https://github.com/Alliance-Algorithm/rmcs-local-map/tree/main/src) | C++ source |
| [`package.xml`](https://github.com/Alliance-Algorithm/rmcs-local-map/blob/main/package.xml) | ROS 2 package manifest and dependencies |
| [`CMakeLists.txt`](https://github.com/Alliance-Algorithm/rmcs-local-map/blob/main/CMakeLists.txt) | Build definition |

## Good to know

- Feed the grid `/rmcs_map/map/grid` to the Nav2 `local_costmap`. The README warns against using it in place of a global map; global map, localization and planner settings belong in your own navigation package.
- Set the lidar pose for your robot. The example is 0.60 m above the chassis origin with yaw -90, pitch 0, roll 180 degrees. Wrong values distort or shift the grid, which can look like map drift.
- Example grid settings: 0.02 m resolution, `map_width` 10.1 m (side of a square area) and `map_height` 2.0. A finer resolution costs more compute.
- Default input topics are `/livox/lidar` and `/livox/imu`. Change them if your Livox driver runs in multi-topic mode. Only one lidar and one IMU are supported.
- The recommended output frame is `base_link`.
- Two debug topics help with tuning: `/rmcs_map/segmentation_part` (segmented and cropped cloud) and `/livox/lidar/undistort` (motion-corrected cloud).
- The README example plays a bag named `battlefield_0`, but no bag appears in the top-level file list and no download link is given. Plan to record your own.
- The README does not explain the obstacle segmentation method and gives no CPU load, update rate, accuracy or match results. It also has no example Nav2 costmap configuration.
- MIT license. Created 2026-03-10, last changed 2026-10-17.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
