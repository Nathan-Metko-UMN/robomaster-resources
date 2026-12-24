# hx_Sentry_2025: ROS 2 Nav2 sentry navigation with dual LiDAR, Huoxian team, 2025

<!-- source: https://github.com/yuzhuohao111/hx_Sentry_2025 -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble and Nav2 navigation stack for a 2025 sentry with two Livox LiDARs, prior-map localization and tunnel passing; the behavior tree package is missing. -->

Navigation stack for an autonomous sentry robot, published by the Huoxian ("line of fire") team as a learning package. It covers localization, planning, obstacle detection and simulation. The authors say it could pass through four tunnels at the 2025 national finals. The behavior tree package is missing.

[Repository](https://github.com/yuzhuohao111/hx_Sentry_2025) · C++ · 2025 · license: not stated · last change 2025-08-22

## What you need

- Ubuntu 22.04
- ROS 2 Humble with Nav2
- Two Livox LiDARs (config files are named for the MID360)
- Livox SDK2, built from source
- small_gicp, built from source
- libeigen3-dev and libomp-dev
- Depth camera library (optional, not named)

## Build and run

1. Build and install Livox SDK2 from https://github.com/Livox-SDK/Livox-SDK2 with `cmake .. && make -j` and `sudo make install`.
2. Install `libeigen3-dev` and `libomp-dev`, then build and install https://github.com/koide3/small_gicp in Release mode.
3. In the workspace, run `rosdep install -r --from-paths src --ignore-src --rosdistro humble -y`. This expects the packages under `src`.
4. Build with `colcon build --symlink-install`.
5. Set the LiDAR positions in `MID360_config.json`, the LiDAR height above ground in the ground segmentation settings, and the start pose in Point-LIO.
6. Make a map with `./sim_mapping.sh` (simulation) or `./real_mapping.sh` (robot). Drive with `ros2 run teleop_twist_keyboard teleop_twist_keyboard`.
7. Save the grid map with `ros2 run nav2_map_server map_saver_cli -f <YOUR_MAP_NAME>`. For the point cloud, set `pcd_save_en` to `true` in the FAST-LIO `mid360.yaml`, then call `ros2 service call /map_save std_srvs/srv/Trigger`.
8. Select the matching grid map, then start navigation with `./sim_nav.sh` or `./real_nav.sh`. Check that every launch file started.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/yuzhuohao111/hx_Sentry_2025/blob/master/README.md) | Package overview, setup, tuning notes, list of changes and open problems (Chinese) |
| [`rm_nav_bringup/`](https://github.com/yuzhuohao111/hx_Sentry_2025/tree/master/rm_nav_bringup) | Launch files |
| [`rm_driver/`](https://github.com/yuzhuohao111/hx_Sentry_2025/tree/master/rm_driver) | Livox driver changed for two LiDARs; rotates point cloud and IMU data by each unit's extrinsics |
| [`rm_localization/`](https://github.com/yuzhuohao111/hx_Sentry_2025/tree/master/rm_localization) | FAST-LIO, two Point-LIO versions, ICP and GICP relocalization |
| [`rm_navigation/`](https://github.com/yuzhuohao111/hx_Sentry_2025/tree/master/rm_navigation) | Modified Nav2 planners, recovery behaviors and the PID path-following controller with tunnel logic |
| [`rm_perception/`](https://github.com/yuzhuohao111/hx_Sentry_2025/tree/master/rm_perception) | Point cloud filtering and merging, IMU filter, ground segmentation, terrain analysis, cloud-to-scan conversion |
| [`rm_simulation/`](https://github.com/yuzhuohao111/hx_Sentry_2025/tree/master/rm_simulation) | Simulation package and the xacro model of the real robot |
| [`auto_aim_interfaces/`](https://github.com/yuzhuohao111/hx_Sentry_2025/tree/master/auto_aim_interfaces) | Vision message definitions |
| [`rm_decision_interfaces/`](https://github.com/yuzhuohao111/hx_Sentry_2025/tree/master/rm_decision_interfaces) | Navigation message definitions |
| [`real_nav.sh`](https://github.com/yuzhuohao111/hx_Sentry_2025/blob/master/real_nav.sh) | Starts navigation on the robot; `sim_nav.sh` is the simulation version |
| [`real_mapping.sh`](https://github.com/yuzhuohao111/hx_Sentry_2025/blob/master/real_mapping.sh) | Starts mapping on the robot; `sim_mapping.sh` is the simulation version |

## Good to know

- The README lists a behavior tree package, `hx_decsion`, but it is not in the top-level folders. Expect to write your own decision layer.
- The map is split into zones with different behavior. In tunnel zones the controller turns the gimbal to a fixed angle facing the tunnel, because following the path direction was very slow. It also tries new points when stuck.
- This robot's chassis had no gyroscope, so only gimbal heading could be controlled. The authors say direct control of chassis heading would be the best solution for tunnels.
- Planner changes: NavFn A* searches eight neighbors, and recovery backs up toward a safe area, with the search starting away from the robot center (`r = 0.3f`). Point-LIO also publishes real velocity for PID feedback and unsticking.
- Point-LIO localizes on a prior map. The authors say it initializes with a small xy offset and under 10 degrees of heading error.
- Relocalization is limited: ICP and slam_toolbox only fix the starting pose, and GICP, meant for correction while driving, did not work well.
- Other open problems: raw point clouds smear and shake, possibly from timestamps; CMU terrain analysis was hard to tune; the prior-map dynamic obstacle package gave poor results. MPPI control is still on the to-do list.
- Obstacle detection worked well with a spatio-temporal voxel layer after robot-body points were filtered out. Filtering points by zone removed the tunnel flaps from the cloud.
- No license is stated. The work builds on open-source code from the PolarBear (Shenzhen MSU-BIT), Sichuan University and Hunan University teams, which the README links. Last change was 2025-08-22.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
