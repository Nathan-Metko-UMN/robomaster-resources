# sentry26: ROS 2 Nav2 navigation for a swerve sentry, team RPS, 2026 season

<!-- source: https://github.com/xiix666/sentry26 -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble and Nav2 navigation stack for team RPS's 2026 swerve sentry, using one or two Livox MID-360 lidars, without the decision package. -->

Localization, perception, planning and path tracking for a RoboMaster sentry with a swerve chassis, developed by one member of team RPS who was new to ROS 2. It is less than a year old and the author says it is not yet mature or complete. The team's decision package is not included.

[Repository](https://github.com/xiix666/sentry26) · C++ · RoboPioneers (China University of Petroleum, East China) · 2026 · license: Apache-2.0 · last change 2026-08-23 · **[Code tour](../code-tours/xiix666-sentry26.md)**

## What you need

- Ubuntu 22.04
- ROS 2 Humble with Nav2
- CMake and colcon
- One or two Livox MID-360 series lidars
- Onboard computer: the author uses a 13th-gen Intel Core i7 NUC
- Static IP on the network port that connects to the lidars
- PTP time sync when two lidars are used
- Optional: four cameras for the omnidirectional perception module (off by default)
- A chassis controller that talks to the serial driver package

## Build and run

1. Clone to `~/sentry26`, then install dependencies: `cd ~/sentry26` and `rosdep install --from-paths src --ignore-src -r -y`
2. Edit `src/bringup/config/mid360_user_config.json`: set the computer's static IP in `host_net_info` and each lidar's IP in `lidar_configs`. Keep them on one subnet.
3. Set `user_config_path` in `nav_params.yaml` and `nav_params_1.yaml` (both in `src/bringup/config/`) to that JSON file.
4. In the same YAML files set `multi_topic: 1` for two lidars or `multi_topic: 0` for one. For one lidar, also list only that unit in `lidar_configs`.
5. Measure your lidar mounting and update the static transforms in `src/bringup/launch/include/localization_launch.py` (x, y, z in meters; roll, pitch, yaw in radians).
6. Build: `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release`, then `source install/setup.bash`
7. On the robot: `ros2 launch bringup nav_launch.py` (`nav2_launch.py` is the backup setup). Options include `mapping_mode`, `relocate`, `use_rviz` and `use_map_save`, for example `relocate:=true`.
8. Debug from a recording: `ros2 bag play <bag-path> --clock` and `ros2 launch bringup c_reloc_bringup_launch.py use_sim_time:=true`

## Where things are

| Path | What is there |
|---|---|
| [`docs/`](https://github.com/xiix666/sentry26/tree/main/docs) | Technical document with implementation details, as `technical_document.md` and a PDF |
| `src/bringup/` | Launch files, parameters, maps, RViz setup and behavior trees |
| `src/bringup/config/` | Lidar network JSON and the two navigation parameter files |
| `src/bringup/launch/include/localization_launch.py` | Static transforms for lidars and chassis, plus the lidar merge node |
| `src/rm_hardware_driver/` | Livox ROS 2 driver and `lidar_output`, which merges two lidars |
| `src/rm_localization/` | Modified Point-LIO, small_gicp relocalization and periodic map saving |
| `src/rm_navigation/theta_star_planner/` | Global path planner |
| `src/rm_navigation/rps_omni_controller/` | Path tracking for an omnidirectional chassis |
| `src/rm_navigation/move_to_free/` | Recovery behavior for a stuck robot |
| `src/rm_perception/` | Terrain analysis, voxel obstacle layer, static match-zone layer, special field areas, point cloud to laser scan |
| `src/rm_port/rm_serial_driver-main/` | Communication between navigation and the chassis controller |
| [`start/`](https://github.com/xiix666/sentry26/tree/main/start) | Build and start scripts, and the `nav@.service` systemd template |

## Good to know

- The author reports under 10% CPU on a 13th-gen Core i7 NUC with only the navigation stack running. That figure does not cover the full load of two lidars, four cameras and navigation the project is designed for.
- The planner keeps a discrete path and relies on path caching, smoothing and tracking control. It deliberately avoids polynomial trajectory methods such as MINCO, which are common in recent RoboMaster projects.
- The team's `rm2026_decision` package is not public. `nav_launch.py` and `nav2_launch.py` check for it and turn the decision node off if it is missing, so you must supply your own match logic.
- IP addresses and lidar transforms in the repository fit only the RPS robot. Change both before the first run on another robot.
- With two lidars, `lidar_output` does frame-level soft sync, time correction and the transform, then publishes `/livox/lidar`. Check PTP sync and stable timestamps before driving.
- With one lidar the driver publishes `/livox/lidar` directly and `lidar_output` sits idle. Make sure `lidar_link` refers to the lidar you kept, and set its transform to `base_link` again.
- `constraint_vel_controller`, an MPPI controller, is in the source tree but the README says it is not actually used.
- The README does not describe the serial protocol or the embedded chassis code. Expect to adapt `rm_serial_driver-main` to your own controller.
- License is Apache-2.0, with a separate `NOTICE` file. The README credits `pb2025_sentry_nav` (SMBU PolarBear) and `small_point_lio` (Yancey2023) as references.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
