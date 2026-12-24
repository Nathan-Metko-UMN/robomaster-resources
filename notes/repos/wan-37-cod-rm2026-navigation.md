# COD_RMUL2026_Navigation: ROS 2 Nav2 navigation stack with Livox MID-360 (COD, 2026)

<!-- source: https://github.com/WAN-37/cod_-rm2026_-navigation -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: Team COD's 2026 University League navigation stack for ROS 2 Humble and Livox MID-360, with Nav2 MPPI control, small_point_lio odometry, live slam_toolbox mapping and CSV patrol routes. -->

ROS 2 Humble navigation package from team COD for the 2026 University League. It uses a Livox MID-360 lidar, small_point_lio odometry, slam_toolbox mapping while driving and the Nav2 MPPI controller, with single-goal and multi-waypoint modes. The README does not name the robot type or report test results.

[Repository](https://github.com/WAN-37/cod_-rm2026_-navigation) · C++ · COD (University of Science and Technology Liaoning) · 2026 · license: not stated · last change 2026-05-14

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- Livox MID-360 lidar
- Livox-SDK2
- livox_ros_driver2
- Nav2 and slam_toolbox
- rosdep (python3-rosdep) for the remaining dependencies
- Optional depth camera (the launch files include a node for it)

## Build and run

1. Install Livox-SDK2 (`https://github.com/Livox-SDK/Livox-SDK2`) and the lidar driver (`https://github.com/Livox-SDK/livox_ros_driver2.git`).
2. Install rosdep: `sudo apt install python3-rosdep`, `sudo rosdep init`, `rosdep update`.
3. Clone the repository. The README uses the Gitee copy: `git clone https://gitee.com/codnavgation/cod_-rm2026_-navigation.git`.
4. In the repository root, run `rosdep install --from-paths src --ignore-src -r -y`.
5. Build with `colcon build --symlink` (as written in the README; the full colcon option is `--symlink-install`), then `source install/setup.bash`.
6. Publish a TF from the lidar frame to the chassis frame, for example in the lidar driver, and start the lidar before navigation.
7. Multi-waypoint mode: `ros2 launch cod_bringup multiplenav_launch.py`.
8. Single-goal mode: set the map path in the parameter file and the yaml name in `localization_launch.py`, then `ros2 launch cod_bringup singlenav_launch.py`.

## Where things are

| Path | What is there |
|---|---|
| [`src/`](https://github.com/WAN-37/cod_-rm2026_-navigation/tree/master/src) | Source folder passed to rosdep; the README lists the packages below without their full paths |
| `cod_bringup` | Launch files, robot motion parameters, saved maps and waypoint CSV files; open this first |
| `small_point_lio` | Lidar odometry, provides the odom to base_link transform |
| `cpp_lidar_filter` | Crops lidar points that fall on the robot itself |
| `goal_approach_controller` | Nav2 controller wrapper that limits linear speed near the goal to prevent overshoot |
| `pb_nav2_plugins` | Nav2 plugins for the back-up behavior |
| `pb_omni_pid_pursuit_controller` | PID controller package |
| `fake_vel_transform` | TF conversion |
| `pointcloud_to_laserscan` | Converts point clouds to laser scans |
| `ros2_simple_serial` | Serial communication |
| `waypoint_editor` | Editor for multi-waypoint routes |
| [`docs/`](https://github.com/WAN-37/cod_-rm2026_-navigation/tree/master/docs) | Documentation folder; contents not described in the README |

## Good to know

- The lidar-to-chassis TF is not supplied by the navigation launch. You must publish it yourself; the authors chose static transforms over a URDF to keep the setup simple.
- The waypoint CSV files hold six routes: go to the buff point, return to the starting zone, patrol the rear half of the buff point, patrol its four inside corners, patrol its front half, and a forward-pressure patrol. Replace them for another field or strategy.
- `auto_save_map.launch.py` in `cod_bringup` saves the slam_toolbox map periodically. Change its file path for your computer; the `intervals` parameter sets the time between saves.
- Mapping is tuned in `mapper_params_online_async.yaml`. Saved maps are only `.pgm` and `.yaml` files; no PCD point cloud map is needed.
- The launch files start a depth camera node. Comment it out or delete it if the robot has no depth camera.
- The README does not describe the serial protocol, embedded controller, onboard computer model or chassis type, so expect to read `ros2_simple_serial` and the motion parameters before porting.
- No speed, accuracy, CPU load or match results are given.
- No license is stated on GitHub. The GitHub description calls this regional navigation, while the README title says RMUL 2026.
- The authors link two Bilibili videos that explain the stack: BV1XSXZBUEYL (part 1) and BV1r79cBME6Y (part 2, loopback sim and the waypoint editor).

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
