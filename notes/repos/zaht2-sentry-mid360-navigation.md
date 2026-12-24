# sentry-mid360-navigation: MID360 LiDAR mapping and low-speed Nav2 for a sentry

<!-- source: https://github.com/ZAHT2/sentry-mid360-navigation -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble workspace for sentry mapping and low-speed Nav2 navigation with a MID360 LiDAR, Point-LIO, small_gicp and a serial bridge to an A-board chassis. -->

ROS 2 Humble workspace that maps an area and drives a sentry at low speed to goals, using a Livox MID360 LiDAR. Published by GitHub user ZAHT2 and built on PolarBear's pb2025_sentry_nav. The README calls the host-side workflow stable and says it was tested on a real robot.

[Repository](https://github.com/ZAHT2/sentry-mid360-navigation) · C++ · license: see repository · last change 2026-09-07 · **[Code tour](../code-tours/zaht2-sentry-mid360-navigation.md)**

## What you need

- Livox MID360 LiDAR with its IMU
- Computer running ROS 2 Humble directly on the host (Docker not used)
- A-board as chassis controller, on serial port `/dev/ttyABoard`
- A-board firmware that accepts the project's serial velocity protocol
- `livox_ros_driver2`, Point-LIO, small_gicp
- slam_toolbox, Nav2, RViz
- `rosdep` and `colcon` for the build

## Build and run

1. From the workspace root, run `source /opt/ros/humble/setup.bash`, then `rosdep install --from-paths src --ignore-src -r -y`.
2. Build with `colcon build --symlink-install`, then `source install/setup.bash`.
3. Compare the A-board firmware with `firmware_nav2_cmdvel_patch.md`, the notes on the firmware change for Nav2 velocity commands.
4. Set the LiDAR mounting transform for your robot. The README lists the author's values but not the file that holds them.
5. Start mapping: `ros2 launch sentry_bringup mid360_mapping.launch.py use_rviz:=True use_composition:=False`. The mapping procedure is a separate Markdown file in the top folder.
6. Have a 2D map (`real_mapN.yaml`) and a matching 3D point cloud (`real_scansN.pcd`) in `real_maps/`. Navigation needs both.
7. Start navigation: `ros2 launch sentry_bringup map11_navigation.launch.py use_rviz:=True use_composition:=False map:=<yaml> prior_pcd_file:=<pcd> serial_port:=/dev/ttyABoard`. Use full paths.
8. Set a goal in RViz. Nav2 plans a path and the chassis bridge sends `/cmd_vel` to the A-board.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ZAHT2/sentry-mid360-navigation/blob/main/README.md) | Overview in English and Chinese: data flow, transforms, build and launch commands |
| [`ISSUES.md`](https://github.com/ZAHT2/sentry-mid360-navigation/blob/main/ISSUES.md) | Known issues list |
| [`firmware_nav2_cmdvel_patch.md`](https://github.com/ZAHT2/sentry-mid360-navigation/blob/main/firmware_nav2_cmdvel_patch.md) | Notes on the A-board firmware patch for Nav2 velocity commands |
| [`src/`](https://github.com/ZAHT2/sentry-mid360-navigation/tree/main/src) | ROS 2 source packages |
| [`real_maps/`](https://github.com/ZAHT2/sentry-mid360-navigation/tree/main/real_maps) | Real-robot maps; the README says small 2D map files may be kept here as examples |
| [`docs/`](https://github.com/ZAHT2/sentry-mid360-navigation/tree/main/docs) | Documentation, including the demo video |
| `docs/demo/low_speed_navigation_demo.mp4` | Demo video: goal set in RViz, path planning, driving and stopping at the target |
| [`key_teleop.py`](https://github.com/ZAHT2/sentry-mid360-navigation/blob/main/key_teleop.py) | Keyboard teleoperation script, judging by its name |
| [`test_serial/`](https://github.com/ZAHT2/sentry-mid360-navigation/tree/main/test_serial) | Serial test material, judging by its name |
| [`LICENSE.md`](https://github.com/ZAHT2/sentry-mid360-navigation/blob/main/LICENSE.md) | License text |

## Good to know

- Navigation is low-speed only, to single goals or through several waypoints. The README gives no top speed, positioning accuracy or computer specification.
- Localization uses LiDAR only: small_gicp owns `map -> odom` and LiDAR odometry gives `odom -> base_footprint`. Wheel odometry goes to `/chassis/odom_raw` for monitoring and publishes no navigation transform.
- Relocalization uses `/registered_scan`, while obstacle avoidance uses separate terrain costmap clouds. This keeps moving obstacles from disturbing relocalization.
- The LiDAR transform is fixed: x -0.001, y +0.17185, z 0.200, roll 0.7854 (45 degrees if in radians), relative to `base_footprint`. The gimbal yaw transform is identity. Another robot needs its own values.
- 3D point cloud maps (`real_scans*.pcd`) are excluded from git, so the README's navigation example will not run from a fresh clone. Make your own map or obtain the file separately.
- README commands use the author's path `/home/zaht/sentry_nav_ws` and map number 15. Replace both.
- The README is bilingual. The step-by-step mapping and navigation procedures and a chassis bridge test guide are separate files with Chinese names; their contents were not reviewed for this note.
- GitHub does not recognize a standard license (NOASSERTION). The README asks that upstream package licenses and author metadata be kept. Read `LICENSE.md` before reuse.
- The upstream project is SMBU-PolarBear-Robotics-Team/pb2025_sentry_nav. This repository adds host-side mapping, fixed transforms, steadier relocalization, the chassis bridge and written procedures.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
