# LCRM_Navigation: ROS 2 Nav2 workspace for sentry and infantry, HBUT Lichuang, season 2027

<!-- source: https://github.com/LC-RoboMaster/LCRM_Navigation -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble and Nav2 workspace for 2027 sentry and infantry robots, with passage routing for a shape-changing chassis, a Qt passage editor and small_gicp relocalization. -->

ROS 2 Humble and Nav2 workspace for sentry and infantry robots by the Lichuang team of Hubei University of Technology. It extends PolarBear's 2025 sentry navigation with routing through mapped passages for a chassis that changes shape. It has real-robot, mapping and simulation scripts; the README gives no test results.

[Repository](https://github.com/LC-RoboMaster/LCRM_Navigation) · C++ · Lichuang (Hubei University of Technology) · 2027 · license: Apache-2.0 · last change 2026-12-23

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- Nav2
- colcon
- Qt, for the passage map editor (version not stated)
- Livox lidar implied by the bundled `livox_ros_driver2` (model not stated)
- Embedded controller that speaks the `lc_rm_serial` protocol at 921600 baud (team uses basic_framework)

## Build and run

1. Build from the workspace root: `source /opt/ros/humble/setup.bash`, then `./build.sh` (colcon Release build), then `source install/setup.bash`.
2. Map on the real robot: `bash rm_navigation_bringup_slam.sh` (runs with `slam:=True`).
3. Before stopping the mapping launch, run `bash save_map.sh scans` in a second terminal to write `scans.pgm` and `scans.yaml`.
4. Stop the mapping launch with Ctrl-C and wait for the `Saved ... points` log line; `pcd_map_saver` writes `scans.pcd` on exit, by default to the launch directory.
5. Run `bash cp_map_data.sh` to copy the three map files into `pb2025_nav_bringup` and rebuild.
6. Navigate on the real robot with the saved map: `bash rm_navigation_bringup.sh` (runs with `slam:=False`).
7. Start the decision node with `cmd_launch.sh`. Start the `domain_bridge` message bridge (ROS_DOMAIN_ID=20) with `cmd_bridge_bringup.sh`.
8. For simulation, the file list has `rm_navigation_bringup_sim.sh`; the README does not describe its use.

## Where things are

| Path | What is there |
|---|---|
| `src/lc_passage_nav2/README.md` | Passage navigation: use, runtime parameters and verification |
| `src/lc_passage_nav2/docs/INTERFACES.md` | Command and feedback interface for the chassis shape change |
| `tools/passage_map_editor/README.md` | C++/Qt editor for drawing rotated rectangular passages on a saved map |
| `docs/passage_packages.md` | Which packages belong to the passage feature |
| `src/lc_robot_cmd` | Decision node: finite state machine plus Nav2 actions for decisions, chasing and returning home |
| `src/lc_rm_serial` | Serial protocol package for the embedded controller, 921600 baud |
| `src/lc_robot_description/README.md` | `lc_sentry2027` robot model and how to launch it |
| `src/pb2025_sentry_nav` | PolarBear 2025 sentry navigation, with point_lio, livox_ros_driver2 and pb_nav2_plugins |
| `src/pb2025_robot_description` | PolarBear robot description package, with sdformat_tools, rmoss_gz_resources and joint_state_publisher |
| `src/navigation_msg_bridge` | Bridge node from `/cmd_vel` to `/cmd_vel_to_cv` |
| `src/fake_localization` | Simulation localization: turns `/initialpose` into the `map -> odom` transform |
| [`map/`](https://github.com/LC-RoboMaster/LCRM_Navigation/tree/main/map) | Map folder; contents not described in the README |

## Good to know

- Passage routing uses the TDT global planner plugin, with shape-change state handled inside the PID controller. The robot follows the center line of each drawn passage, and live low obstacles are still avoided.
- Passages are optional: online mapping and navigation work without a passage file. To use them, save a map, draw passages in the editor, then load the map and passage file together.
- `scans.pcd`, `scans.pgm` and `scans.yaml` must share one coordinate frame, so use files from the same mapping run. small_gicp uses the PCD directly as the map-frame prior, with no pre-rotation.
- Do not use `point_lio/PCD/scans.pcd`. It is in the `camera_init` frame and has a yaw offset set by the gimbal angle at mapping start, so the robot would appear rotated on the map.
- Relocalization runs continuously by default, every 0.5 s with at most 10 GICP iterations. Settings are under `small_gicp_relocalization` in `nav2_params.yaml`.
- To save CPU, pass `continuous_relocalization:=false` (stop after first convergence) or a longer interval such as `relocalization_interval:=1.5` to `rm_navigation_bringup.sh`. No rebuild is needed.
- For another robot, expect to replace the `lc_sentry2027` model and match or rewrite the serial protocol. Shape-change commands only apply to a chassis with that mechanism.
- The README does not state the lidar model, onboard computer, dependency install steps or any measured performance.
- The repository is Apache-2.0. Third-party packages in `src/` keep their upstream licenses, and the README lists no license for `lc_rm_serial`. The packages' own `.git` metadata was removed, so they are not linked to upstream.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
