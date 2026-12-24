# Code tour: NEXTE_Sentry_Nav: 2D sentry navigation with Livox Mid-360 on ROS Noetic, season 2024

<!-- source: https://github.com/66Lau/NEXTE_Sentry_Nav -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS Noetic 2D navigation for a sentry with a Livox Mid-360: FAST-LIO mapping, relocalization, grid map conversion, move_base planning and serial velocity output. -->

ROS packages for an onboard computer (Ubuntu 20.04, ROS Noetic, Livox Mid-360). They build a lidar map, localize in it, plan with `move_base` and send velocity to the embedded controller over serial. The chain is covered end to end, but the decision node is only a random-goal demo.

[Repository](https://github.com/66Lau/NEXTE_Sentry_Nav) · 2024 · license: MIT · commit `5531ed2` of 2025-04-20

## How it runs

1. Mapping: `sentry_slam/FAST_LIO_LOCALIZATION/launch/sentry_build_map.launch` starts `fastlio_mapping` with `FAST_LIO/config/mid360.yaml`, an `octomap_server` 2D map at 0.1 m resolution, and the laser scan conversion.
2. On exit, `sentry_slam/FAST_LIO/src/laserMapping.cpp` writes the accumulated cloud to `PCD/scans.pcd` if `pcd_save_en` is true.
3. Map conversion: `sentry_tools/pcd2pgm_package/pcd2pgm/launch/run.launch` reads `scans.pcd`, keeps heights 0.1 to 1.5 m, applies a radius filter (0.5 m, 10 points) and publishes a 0.05 m grid on `map`, to be saved with `map_server`.
4. Start-up: `sentry_nav/launch/sentry_test.launch` includes the Livox driver, `sentry_localize.launch` and `sentry_movebase.launch`, and runs `publish_initial_pose.py` with pose `0 0 0 0 0 0`.
5. Localization: `sentry_localize.launch` was not seen. Beside it, `localization_MID360.launch` runs FAST-LIO odometry, `global_localization.py` to match scans to the saved map, `transform_fusion.py`, and `map_server` with the 2D map as `prior_map`.
6. Obstacles: `PointsCloud2toLaserscan.launch` turns `/cloud_registered` points 0.0 to 1.0 m high (in the cloud's own frame) into a laser scan. `sentry_nav/param/costmap_common_params.yaml` feeds `/scan` to both costmaps.
7. Flattening: `sentry_nav/src/Trans_TF_2d.cpp` looks up `map` to `body` at up to 1000 Hz, drops height, roll and pitch, and broadcasts `map` to `body_2d`.
8. Goals: `sentry_decision/src/random_deci.cpp` publishes `/move_base_simple/goal` at 1 Hz. When `/Odometry` is within 0.8 m (x plus y distance) of the goal, it draws a new random one.
9. Planning: `sentry_nav/launch/sentry_movebase.launch` runs `move_base` with `DWAPlannerROS` at 20 Hz, and includes `velocity_smoother_ema.launch`, whose `cmd_topic` is `cmd_vel`.
10. Output: `sentry_comm/sentry_serial/src/serial_send.cpp` packs each `cmd_vel` message into 13 bytes (`0xA5`, then floats `linear_x`, `linear_y`, `angular_z`) and writes them at 115200 baud.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/66Lau/NEXTE_Sentry_Nav/blob/5531ed23fcca0c00f1b008f3ae7098e4ff398860/README.md) | English setup guide: Livox driver, FAST-LIO, relocalization, map conversion. `README_CN.md` is the Chinese version. |
| [`sentry_nav/launch/sentry_test.launch`](https://github.com/66Lau/NEXTE_Sentry_Nav/blob/5531ed23fcca0c00f1b008f3ae7098e4ff398860/sentry_nav/launch/sentry_test.launch) | Top-level launch: lidar driver, localization, initial pose and navigation. Start reading here. |
| [`sentry_nav/launch/sentry_movebase.launch`](https://github.com/66Lau/NEXTE_Sentry_Nav/blob/5531ed23fcca0c00f1b008f3ae7098e4ff398860/sentry_nav/launch/sentry_movebase.launch) | Starts `move_base`, the 2D transform node and the velocity smoother. |
| [`sentry_nav/param/`](https://github.com/66Lau/NEXTE_Sentry_Nav/tree/5531ed23fcca0c00f1b008f3ae7098e4ff398860/sentry_nav/param) | Costmap, global planner and DWA local planner settings. Some comments are in Chinese. |
| [`sentry_nav/src/Trans_TF_2d.cpp`](https://github.com/66Lau/NEXTE_Sentry_Nav/blob/5531ed23fcca0c00f1b008f3ae7098e4ff398860/sentry_nav/src/Trans_TF_2d.cpp) | Projects the 3D lidar pose to the 2D frame `body_2d`. The two `*odom*` files beside it are disabled in the launch file. |
| [`sentry_slam/FAST_LIO_LOCALIZATION/launch/`](https://github.com/66Lau/NEXTE_Sentry_Nav/tree/5531ed23fcca0c00f1b008f3ae7098e4ff398860/sentry_slam/FAST_LIO_LOCALIZATION/launch) | Launch files for mapping, localization, map alignment and scan conversion. The `sentry_*` and `localization_MID360` files matter most. |
| [`sentry_slam/FAST_LIO_LOCALIZATION/scripts/`](https://github.com/66Lau/NEXTE_Sentry_Nav/tree/5531ed23fcca0c00f1b008f3ae7098e4ff398860/sentry_slam/FAST_LIO_LOCALIZATION/scripts) | Python nodes: `global_localization.py`, `transform_fusion.py`, `publish_initial_pose.py`. |
| [`sentry_slam/FAST_LIO/config/`](https://github.com/66Lau/NEXTE_Sentry_Nav/tree/5531ed23fcca0c00f1b008f3ae7098e4ff398860/sentry_slam/FAST_LIO/config) | Lidar settings. The Mid-360 mapping launch files load `mid360.yaml`. `mid360_down.yaml` flips the lidar y and z axes, but no launch file shown loads it. |
| [`sentry_slam/FAST_LIO/src/`](https://github.com/66Lau/NEXTE_Sentry_Nav/tree/5531ed23fcca0c00f1b008f3ae7098e4ff398860/sentry_slam/FAST_LIO/src) | FAST-LIO lidar-inertial odometry, adapted to `livox_ros_driver2`: `laserMapping.cpp`, `IMU_Processing.hpp`, `preprocess.cpp`. |
| [`sentry_slam/FAST_LIO/PCD/`](https://github.com/66Lau/NEXTE_Sentry_Nav/tree/5531ed23fcca0c00f1b008f3ae7098e4ff398860/sentry_slam/FAST_LIO/PCD) | Saved maps: `scans.pgm`, `scans.yaml`, `scans1.pgm`. |
| [`sentry_tools/pcd2pgm_package/`](https://github.com/66Lau/NEXTE_Sentry_Nav/tree/5531ed23fcca0c00f1b008f3ae7098e4ff398860/sentry_tools/pcd2pgm_package) | Converts a saved point cloud into a 2D grid map. |
| [`sentry_tools/velocity_smoother_ema/`](https://github.com/66Lau/NEXTE_Sentry_Nav/tree/5531ed23fcca0c00f1b008f3ae7098e4ff398860/sentry_tools/velocity_smoother_ema) | Velocity command smoother; settings in `param/smoother.yaml`. |
| [`sentry_decision/src/`](https://github.com/66Lau/NEXTE_Sentry_Nav/tree/5531ed23fcca0c00f1b008f3ae7098e4ff398860/sentry_decision/src) | Random goal demo: `random_deci.cpp`, with its limits in `random_deci.h`. |
| [`sentry_comm/sentry_serial/src/`](https://github.com/66Lau/NEXTE_Sentry_Nav/tree/5531ed23fcca0c00f1b008f3ae7098e4ff398860/sentry_comm/sentry_serial/src) | Serial sender `serial_send.cpp` and packet layout `serial_send.h`. |
| [`sentry_slam/Point-LIO/`](https://github.com/66Lau/NEXTE_Sentry_Nav/tree/5531ed23fcca0c00f1b008f3ae7098e4ff398860/sentry_slam/Point-LIO) | Alternative odometry using `livox_ros_driver2`. No launch file shown in the navigation chain uses it, and it has no Mid-360 config. |

## To run it on your robot

- Network: the README uses host IP `192.168.1.50` and lidar IP `192.168.1.180`. Set your own in the separately installed Livox SDK2 and `livox_ros_driver2` config files.
- Lidar position: `sentry_build_map.launch` has static transforms of -0.10 m x and -0.11 m y for `body` to `body_foot` and `camera_init` to `robot_foot_init`. Measure yours, and check `sentry_localize.launch` for the same values.
- Lidar: set `blind`, `scan_line` and the lidar-to-IMU `extrinsic_T`/`extrinsic_R` in `mid360.yaml`. Mapping loads the FAST_LIO copy (`blind` 0.3 m); `localization_MID360.launch` loads the FAST_LIO_LOCALIZATION copy (0.5 m).
- Robot size: set `robot_radius` (0.40 m) or a `footprint`, and `inflation_radius` (0.3 m), in `sentry_nav/param/costmap_common_params.yaml`.
- Speed: `base_local_planner_params.yaml` sets 1 m/s in x and y, 1.0 rad/s and 10 m/s^2. Names such as `max_trans_vel` and `max_rot_vel` differ between `dwa_local_planner` versions, so check the `move_base` log for renamed-parameter warnings.
- Map: record your own `scans.pcd`, convert it and save it with `map_server`. In `sentry_slam/FAST_LIO/PCD/scans.yaml`, replace the `/home/rm/ws_sentry/...` image path, origin and resolution (0.1 m there, 0.05 m from `run.launch`).
- Serial: set the port (`/dev/ttyACM0`) in `sentry_serial.launch`. The baud rate is fixed in `serial_send.cpp`. Your embedded controller must parse the 13-byte packet in `serial_send.h`.
- Goals: `random_deci.h` fixes the first goal at (4, 2) m and the random area at x 0 to 8 m, y 0 to 5 m, in frame `robot_foot_init`. Change these to your field and recompile.

## Worth reusing

- `sentry_comm/sentry_serial`: small `cmd_vel` to serial bridge. Needs ROS 1 and the `serial` library.
- `sentry_nav/param/`: a starting set of costmap and DWA settings for an omnidirectional chassis. Needs `move_base`, `dwa_local_planner` and matching frame names.
- `sentry_nav/src/Trans_TF_2d.cpp`: short node that flattens a 3D pose to 2D. Needs only `roscpp` and `tf`.
- `sentry_tools/pcd2pgm_package`: point cloud to grid map conversion with height and radius filters set in `run.launch`.
- `sentry_slam/FAST_LIO`: FAST-LIO already changed to `livox_ros_driver2`, with Mid-360 settings. Needs PCL, Eigen and the Livox driver.
- `PointsCloud2toLaserscan.launch`: settings for the standard `pointcloud_to_laserscan` package, 0.05 to 30 m range over a full circle.

## Watch out

- The serial packet has no checksum, tail or counter, and the node never sends a stop if `cmd_vel` messages cease. Add a command timeout on the embedded controller.
- `sentry_test.launch` does not directly start `sentry_serial.launch` or `random_deci.launch`. Run them separately. The robot will chase random goals once both are running, and goals are not checked against the map.
- `sentry_movebase.launch` does not remap the `move_base` output, and the smoother also uses `cmd_vel`. Check `smoother.yaml` (not seen) and `rostopic info` to make sure raw and smoothed commands do not share a topic.
- `inflation_radius` (0.3 m) is smaller than `robot_radius` (0.40 m), so paths may pass too close to obstacles. Tune this before driving fast.
- `global_planner_params.yaml` sets up `GlobalPlanner`, but no parameter or launch file shown sets `base_global_planner`, so these values may be unused. Check which planner `move_base` loads.
- `Trans_TF_2d.cpp` still broadcasts after a failed lookup, so `body_2d` can be wrong until localization works. Skip the broadcast when the lookup fails.
- `Trans_odom_2d.cpp` subscribes to `/cmd_vel` with an odometry callback, so the message types do not match. It is commented out in the launch file; fix it before use.
- The top-level license is MIT, but FAST_LIO, FAST_LIO_LOCALIZATION and Point-LIO have their own `LICENSE` files. Read those before reusing the code. `scans.pcd` is not in the file list, so record a map first.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
