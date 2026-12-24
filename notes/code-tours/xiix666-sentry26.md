# Code tour: sentry26: ROS 2 Nav2 navigation for a swerve sentry, RPS team, season 2026

<!-- source: https://github.com/xiix666/sentry26 -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble navigation stack for a swerve sentry with two MID-360 lidars: Point-LIO, small_gicp relocalization, Theta* planning, and PID or MPC path tracking. -->

Localizes, maps, plans and drives a RoboMaster swerve sentry with two Livox MID-360 lidars. Runs on Ubuntu 22.04 with ROS 2 Humble on an Intel NUC. The navigation chain is present, but the match decision package `rm2026_decision` is private, and the author calls the project not yet mature.

[Repository](https://github.com/xiix666/sentry26) · RoboPioneers (China University of Petroleum, East China) · 2026 · license: Apache-2.0 · commit `6367758` of 2026-08-23 · [README notes](../repos/xiix666-sentry26.md)

## How it runs

1. `src/bringup/launch/nav_launch.py` loads `nav_params.yaml` and includes the perception, localization, navigation and serial launch files. The optional `omni_perception` and `rm2026_decision` start after 10 s.
2. `livox_ros_driver2_humble` reads `mid360_user_config.json` and publishes each lidar on its own topic at 25 Hz. Per the README, `lidar_output/src/lidar.cpp` syncs and merges both clouds into `/livox/lidar`.
3. `point_lio` (`src/laserMapping.cpp`, parameters read in `src/parameters.cpp`) fuses the cloud with `livox/imu` and estimates lidar odometry. The next node takes its outputs as `/cloud_registered` and `aft_mapped_to_init`.
4. `pointcloud_frame_trans.cpp` is configured to output the cloud in `odom` as `/livox/pointcloud2/transframe`, plus `/lidar_odometry` and the `base_link` odometry topic `odometry`.
5. `terrain/src/terrain.cpp` turns that cloud into terrain and obstacle points. `voxel_obstacle`, `static_xx_layer` and `special_area` handle costmap obstacles and field zones (roles from the README; sources not shown here).
6. With `mapping_mode` on, `pc2scan.cpp` flattens the cloud to a 2D scan for `slam_toolbox`, and `map_save` can save the map every 20 s. With `relocate` on, `small_gicp_relocalization` aligns to a saved point cloud.
7. `theta_star_planner.cpp`: `createPlan()` runs Theta* on the global costmap. If the goal is unchanged and the old path is still near the robot, `tryReuseLastPath()` keeps it unless the new one costs at least 10% less (`switch_improvement_ratio: 0.1`).
8. The Nav2 `smoother_server` is set up with `SimpleSmoother`. `rps_omni_controller` tracks the path inside `controller_server` at 40 Hz, using `pid.cpp` or the acceleration-based `OmniMpcController` in `mpc.cpp`.
9. `fake_vel_transform.cpp` runs every 20 ms. It rotates `cmd_vel` by the robot yaw into `base_link`, publishes `cmd_vel_base` and `cmd_vel_safe`, and sends zero if no command arrived for 0.2 s.
10. `rm_serial_driver.cpp` exchanges data with the chassis controller over `/dev/ttyACM0` at 460800 baud, with CRC16 helpers in `crc.cpp`. Its source and `packet.hpp` were not shown for this tour.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/xiix666/sentry26/blob/6367758863ccf1666d43d0ed152c1f6293187874/README.md) | Module list, launch options, deployment steps, single or dual lidar setup (Chinese) |
| [`docs/technical_document.md`](https://github.com/xiix666/sentry26/blob/6367758863ccf1666d43d0ed152c1f6293187874/docs/technical_document.md) | Author's detailed implementation notes; not shown for this tour |
| [`src/bringup/launch/nav_launch.py`](https://github.com/xiix666/sentry26/blob/6367758863ccf1666d43d0ed152c1f6293187874/src/bringup/launch/nav_launch.py) | Main launch file for the real robot; start reading code here |
| [`src/bringup/launch/include/`](https://github.com/xiix666/sentry26/tree/6367758863ccf1666d43d0ed152c1f6293187874/src/bringup/launch/include) | Sub-launch files: localization with static transforms, perception, navigation, serial, omni perception, RViz |
| [`src/bringup/config/nav_params.yaml`](https://github.com/xiix666/sentry26/blob/6367758863ccf1666d43d0ed152c1f6293187874/src/bringup/config/nav_params.yaml) | Main parameter file for the real robot; the serial driver has its own file |
| [`src/bringup/config/mid360_user_config.json`](https://github.com/xiix666/sentry26/blob/6367758863ccf1666d43d0ed152c1f6293187874/src/bringup/config/mid360_user_config.json) | Lidar and NUC IP addresses and ports |
| [`src/bringup/behavior_trees/`](https://github.com/xiix666/sentry26/tree/6367758863ccf1666d43d0ed152c1f6293187874/src/bringup/behavior_trees) | Nav2 behavior trees for replanning and recovery |
| [`src/rm_hardware_driver/lidar_output/src/lidar.cpp`](https://github.com/xiix666/sentry26/blob/6367758863ccf1666d43d0ed152c1f6293187874/src/rm_hardware_driver/lidar_output/src/lidar.cpp) | Merges the two lidar streams |
| [`src/rm_localization/point_lio/`](https://github.com/xiix666/sentry26/tree/6367758863ccf1666d43d0ed152c1f6293187874/src/rm_localization/point_lio) | Lightened Point-LIO lidar-inertial odometry |
| [`src/rm_localization/small_gicp_relocalization/`](https://github.com/xiix666/sentry26/tree/6367758863ccf1666d43d0ed152c1f6293187874/src/rm_localization/small_gicp_relocalization) | Relocalization against a saved point cloud |
| [`src/rm_perception/`](https://github.com/xiix666/sentry26/tree/6367758863ccf1666d43d0ed152c1f6293187874/src/rm_perception) | Terrain analysis, frame conversion, 2D scan, costmap layers, special field areas |
| [`src/rm_navigation/theta_star_planner/`](https://github.com/xiix666/sentry26/tree/6367758863ccf1666d43d0ed152c1f6293187874/src/rm_navigation/theta_star_planner) | Theta* global planner with path reuse and keep-out areas |
| [`src/rm_navigation/rps_omni_controller/`](https://github.com/xiix666/sentry26/tree/6367758863ccf1666d43d0ed152c1f6293187874/src/rm_navigation/rps_omni_controller) | Path tracking controller with PID and MPC |
| [`src/rm_navigation/fake_vel_transform/`](https://github.com/xiix666/sentry26/tree/6367758863ccf1666d43d0ed152c1f6293187874/src/rm_navigation/fake_vel_transform) | Heading-independent `fake_base_link` frame and velocity rotation |
| [`src/rm_navigation/move_to_free/`](https://github.com/xiix666/sentry26/tree/6367758863ccf1666d43d0ed152c1f6293187874/src/rm_navigation/move_to_free) | `BackUpFreeSpace` recovery that drives toward low-cost cells |
| [`src/rm_port/rm_serial_driver-main/`](https://github.com/xiix666/sentry26/tree/6367758863ccf1666d43d0ed152c1f6293187874/src/rm_port/rm_serial_driver-main) | Serial link to the chassis controller: packets, CRC16, port settings |

## To run it on your robot

- `src/bringup/config/mid360_user_config.json`: set the NUC address (`192.168.2.50`) and the lidar addresses (`192.168.2.120`, `192.168.2.121`) to your network. With two lidars, first check PTP time sync on the NUC and steady timestamps.
- `src/bringup/launch/include/localization_launch.py`: measure and replace the static transforms `lidar_link` to `lidar_link_1`, `lidar_link` to `base_link`, and `odom` to `odom_init` (meters and radians).
- `nav_params.yaml`, `point_lio.mapping`: `gravity` and `gravity_init` are `[0.0, 0.707, -0.707]`, which matches a lidar tilted about 45 degrees. Change both for your mount.
- One lidar: keep one entry in `lidar_configs`, set `multi_topic: 0`, and redo the `lidar_link` to `base_link` transform. The driver then publishes `/livox/lidar` directly.
- `src/rm_port/rm_serial_driver-main/config/serial_driver.yaml`: set the device (`/dev/ttyACM0`) and baud rate (460800). Match the packet layout in `include/rm_serial_driver/packet.hpp` to your embedded controller.
- `nav_params.yaml`, `special_area`: replace the corner coordinates (`left_top_x`, `third_p1_x`, `special_p1_x` and others) with values from your own map.
- Supply your own map through the `map` launch argument (default `map/mapuc.yaml`) and your own cloud through `prior_pcd_file` (default `pcd/relocalization.pcd`).
- Set speed, footprint and tracking gains in the `controller_server` and costmap sections of `nav_params.yaml`. Those sections were cut from the source shown, so read them in full.

## Worth reusing

- `mpc.hpp` and `mpc.cpp`: 2D position and velocity MPC with a built-in QP solver and speed and acceleration limits. Needs only Eigen and ROS 2 logging.
- `theta_star_planner`: Nav2 planner plugin that avoids path flicker by reusing the last path and moves a blocked start or goal up to 20 cells. Needs Nav2 Humble.
- `fake_vel_transform`: lets Nav2 drive a spinning robot by planning in a frame with fixed heading. Needs an odometry topic; broadcasts the frame on TF. Apache-2.0, copyright Lihan Chen.
- `pc2scan`: point cloud to 2D scan with height, intensity and gradient filters. The cloud must have `intensity` and `curvature` fields. BSD license.
- `crc.cpp`: table-based CRC16 append and verify functions with no ROS dependency. Apache-2.0, copyright ChenJun.

## Watch out

- `rm2026_decision` is not published. `nav_launch.py` and `nav2_launch.py` skip it when missing, so you must send Nav2 goals yourself or write your own decision node.
- The file list shows no `pcd` folder, and `blank.pgm` is the only map image. Check which image `mapuc.yaml` points to, and expect to build your own map and relocalization cloud first.
- `nav_launch.py` defaults to `mapping_mode` True and `relocate` False. Set both explicitly for a match, as in the README example.
- `navigation_launch.py` has no topic remaps, and `fake_vel_transform` reads `cmd_vel` directly. With Nav2's default topic names, the `velocity_smoother` acceleration limits (4.0 m/s^2) are bypassed.
- `nav2_launch.py` uses `nav_params_1.yaml`, where many nodes set `use_sim_time: True`, and does not explicitly pass `use_sim_time` to `perception_launch.py`. Check that perception nodes do not wait for `/clock` on the real robot.
- `BackUpFreeSpace::onRun()` checks for a costmap right after an async request, so the first recovery can fail. The motion loop has no collision check, and `has_free_space_direction_` is never reset.
- `pid.hpp`: `has_pre_error_` is never initialized in the constructor, so the first derivative term can be wrong. Set it to false or call `reset()` first.
- `theta_star.cpp` can block two rectangular areas unless the start or goal is inside. `setConditionalForbiddenArea()` sets only the first and has no visible caller, so check `theta_star.hpp` for hard-coded field coordinates.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
