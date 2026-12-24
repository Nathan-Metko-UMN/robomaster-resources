# ne_sentry_nav: ROS 2 sentry navigation stack, NEXT-E (Xi'an Univ. of Technology), 2026

<!-- source: https://github.com/XAUT-NEXT-E-Robotics-Team/ne_sentry_nav -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble sentry navigation code for a Livox MID360: Point-LIO, ROG-Map and a 2D obstacle grid are documented; ESDF, planner and MPC folders are not. -->

ROS 2 Humble navigation code for a sentry with a Livox MID360 lidar, by team NEXT-E. Point-LIO odometry feeds a rolling 3D occupancy map (ROG-Map), which is reduced to a 2D obstacle grid. The README documents this perception part only; the ESDF, global planner and SE2 MPC folders are present but not explained.

[Repository](https://github.com/XAUT-NEXT-E-Robotics-Team/ne_sentry_nav) · C++ · NEXT E (Xi'an University of Technology) · 2026 · license: not stated · last change 2026-04-29

## What you need

- Livox MID360 lidar (its IMU data is used too)
- ROS 2 Humble
- colcon
- livox_ros_driver2 (folder in the repository)
- Point-LIO (folder in the repository)
- ROG-Map (listed as `ne_rog_map`)
- Optional: an existing PCD map for ROG-Map to load

## Build and run

1. Create a workspace with `mkdir -p ~/ne_nav_ws/src`, then clone the repository into `~/ne_nav_ws/src/ne_nav`.
2. In `ne_nav_config.yaml`, set `pcd_name` under `rog_map` to your own PCD file. The README says `load_pcd_en` is currently `true`; setting it to `false` should turn map loading off.
3. Change the YAML path hard-coded near line 23 of `rog_map_node.cpp` (in the ROG-Map package) so it points to your copy of `ne_nav_config.yaml`.
4. From `~/ne_nav_ws`, run `source /opt/ros/humble/setup.bash`, then `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release`, then `. install/setup.bash`. Source both setup files in every new terminal.
5. Terminal 1, lidar driver: `ros2 launch livox_ros_driver2 msg_MID360_launch.py`
6. Terminal 2, odometry with RViz: `ros2 launch point_lio point_lio.launch.py rviz:=True`
7. Terminal 3, local map and terrain analysis: `ros2 run rog_map rog_map_node`
8. Check the output with `ros2 topic hz /terrain_analysis/grid` and `ros2 topic echo /rog_map/occ`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/XAUT-NEXT-E-Robotics-Team/ne_sentry_nav/blob/main/README.md) | Chinese guide to the perception part: design reasons, build, launch order, map saving, tuning |
| [`ne_nav_config.yaml`](https://github.com/XAUT-NEXT-E-Robotics-Team/ne_sentry_nav/blob/main/ne_nav_config.yaml) | Main configuration: ROG-Map and terrain analysis parameters, PCD map path |
| [`ne_rog_map`](https://github.com/XAUT-NEXT-E-Robotics-Team/ne_sentry_nav/blob/main/ne_rog_map) | ROG-Map package; per the README it holds `rog_map_node.cpp` and `terrain_analysis.cpp` |
| [`point_lio/`](https://github.com/XAUT-NEXT-E-Robotics-Team/ne_sentry_nav/tree/main/point_lio) | Lidar-inertial odometry; lidar settings and PCD saving are in `config/mid360.yaml` |
| [`livox_ros_driver2/`](https://github.com/XAUT-NEXT-E-Robotics-Team/ne_sentry_nav/tree/main/livox_ros_driver2) | Livox driver with the MID360 launch file |
| [`ne_esdf_builder/`](https://github.com/XAUT-NEXT-E-Robotics-Team/ne_sentry_nav/tree/main/ne_esdf_builder) | By its name, builds the ESDF (distance field) map; not covered in the README |
| [`ne_global_planner/`](https://github.com/XAUT-NEXT-E-Robotics-Team/ne_sentry_nav/tree/main/ne_global_planner) | Global planner; not covered in the README |
| [`ne_se2_mpc/`](https://github.com/XAUT-NEXT-E-Robotics-Team/ne_sentry_nav/tree/main/ne_se2_mpc) | SE2 model predictive controller; not covered in the README |
| [`nav_interfaces/`](https://github.com/XAUT-NEXT-E-Robotics-Team/ne_sentry_nav/tree/main/nav_interfaces) | By its name, shared ROS 2 interface definitions; not covered in the README |
| [`docs/`](https://github.com/XAUT-NEXT-E-Robotics-Team/ne_sentry_nav/tree/main/docs) | Documents; the index entry mentions a derivation for the JPS planner |
| [`build.sh`](https://github.com/XAUT-NEXT-E-Robotics-Team/ne_sentry_nav/blob/main/build.sh) | Simple build script, an alternative to calling colcon directly |

## Good to know

- A grid cell counts as an obstacle only if both height difference and point density in its vertical column pass thresholds. The aim is to keep slopes and ground under overhead structures passable while rejecting sparse noise.
- Noise handling: voxel filter, radius outlier filter, minimum points per cell, minimum obstacle neighbors, neighborhood height correction. If obstacle outlines break up, loosen the outlier, minimum-point and neighbor settings and check `point_filt_num`.
- The README gives no launch steps, topics or tuning advice for the ESDF builder, global planner or MPC. Expect to read the source to run full navigation.
- `ne_rog_map` is listed without a trailing slash, unlike the other folders, so it may be a submodule or link. Check that it has content after cloning; the README does not mention submodules.
- README file links point to the author's own computer (`/home/ei/ne_nav/...`) and will not open. They also show packages under `src/`, while the repository lists them at the top level.
- To save a full map, set `pcd_save_en: true` and `interval: -1` in the Point-LIO config, then exit the node normally. Locate the files with `find ~/ne_nav_ws -name "scans*.pcd"`. ROG-Map can load a PCD but has no export function.
- `rog_map_node` reads its YAML only at startup, so restart it after each change.
- The README states no dependency install steps, onboard computer model, lidar network setup, chassis interface, or measured speed and accuracy.
- No license is stated. The repository has 0 stars and its last change was 2026-04-29, about three weeks after it was created.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
