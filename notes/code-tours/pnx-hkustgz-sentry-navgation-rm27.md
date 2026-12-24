# Code tour: sentry_navgation_RM27: sentry navigation on Nav2 and Point-LIO, PnX, season 2027

<!-- source: https://github.com/PnX-HKUSTGZ/sentry_navgation_RM27 -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: PnX's 2027 sentry navigation workspace for ROS 2 Humble: Livox Mid360, Point-LIO, small_gicp relocalization, terrain maps and Nav2, with a Gazebo Classic simulation of the RMUC 2026 field. -->

ROS 2 Humble workspace for a sentry's onboard computer (Ubuntu 22.04). It turns Livox Mid360 data into odometry, terrain maps, Nav2 paths and a `cmd_vel` output, on the robot or in Gazebo Classic. The launch chain looks complete, but real maps, prior point clouds and a link to the embedded controller are not in the tree.

[Repository](https://github.com/PnX-HKUSTGZ/sentry_navgation_RM27) · PnX (Hong Kong University of Science and Technology, Guangzhou) · 2027 · license: Apache-2.0 · commit `eb0bf00` of 2026-06-21

## How it runs

1. Simulation: `sim_with_nav.launch.py` starts Gazebo (`rm_simulation.launch.py`), spawns `rm27_sentry` after 2 s (`spawn_robot.launch.py`), then includes `rm_navigation_simulation_launch.py` after `nav_start_delay` = 8 s.
2. Real robot: `rm_navigation_reality_launch.py` starts `livox_ros_driver2_node` (20 Hz, frame `left_mid360`), `bringup_launch.py` and RViz. In simulation, `livox_points_plugin.cpp` publishes the point cloud instead.
3. Simulation only: `point_cloud_converter.cpp` adds `ring` and `time` to each point and publishes `velodyne_points`, which Point-LIO reads as `lidar_type: 2`.
4. `bringup_launch.py` picks the mode. `slam:=True` includes `slam_launch.py` (source not shown). Otherwise `localization_launch.py` starts Point-LIO, `map_server` and `small_gicp_relocalization`. Both modes include `navigation_launch.py`.
5. `loam_interface.cpp` looks up the `base_footprint` to `left_mid360` transform once, then converts `cloud_registered` and `aft_mapped_to_init` into the `odom` frame as `registered_scan` and `lidar_odometry`.
6. `sensor_scan_generation.cpp` syncs those two topics, broadcasts `odom` to `base_footprint`, publishes `odometry` for `gimbal_yaw`, and publishes `sensor_scan` in the LiDAR frame.
7. `terrainAnalysis.cpp` stores height above ground in point `intensity` and publishes `terrain_map`. `terrainAnalysisExt.cpp` adds terrain beyond 4 m and publishes `terrain_map_ext`, a costmap source in `nav2_params.yaml`.
8. `navigation_launch.py` runs the Nav2 servers. `ThetaStarPlanner` plans; the README names `pb_omni_pid_pursuit_controller` as path tracker. `cmd_vel_controller` passes through `velocity_smoother` (2.5 m/s in x and y) and becomes `cmd_vel_nav2_result`.
9. `fake_vel_transform.cpp` rotates that velocity from `gimbal_yaw_fake` into `gimbal_yaw`, adds the spin speed to `angular.z`, and publishes `cmd_vel`. It also broadcasts the `gimbal_yaw_fake` frame every 20 ms.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/PnX-HKUSTGZ/sentry_navgation_RM27/blob/eb0bf00f53f97fa79b4cea7f9792481b8291065c/README.md) | Chinese overview: frames, folder list, build steps, launch commands and argument table. `README_en.md` also exists but was not shown. |
| [`src/pb2025_nav_bringup/launch/rm_navigation_reality_launch.py`](https://github.com/PnX-HKUSTGZ/sentry_navgation_RM27/blob/eb0bf00f53f97fa79b4cea7f9792481b8291065c/src/pb2025_nav_bringup/launch/rm_navigation_reality_launch.py) | Entry point on the real robot: Livox driver, bringup, RViz, optional robot state publisher. |
| [`src/rm_27_stimulation/launch/sim_with_nav.launch.py`](https://github.com/PnX-HKUSTGZ/sentry_navgation_RM27/blob/eb0bf00f53f97fa79b4cea7f9792481b8291065c/src/rm_27_stimulation/launch/sim_with_nav.launch.py) | One-command entry point for simulation plus navigation. |
| [`src/pb2025_nav_bringup/launch/bringup_launch.py`](https://github.com/PnX-HKUSTGZ/sentry_navgation_RM27/blob/eb0bf00f53f97fa79b4cea7f9792481b8291065c/src/pb2025_nav_bringup/launch/bringup_launch.py) | Chooses SLAM or localization, then starts navigation. |
| [`src/pb2025_nav_bringup/launch/localization_launch.py`](https://github.com/PnX-HKUSTGZ/sentry_navgation_RM27/blob/eb0bf00f53f97fa79b4cea7f9792481b8291065c/src/pb2025_nav_bringup/launch/localization_launch.py) | Starts Point-LIO, `map_server` and `small_gicp_relocalization`. |
| [`src/pb2025_nav_bringup/launch/navigation_launch.py`](https://github.com/PnX-HKUSTGZ/sentry_navgation_RM27/blob/eb0bf00f53f97fa79b4cea7f9792481b8291065c/src/pb2025_nav_bringup/launch/navigation_launch.py) | Starts the interface nodes, terrain nodes and Nav2 servers. The velocity topic remaps are here. |
| [`src/pb2025_nav_bringup/config/reality/nav2_params.yaml`](https://github.com/PnX-HKUSTGZ/sentry_navgation_RM27/blob/eb0bf00f53f97fa79b4cea7f9792481b8291065c/src/pb2025_nav_bringup/config/reality/nav2_params.yaml) | All node parameters for the real robot. The controller and part of the costmap section were cut from the source I read. |
| [`src/pb2025_nav_bringup/config/simulation/nav2_params.yaml`](https://github.com/PnX-HKUSTGZ/sentry_navgation_RM27/blob/eb0bf00f53f97fa79b4cea7f9792481b8291065c/src/pb2025_nav_bringup/config/simulation/nav2_params.yaml) | Same layout for Gazebo, with simulation time, m/s^2 IMU units and a preset start pose. |
| [`src/pb2025_nav_bringup/config/reality/mid360_user_config.json`](https://github.com/PnX-HKUSTGZ/sentry_navgation_RM27/blob/eb0bf00f53f97fa79b4cea7f9792481b8291065c/src/pb2025_nav_bringup/config/reality/mid360_user_config.json) | Mid360 IP addresses, ports and the -45 degree roll correction. |
| [`src/loam_interface/`](https://github.com/PnX-HKUSTGZ/sentry_navgation_RM27/tree/eb0bf00f53f97fa79b4cea7f9792481b8291065c/src/loam_interface) | Converts Point-LIO output from the LiDAR start frame to `odom`. |
| [`src/sensor_scan_generation/`](https://github.com/PnX-HKUSTGZ/sentry_navgation_RM27/tree/eb0bf00f53f97fa79b4cea7f9792481b8291065c/src/sensor_scan_generation) | Publishes the `odom` to base transform, `odometry` and `sensor_scan`. |
| [`src/terrain_analysis/`](https://github.com/PnX-HKUSTGZ/sentry_navgation_RM27/tree/eb0bf00f53f97fa79b4cea7f9792481b8291065c/src/terrain_analysis) | Near-field ground estimate and obstacle heights, using 0.2 m ground cells. |
| [`src/terrain_analysis_ext/`](https://github.com/PnX-HKUSTGZ/sentry_navgation_RM27/tree/eb0bf00f53f97fa79b4cea7f9792481b8291065c/src/terrain_analysis_ext) | Far-field version with 0.4 m cells, merged with the near map. |
| [`src/fake_vel_transform/`](https://github.com/PnX-HKUSTGZ/sentry_navgation_RM27/tree/eb0bf00f53f97fa79b4cea7f9792481b8291065c/src/fake_vel_transform) | Lets Nav2 drive a robot whose gimbal frame spins; adds the spin command. |
| [`src/rm_27_stimulation/`](https://github.com/PnX-HKUSTGZ/sentry_navgation_RM27/tree/eb0bf00f53f97fa79b4cea7f9792481b8291065c/src/rm_27_stimulation) | Gazebo Classic package: worlds, spawn poses, robot xacro, Mid360 plugin and moving obstacles. |
| src/point_lio, src/small_gicp_relocalization, src/pb_omni_pid_pursuit_controller, src/pb_nav2_plugins | Odometry, relocalization, path tracking and Nav2 plugins. Listed as bare entries beside a `.gitmodules` file; their source was not shown. |

## To run it on your robot

- LiDAR network: in `mid360_user_config.json`, set the LiDAR `ip` (now 192.168.1.182) and every host IP (now 192.168.1.50).
- LiDAR mounting: put physical roll in `extrinsic_parameter` of `mid360_user_config.json` (now -45 degrees) and do not repeat it in TF. The README gives the position as 0.18 m left and 0.28 m above `base_link`.
- TF tree: publish transforms linking `base_footprint`, `gimbal_yaw` and `left_mid360`. `use_robot_state_pub` is False by default, and `robot_state_publisher_launch.py` needs `pb2025_robot_description`, which is not in the tree.
- Frame names: change them in every block of `nav2_params.yaml`. The README and the standalone launch file of `sensor_scan_generation` say `chassis`, but the config uses `base_footprint`.
- Maps: add `<world>.yaml` with its image to `map/reality` and `<world>.pcd` to `pcd/reality` in `pb2025_nav_bringup`, then pass `world:=<world>`. The README links a separate point cloud download.
- Relocalization: in `config/reality/nav2_params.yaml`, set `init_pose` for your start point and reset `prior_pcd_transform`. Its 1.65 m lift was chosen to match the RMUC2026 simulation world.
- Robot size and speed: in `nav2_params.yaml`, tune `vehicleHeight` (0.5 m near, 1.0 m far), `inflation_radius` (0.7 m), `max_velocity` (2.5 m/s, 3.0 rad/s) and `max_accel` (4.5 m/s^2).
- Chassis link: the stack ends at a `geometry_msgs/Twist` on `cmd_vel`. No serial or CAN bridge to the embedded controller is in the tree, so write your own subscriber.

## Worth reusing

- `fake_vel_transform`: Nav2 for a spinning sentry. Needs `odometry`, `local_plan` and a Twist input; takes the spin rate on `cmd_spin` (`example_interfaces/Float32`).
- `loam_interface`: small adapter that moves LiDAR odometry and clouds into a proper `odom` frame. Needs a fixed base to LiDAR transform in TF.
- `terrain_analysis` and `terrain_analysis_ext`: slope-tolerant obstacle maps from `registered_scan` and `lidar_odometry`. Depend on PCL. Output frame `odom` is hard-coded.
- Mid360 Gazebo Classic plugin: `livox_points_plugin.cpp`, `livox_ode_multiray_shape.cpp` and `scan_mode/mid360.csv`. Needs the ODE engine and `livox_ros_driver2` messages. These files have no license header.
- `worlds.yaml` and `spawn_poses.yaml` with the launch files in `rm_27_stimulation`: a simple way to select RMUC and RMUL worlds and start poses by name.

## Watch out

- Spins by default: `init_spin_speed` is 3.14 rad/s in both configs. `fake_vel_transform.cpp` adds it to every command, even a zero velocity, and after the smoother's 3.0 rad/s limit. Set it to 0 for first tests.
- Closing RViz stops everything: `rviz_launch.py` sends a `Shutdown` event when RViz exits, and `use_rviz` is True by default on the real robot. Use `use_rviz:=False` in matches.
- With the default `use_composition:=False`, `navigation_launch.py` does not remap `cmd_vel` for `behavior_server`. Its recovery commands would skip `fake_vel_transform` and share the final `cmd_vel` topic. The composed version has the remap.
- The README clone command and Docker image still point to SMBU's `pb2025_sentry_nav`, so following them gives you SMBU's code. Clone this repository with `--recursive` instead, because several packages look like submodules.
- Missing data: no `.pcd` files are listed, not even `RMUC2026.pcd`, and `map/reality` holds only a placeholder. No STL field mesh is listed either, though a config comment says RMUC2026 uses one. The real launch defaults to `world` = `rmul_2024`.
- `sensor_scan_generation.cpp` uses an identity transform when a TF lookup fails and only logs a warning, so a missing frame gives wrong poses instead of a stop.
- `sensor_scan_generation.cpp` computes the velocity in `odometry` from wall-clock time between callbacks, not message stamps. It will be wrong when Gazebo runs slower or faster than real time.
- Only RMUC2026 is called validated. The simulation `init_pose` matches its spawn point (-11.7, 2.9), so other worlds need an edit. The `rmul_2026` worlds have no `nav_world`, so `sim_with_nav.launch.py` stops with an error unless you pass one.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
