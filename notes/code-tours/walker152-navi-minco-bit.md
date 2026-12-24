# Code tour: navi_minco_bit: ROS 2 sentry navigation and decision stack, BIT Zhuimeng, 2026

<!-- source: https://github.com/Walker152/navi_minco_bit -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: BIT's 2026 ROS 2 sentry stack: two-lidar Point-LIO odometry, ROGMap mapping, MINCO planning, 100 Hz MPC tracking, behavior trees and the STM32 serial link. -->

ROS 2 Humble C++ stack that localizes a sentry, maps terrain, plans and tracks paths, and runs match strategy. It runs on an Intel NUC 13 (Ubuntu 22.04) and talks to an STM32 over serial. It looks complete and tuned for one robot. This tour is based on 51 of 227 text files.

[Repository](https://github.com/Walker152/navi_minco_bit) · DreamChaser (Beijing Institute of Technology) · 2026 · license: Apache-2.0 · commit `8288b75` of 2026-09-05 · [README notes](../repos/walker152-navi-minco-bit.md)

## How it runs

1. Start-up: the README names `start.bash` as the full on-robot entry (contents not seen). `livox_pointlio_intra_process.launch.py` loads `livox_ros::DriverNode` and `point_lio::LaserMappingNode` into `livox_pointlio_container`.
2. Lidar: `src/perception/livox_ros_driver2` merges the back MID-360 into the front lidar frame using `merge_extrinsic_back_to_front` and publishes `/livox/lidar` plus one IMU topic per lidar IP.
3. Odometry: `src/perception/Point-LIO` publishes pose and velocity on `/aft_mapped_to_init`, the dense undistorted cloud on `/cloud_registered_full` (for ROGMap) and the normal cloud on `/cloud_registered` (for the global costmap).
4. Nav2: `navigation2.launch.py` passes the map and `sentry1.yaml` to Nav2's stock `localization_launch.py` and to `navigation_launch.py`, which loads `planner_server` into the Point-LIO container and starts the other Nav2 servers.
5. Planning: `minco_planner/MincoPlanner` (`src/navigation/minco_planner`) queries ROGMap in process, searches with A*/SMAC, optimizes a MINCO trajectory (`opt_freq` 20 Hz) and publishes `/opt_path`.
6. Control: `minco_mpc_controller.cpp` tracks `/opt_path` at 100 Hz. `mpc_solver.cpp` solves a 10-step, 30-variable QP with qpOASES. World-frame velocity goes out on `/cmd_vel_mpc`.
7. Decisions: `bt_manager.cpp` ticks five trees in order at 30 Hz: resource, tactical, nav, stance, gimbal. `NavigateToPoseAction` sends goals to the Nav2 `navigate_to_pose` action.
8. Behavior output: `ros_interface.cpp` copies referee and robot state from `/sentry/*` topics to the blackboard, and publishes stance, spinning, tunnel, scan and purchase requests at 10 Hz on `/sentry/behaivor_send`.
9. Serial link: `com_interface_ros.hpp` runs a 10 ms loop that combines `/cmd_vel_mpc`, odometry and behavior. `com.cpp` frames packets (0xA5 0x5A header, checksum) and sends them to the STM32.
10. Serial input: `stm32_read_cb` in `com.cpp` checks each packet, then publishes team, game, radar station, online and offline sentry data on `/sentry/*` topics for the behavior trees.

## Read in this order

| File | What is there |
|---|---|
| [`src/navigation/navi2_bringup/launch/navigation2.launch.py`](https://github.com/Walker152/navi_minco_bit/blob/8288b7520ecb635bb27f16b0d49e3cf304f37a72/src/navigation/navi2_bringup/launch/navigation2.launch.py) | Main Nav2 launch: map choice, parameter file, `map` to `minimap` transform, RViz |
| [`src/navigation/navi2_bringup/params/sentry1.yaml`](https://github.com/Walker152/navi_minco_bit/blob/8288b7520ecb635bb27f16b0d49e3cf304f37a72/src/navigation/navi2_bringup/params/sentry1.yaml) | The live tuning file: MPC, MINCO, ROGMap, costmaps and speed limits |
| [`src/perception/Point-LIO/launch/`](https://github.com/Walker152/navi_minco_bit/tree/8288b7520ecb635bb27f16b0d49e3cf304f37a72/src/perception/Point-LIO/launch) | Launch files for one or two MID-360s with Point-LIO in one container |
| [`src/perception/livox_ros_driver2/config/`](https://github.com/Walker152/navi_minco_bit/tree/8288b7520ecb635bb27f16b0d49e3cf304f37a72/src/perception/livox_ros_driver2/config) | Lidar and host IPs, ports, and component parameters for one or two lidars |
| [`src/perception/Point-LIO/src/parameters.h`](https://github.com/Walker152/navi_minco_bit/blob/8288b7520ecb635bb27f16b0d49e3cf304f37a72/src/perception/Point-LIO/src/parameters.h) | Commented list of every Point-LIO parameter; a good glossary for `config/mid360.yaml` |
| [`src/perception/rog_map/include/rog_map/rog_map_core/config.hpp`](https://github.com/Walker152/navi_minco_bit/blob/8288b7520ecb635bb27f16b0d49e3cf304f37a72/src/perception/rog_map/include/rog_map/rog_map_core/config.hpp) | All ROGMap parameters with defaults: raycasting, projection, ESDF, cloud filter |
| [`src/navigation/minco_planner/src/`](https://github.com/Walker152/navi_minco_bit/tree/8288b7520ecb635bb27f16b0d49e3cf304f37a72/src/navigation/minco_planner/src) | Planner source: `minco_core`, `smac_search`, `traj_opt` (only `node_2d.cpp` was seen) |
| [`src/navigation/minco_controller/src/minco_mpc_controller.cpp`](https://github.com/Walker152/navi_minco_bit/blob/8288b7520ecb635bb27f16b0d49e3cf304f37a72/src/navigation/minco_controller/src/minco_mpc_controller.cpp) | Nav2 controller plugin: parameters, frame conversion, lever-arm compensation, output |
| [`src/navigation/minco_controller/src/mpc_solver.cpp`](https://github.com/Walker152/navi_minco_bit/blob/8288b7520ecb635bb27f16b0d49e3cf304f37a72/src/navigation/minco_controller/src/mpc_solver.cpp) | QP construction and qpOASES call |
| [`src/navigation/communication/include/com_interface_ros.hpp`](https://github.com/Walker152/navi_minco_bit/blob/8288b7520ecb635bb27f16b0d49e3cf304f37a72/src/navigation/communication/include/com_interface_ros.hpp) | ROS side of the serial link: topics, timers, yaw alignment; nearly all logic is in this header |
| [`src/navigation/communication/src/com.cpp`](https://github.com/Walker152/navi_minco_bit/blob/8288b7520ecb635bb27f16b0d49e3cf304f37a72/src/navigation/communication/src/com.cpp) | Serial port, packet framing, checksum and packet dispatch |
| [`src/navigation/communication/include/utils/`](https://github.com/Walker152/navi_minco_bit/tree/8288b7520ecb635bb27f16b0d49e3cf304f37a72/src/navigation/communication/include/utils) | `protocol.hpp` and `custom_protocol.hpp`: packet header and packet structs shared with the STM32 (not seen) |
| [`src/decision/bt_manager/tree/`](https://github.com/Walker152/navi_minco_bit/tree/8288b7520ecb635bb27f16b0d49e3cf304f37a72/src/decision/bt_manager/tree) | Behavior tree XML: nav, tactical, resource, stance and gimbal trees |
| [`src/decision/bt_manager/src/`](https://github.com/Walker152/navi_minco_bit/tree/8288b7520ecb635bb27f16b0d49e3cf304f37a72/src/decision/bt_manager/src) | Tree manager, ROS interface, map switching, field area markers, action and condition nodes |
| [`src/perception/dual_lidar_calibration/`](https://github.com/Walker152/navi_minco_bit/tree/8288b7520ecb635bb27f16b0d49e3cf304f37a72/src/perception/dual_lidar_calibration) | Offline tool that calibrates the two lidars from a rosbag |
| [`src/utils/`](https://github.com/Walker152/navi_minco_bit/tree/8288b7520ecb635bb27f16b0d49e3cf304f37a72/src/utils) | Map tools: PCD to PGM, ESDF and elevation, plus PCD transforms |

## To run it on your robot

- Lidar network: `mixed_MID360_config.json` uses host 192.168.1.47 and lidars 192.168.1.135 (front) and 192.168.1.122 (back). The IMU topic `livox/imu_192_168_1_135` is also set in the Point-LIO launch files.
- Lidar extrinsics: the example in `msg_mixed_MID360.launch.py` is [0.0, 0.4, 0.0, -0.35453, 0.0, 0.0], back to front. The default launch reads `mixed_MID360_component.yaml` instead, so set your calibration there.
- Lidar mounting in `sentry1.yaml`: `lidar_offset_y` -0.20 m (controller and planner), `lidar_roll_offset` 0.1745 rad, and ROGMap `center_offset` [0.0, 0.20, 0.0] m.
- Size and speed in `sentry1.yaml`: costmap `robot_radius` 0.20 m, corridor `robot_radius` 0.25 m, `safe_dist` 0.35 m, 3.0 m/s and 2.0 m/s^2 limits. Change both the MPC and `minco_optimizer` values.
- Serial link: `STM32_PORT` is `/dev/ttyACM0` at 115200 baud in `com.cpp`. Your embedded controller must use the packet structs in `utils/protocol.hpp` and `utils/custom_protocol.hpp`.
- Map and side: `navigation2.launch.py` defaults to `2026/rmuc2026.yaml`. The `minimap` transform is set for blue (28.7, 15, yaw 3.14); its comment says to use zeros for red.
- Field zones: tunnel, fort and other areas come from `bt_manager/utils/area.hpp`. Redo them for a new field or map origin, and check them with the `/sentry/area_markers` topic in RViz.
- Chassis: the controller sends world-frame velocity, and the README says the chassis controller maps it to the robot frame. An omnidirectional chassis is assumed.

## Worth reusing

- `mpc_solver.cpp`: small velocity-level MPC for an omnidirectional chassis with speed and acceleration limits. Needs Eigen, qpOASES and two local headers (`mpc_solver.hpp`, `color_text.hpp`).
- `minco_controller`: complete Nav2 controller plugin. Needs `ros_interfaces/MpcPositionCommand` on `/opt_path` and odometry on `/aft_mapped_to_init`.
- `dual_lidar_calibration`: offline two-lidar calibration run with `--bag`, `--config` and `--output`. Has its own `test/` folder. Needs a rosbag2 recording.
- `rog_map`: sliding 3D occupancy map with terrain projection and signed ESDF. Needs PCL, Nav2 utilities, a registered cloud and odometry.
- `livox_ros_driver2` changes: merges two MID-360s inside the driver, so later nodes see one cloud. Needs a Livox lidar pair and measured extrinsics.
- `slam.launch.py`: 2D mapping with `slam_toolbox` from the Point-LIO cloud, saving a map every 60 s through `scripts/savemap.bash`. Also needs `pointcloud_to_laserscan`.

## Watch out

- In `mpc_solver.cpp` the x and y tracking weights come from `q_along` and `q_cross`, which `configure()` never reads. Editing the first two `Q` values in `sentry1.yaml` therefore has no effect there.
- `configure()` reads `lookahead_time` without declaring it, and declares `horizon` but never reads it. The horizon is `lookahead_time` / `dt`. Check the start-up log to confirm that a changed `lookahead_time` was applied.
- `navigation2.launch.py` has the `map` to `camera_init` and `body` to `base_link` transforms commented out, and the local costmap reads `/cloud_registered_filtered`. Their publishers were not visible; find them before testing.
- In `com.cpp` only the `GameInfo` packet has a length check. Other packets are cast straight to structs, so a firmware struct mismatch can give wrong data or read past the packet.
- The behavior tree XML paths in `sentry1.yaml` are relative (`src/navigation/...`), so they resolve only when Nav2 is started from the workspace root.
- `sentry1.yaml` sets `yaw_goal_tolerance` to 6.28 rad and `movement_time_allowance` to 1000 s, so final heading is ignored and Nav2 will hardly ever report a stuck robot.
- Comments and docs can disagree with code: the README says the trees tick at 10 Hz, but `main.cpp` runs them at 30 Hz. The topic name `/sentry/behaivor_send` is misspelled on both ends; keep it.
- The repository is listed as Apache-2.0, but the ROGMap header in `config.hpp` states LGPL version 3 or later. Check the license of each package before reusing it.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
