# Code tour: sentry_localization: ROS 2 map, AMCL, SLAM and EKF localization, Thornbots sentry 2026

<!-- source: https://github.com/Thornbots/sentry_localization -->
<!-- section: autonomy/localization-mapping -->
<!-- about: ROS 2 package that locates a sentry on the field from wheel odometry and a 2D lidar, using rf2o, an EKF and AMCL or slam_toolbox, with map saving and a CAD-to-map tool. -->

ROS 2 C++ and Python package for the onboard computer of the Thornbots ARC 2026 sentry. It turns wheel odometry and a 2D lidar scan into a local pose and a field pose with covariance. It has tests, CI and a saved field map, but needs sibling Thornbots packages; EKF noise values are marked as first-pass guesses.

[Repository](https://github.com/Thornbots/sentry_localization) · Thornbots (Rose-Hulman Institute of Technology) · 2026 · license: Apache-2.0 · commit `b46c7ef` of 2026-11-16

## How it runs

1. `launch/localization.launch.py` reads `localization_mode` (`slam`, `mapping`, `amcl`, `none`; default `amcl`) and `use_rf2o` (default `true`), then starts the matching nodes. The README says to enter through `thornbots_pkg/launch/auto.launch.py`.
2. `scripts/seeded_ekf` waits for a nonzero `robot_id` on `/dji_serial_bridge/ref_sys`. It starts `ekf_node` with `initial_state` after a fresh `/odom` near zero, and `localization_backend` (AMCL or saved-map SLAM) with the team start pose.
3. `src/ekf_input_publisher.cpp` turns `/odom` into `/localization/ekf_input` using `ekf_input()` in `include/sentry_localization/ekf_input.hpp`: it keeps the twist, sets heading to identity and drops raw x/y.
4. `rf2o_laser_odometry_node` (external Thornbots fork, tuned in `config/rf2o.yaml`) matches `/scan` and outputs `/scan_odom`. It grades each match good, degraded or failed; a failed match moves by the `/odom` increment instead.
5. `src/passthrough_odom_publisher.cpp`, run as `scan_navigation_publisher`, adds the team start to `/scan_odom` through `NavigationOffset` and publishes `/localization/scan_odom`.
6. `ekf_node` from `robot_localization` (`config/ekf.yaml`, 30 Hz, 2D mode) fuses wheel vx, vy and fixed yaw with rf2o x, y. Output is `/localization/odom` in frame `nav_odom`.
7. With `use_rf2o:=false` there is no EKF: `src/passthrough_odom_publisher.cpp` adds the team start to raw `/odom` and publishes `/localization/odom` directly.
8. `src/localization_backend.cpp` runs `map_server` plus `TrackedMountAmcl`, or `ZeroOriginSlam`, with a lifecycle manager in one process, one executor per node. The backend broadcasts `map->nav_odom`.
9. `src/map_pose_publisher.cpp` pairs each backend pose with the interpolated local pose at the same stamp, applies that correction to every `/localization/odom` message and publishes `/localization/map_odom`. Bad data gives NaN x/y.
10. In `mapping` mode, `src/map_autosaver.cpp` saves the pose graph and `map.pgm`/`map.yaml` every 30 s if `autosave_map` is on, and on request through `/map_autosaver/save_now` (`srv/SaveMap.srv`).

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Thornbots/sentry_localization/blob/b46c7efff49d18c238af6e0a6945d8202908c58c/README.md) | Topic and frame contract, mode tables, launch arguments, map saving rules and tuning notes |
| [`launch/localization.launch.py`](https://github.com/Thornbots/sentry_localization/blob/b46c7efff49d18c238af6e0a6945d8202908c58c/launch/localization.launch.py) | All launch arguments, node conditions, remaps and the EKF start-up |
| [`scripts/seeded_ekf`](https://github.com/Thornbots/sentry_localization/blob/b46c7efff49d18c238af6e0a6945d8202908c58c/scripts/seeded_ekf) | Start gate: the map backend waits for the team, the EKF also for odometry. Described here from its tests, not its source |
| [`include/sentry_localization/navigation_offset.hpp`](https://github.com/Thornbots/sentry_localization/blob/b46c7efff49d18c238af6e0a6945d8202908c58c/include/sentry_localization/navigation_offset.hpp) | `NavigationOffset`: latches the first valid team and adds its start position |
| [`include/sentry_localization/ekf_input.hpp`](https://github.com/Thornbots/sentry_localization/blob/b46c7efff49d18c238af6e0a6945d8202908c58c/include/sentry_localization/ekf_input.hpp) | `ekf_input()`: builds the velocity and fixed-heading EKF measurement |
| [`src/passthrough_odom_publisher.cpp`](https://github.com/Thornbots/sentry_localization/blob/b46c7efff49d18c238af6e0a6945d8202908c58c/src/passthrough_odom_publisher.cpp) | Node around `NavigationOffset`, used for raw odometry or for rf2o output |
| [`src/localization_backend.cpp`](https://github.com/Thornbots/sentry_localization/blob/b46c7efff49d18c238af6e0a6945d8202908c58c/src/localization_backend.cpp) | `TrackedMountAmcl`, `ZeroOriginSlam` and the `Backend` class that runs them in one process |
| [`src/map_pose_publisher.cpp`](https://github.com/Thornbots/sentry_localization/blob/b46c7efff49d18c238af6e0a6945d8202908c58c/src/map_pose_publisher.cpp) | Publishes one field pose, valid or NaN, per local odometry message |
| [`src/map_pose_core.cpp`](https://github.com/Thornbots/sentry_localization/blob/b46c7efff49d18c238af6e0a6945d8202908c58c/src/map_pose_core.cpp) | 2D pose math, covariance rotation and `usable_backend_covariance()`, without `rclcpp` |
| [`config/ekf.yaml`](https://github.com/Thornbots/sentry_localization/blob/b46c7efff49d18c238af6e0a6945d8202908c58c/config/ekf.yaml) | `robot_localization` inputs, fused axes and process noise |
| [`config/amcl.yaml`](https://github.com/Thornbots/sentry_localization/blob/b46c7efff49d18c238af6e0a6945d8202908c58c/config/amcl.yaml) | Particle filter settings for a holonomic chassis and an A2M8 lidar |
| [`config/rf2o.yaml`](https://github.com/Thornbots/sentry_localization/blob/b46c7efff49d18c238af6e0a6945d8202908c58c/config/rf2o.yaml) | Scan-match variances, grading thresholds and parked-reference settings |
| [`config/slam.yaml`](https://github.com/Thornbots/sentry_localization/blob/b46c7efff49d18c238af6e0a6945d8202908c58c/config/slam.yaml) | `slam_toolbox` settings, with `lidar` as the base frame |
| [`src/map_autosaver.cpp`](https://github.com/Thornbots/sentry_localization/blob/b46c7efff49d18c238af6e0a6945d8202908c58c/src/map_autosaver.cpp) | Periodic and on-request map saving with staging and checks; file writing is in `src/map_image.cpp` |
| [`tools/field_map.py`](https://github.com/Thornbots/sentry_localization/blob/b46c7efff49d18c238af6e0a6945d8202908c58c/tools/field_map.py) | Builds an occupancy map from the field's SDF world and STL meshes at lidar height |
| [`test/`](https://github.com/Thornbots/sentry_localization/tree/b46c7efff49d18c238af6e0a6945d8202908c58c/test) | gtest and pytest files for pose math, team offset, start gate, map saver and field map |

## To run it on your robot

- Team start: pass `red_start_x`, `red_start_y`, `blue_start_x`, `blue_start_y` in metres in the map frame to `launch/localization.launch.py`. `/odom` must start near zero: over 0.3 m from the origin is refused before the first accepted pose.
- Referee input: `src/passthrough_odom_publisher.cpp` and `scripts/seeded_ekf` use `dji_serial_bridge` `RefSysStatus` (`robot_id`, `is_on_blue_team`) on `/dji_serial_bridge/ref_sys`. Publish the same message or change both files.
- Frames: supply TF `odom->root`, `root->lidar` and a translation-only `nav_odom->odom`, which `thornbots_pkg` normally provides. Names are set in `config/amcl.yaml`, `config/ekf.yaml`, `config/slam.yaml` and the launch file.
- Chassis heading: `ekf_input()` sets yaw to zero because this robot's `root` frame does not rotate with the chassis. If your base frame turns, rewrite `include/sentry_localization/ekf_input.hpp` and the yaw noise in `config/ekf.yaml`.
- Lidar: range limits of 0.15 to 12.0 m fit an RPLIDAR A2M8. Change `laser_min_range` and `laser_max_range` in `config/amcl.yaml`, and `min_laser_range` and `max_laser_range` in `config/slam.yaml`.
- Map: `map/clean_map` is a slice of the ARC field at 0.357 m lidar height. For another field or lidar height, rebuild it with `tools/field_map.py` (`--z`, `--seed`) or record one in `mapping` mode, then pass `map_file`.
- Drive type: `config/amcl.yaml` uses `nav2_amcl::OmniMotionModel` with `alpha1` to `alpha5` at 0.0875. Change the model for a non-holonomic chassis and retune the noise.
- Save path: `map_save_dir` defaults to `/workspaces/isaac_ros-dev/maps`, a container path. Override it in the launch call on any other computer.

## Worth reusing

- `TrackedMountAmcl` in `src/localization_backend.cpp`: AMCL for a lidar on a moving head, refreshing the mount x/y from TF at each scan. Depends on `nav2_amcl` protected members.
- `src/map_pose_core.cpp` and its header: 2D pose composition, map correction and covariance checks. Standard C++ only, with gtest cases in `test/test_map_pose_core.cpp`.
- `src/map_pose_publisher.cpp`: applies late AMCL or SLAM poses to current odometry by matching stamps. Needs `map_pose_core` and standard ROS 2 messages.
- `tools/field_map.py`: turns an SDF world with binary STL collision meshes into a map image. Needs numpy, scipy, Pillow and PyYAML; mesh URIs must start with `model://sim/`.
- `src/map_image.cpp`: writes an occupancy grid as `map_server` `.pgm` and `.yaml` text, plus `write_atomic()`. No ROS dependency.
- `include/sentry_localization/navigation_offset.hpp`: header-only team start offset. Depends only on `nav_msgs`.

## Watch out

- With default settings nothing localizes until the referee system reports a nonzero robot ID. For room tests set `seed_require_team:=false`; the launch text says AMCL and saved-map SLAM still need the real referee signal.
- `/localization/map_odom` sends NaN x/y and infinite variance when the backend pose is missing, invalid or over 1 s old. Every consumer must check for this before using the position.
- `slam` mode, and `mapping` with `load_map:=true` (the default), need a `.posegraph`/`.data` pair. None ships, so first record a map with `load_map:=false`.
- `config/ekf.yaml` says its noise values are starting guesses, and its comments report about an 80% pass rate for one drift check in isolated runs. `config/rf2o.yaml` calls its variances guesses too.
- Do not lower the AMCL `alpha` values freely: comments in `config/amcl.yaml` say 0.05 crashes AMCL through a particle-tree bug, and 0.0875 was the lowest tested value that did not.
- The package does not stand alone: it uses `dji_serial_bridge`, a Thornbots fork of rf2o, `thornbots_pkg` for TF and start-up, and fork-only `robot_localization` options for lockstep simulation.
- The first valid team is kept for the whole run in `NavigationOffset`. If the referee system first reports the wrong color, restart the nodes to correct the start position.
- The launch file shuts down the whole launch when the EKF process exits. Once the team is known, `seeded_ekf` exits with an error if no usable `/odom` arrives within 15 s, so a missing odometry source can stop everything.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
