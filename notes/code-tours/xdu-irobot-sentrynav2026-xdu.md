# Code tour: SentryNav2026_XDU: sentry navigation and decision stack, IRobot (Xidian), 2026

<!-- source: https://github.com/XDU-IRobot/SentryNav2026_XDU -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble sentry stack from Xidian University (2026): LiDAR localization, Nav2 with slope and target tracking plugins, behavior tree, CAN and referee system links, and Gazebo simulation. -->

ROS 2 Humble workspace for an autonomous sentry: LiDAR odometry, Nav2 with custom plugins, behavior tree, referee system and CAN links. Runs on a NUC with Ubuntu 22.04. It holds competition maps and logs; this tour saw only part of the source, mostly configs, launch files and communication nodes.

[Repository](https://github.com/XDU-IRobot/SentryNav2026_XDU) · IRobot (Xidian University) · 2026 · license: not stated · commit `32c6b73` of 2026-12-01 · [README notes](../repos/xdu-irobot-sentrynav2026-xdu.md)

## How it runs

1. Start-up: `src/bringup/launch/start.launch.py` reads `sequential_nodes.yaml` and starts each entry on a timer. The default gap is 2.0 s (`post_start_delay`); an entry can override it with `wait_after`.
2. Localization: per the README, `src/perception/Super-LIO` gives LiDAR-inertial odometry from a Livox MID360 and `src/perception/lightning-lm` relocalizes on a saved map. Their main code was not in the files shown.
3. Referee data: `rm_referee/src/referee_node.cc` reads the serial link in a thread, decodes it with `librm` and publishes `/rm_referee/*` topics. It also offers the `/rm_referee/tx` service for sending raw frames.
4. CAN input: `can_receive`, set in `src/bringup/config/can_params.yaml`, uses ID `0x180` on `can0` with output topics `/target/yaw`, `/target/pitch`, `/target/distance` and `/diankong/yaw` (embedded control yaw) at 50 Hz.
5. Target pose: `can_comm/src/target_frame_node.cpp` turns yaw, pitch and distance into a map-frame `/detected_target_pose`. If `/planner_name` is `ElasticTracker`, it also sends a `NavigateToPose` goal.
6. Decision: `sentry_nav_bt/launch/sentry_nav_bt.launch.py` runs `navigate_bt_node` with `uc_adaptive_training.xml`. `goal_selector_node.cpp` and `random_selector_node.cpp` pick `waypoint_<name>` poses from the blackboard.
7. Path planning: the custom `ElasticTracker` planner, set in `nav2_params.yaml`, follows `/detected_target_pose`. It replans at 10 Hz, has a polygon tracking zone, and holds position once the target is lost for 1.0 s.
8. Path following: `src/bringup/config/nav2_params.yaml` runs the controller at 30 Hz, with `FollowPath` (MPPI plus a slow approach) or `AdaptiveMppi`, which switches between normal, uphill and downhill parameter sets.
9. Aiming at fixed targets: `can_comm/src/yaw_controller_node.cpp` takes `/yaw_controller` (0 = `NLJG`, apparently the power rune; 1 = outpost), locks one yaw and publishes `/target_yaw` at 30 Hz with drift compensation.
10. CAN output: `can_send`, set in `can_params.yaml`, packs `/cmd_vel`, `/vw`, mode topics and `/target_yaw` into one frame, ID `0x190`, at 500 Hz. `/cmd_vel` and `/vw` have 0.1 s timeouts.

## Read in this order

| File | What is there |
|---|---|
| [`src/bringup/launch/start.launch.py`](https://github.com/XDU-IRobot/SentryNav2026_XDU/blob/32c6b73b2fb0a9d6ff10d88a7a1c09ff43c667c0/src/bringup/launch/start.launch.py) | Main entry point: timed start of every node listed in a YAML file |
| [`src/bringup/config/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/32c6b73b2fb0a9d6ff10d88a7a1c09ff43c667c0/src/bringup/config) | Central settings: `sequential_nodes.yaml` (what starts, and which localization mode), `nav2_params.yaml`, `can_params.yaml`, `lidar.yaml` |
| [`src/bringup/behavior_trees/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/32c6b73b2fb0a9d6ff10d88a7a1c09ff43c667c0/src/bringup/behavior_trees) | Nav2 behavior tree XML files with replanning and recovery |
| [`src/decision/sentry_nav_bt/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/32c6b73b2fb0a9d6ff10d88a7a1c09ff43c667c0/src/decision/sentry_nav_bt) | Match decision tree: `navigate_bt_node`, tree XML in `config/bt/`, subtrees in `config/bt/modules/`, points in `config/waypoints.json` |
| [`src/decision/sentry_nav_bt_gui/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/32c6b73b2fb0a9d6ff10d88a7a1c09ff43c667c0/src/decision/sentry_nav_bt_gui) | rqt panel `SimpleNavControl` for testing simple navigation |
| [`src/navigation/sentry_navigation/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/32c6b73b2fb0a9d6ff10d88a7a1c09ff43c667c0/src/navigation/sentry_navigation) | TF tree management and Nav2 launch, per the README |
| [`src/navigation/nav2_plugins/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/32c6b73b2fb0a9d6ff10d88a7a1c09ff43c667c0/src/navigation/nav2_plugins) | Custom plugins: `pri_adaptive_mppi`, `elastic_tracker_nav2`, `goal_approach_controller`, `teammate_cost_layer`, `line_crossing_layer` and others, each with a README |
| [`src/communication/can_comm/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/32c6b73b2fb0a9d6ff10d88a7a1c09ff43c667c0/src/communication/can_comm) | CAN link between NUC and embedded controller, target pose node, yaw node, debug GUI |
| [`src/communication/rm_referee_ros2/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/32c6b73b2fb0a9d6ff10d88a7a1c09ff43c667c0/src/communication/rm_referee_ros2) | Referee system driver, raw data recorder and replay node |
| [`src/communication/ground_pos_relay/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/32c6b73b2fb0a9d6ff10d88a7a1c09ff43c667c0/src/communication/ground_pos_relay) | Relays friendly robot positions through referee robot-to-robot messages and converts frames; includes a GUI simulator |
| [`src/communication/serial_comm/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/32c6b73b2fb0a9d6ff10d88a7a1c09ff43c667c0/src/communication/serial_comm) | Old USB serial link, marked as retired in the README |
| [`src/perception/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/32c6b73b2fb0a9d6ff10d88a7a1c09ff43c667c0/src/perception) | Super-LIO, lightning-lm, the Livox and Odin drivers, D435 depth to point cloud, and robot body point filter |
| [`src/tools/sim/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/32c6b73b2fb0a9d6ff10d88a7a1c09ff43c667c0/src/tools/sim) | Gazebo simulation: target tracking (`sim.launch.py`) and slope controller test (`test_adaptive_mppi.launch.py`) |
| [`src/tools/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/32c6b73b2fb0a9d6ff10d88a7a1c09ff43c667c0/src/tools) | Also holds the referee mock, PCD to Nav2 map converter, IMU tilt calibration and rosbag recorder |
| [`script/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/32c6b73b2fb0a9d6ff10d88a7a1c09ff43c667c0/script) | `depend_install.sh` installs dependencies; `build.sh` builds Pangolin, then lightning-lm, then all packages |
| [`26UC_data/bt_log/`](https://github.com/XDU-IRobot/SentryNav2026_XDU/tree/32c6b73b2fb0a9d6ff10d88a7a1c09ff43c667c0/26UC_data/bt_log) | Behavior tree logs, some dated 2026-07-31. A nearby top-level folder with a Chinese name holds University Championship map files |

## To run it on your robot

- `src/bringup/config/can_params.yaml`: CAN port `can0`, send ID `0x190`, receive ID `0x180`, topic names. Your embedded controller must use the same frame layout; the CAN packing code was not in the files shown.
- `src/bringup/config/lidar.yaml`: LiDAR mounting position and angles. The README says to set this before launch. `src/tools/imu-calib` calibrates the static tilt.
- `src/bringup/map/`: for relocalization, build your own `map.pcd`, `map.pgm` and `map.yaml` and put them here. Choose the localization mode in `src/bringup/config/sequential_nodes.yaml`.
- `src/bringup/config/nav2_params.yaml`: speed and acceleration limits, motion model `Omni`, and critic weights. `FollowPath` is capped at 0.6 m/s, `normal` at 1.0 m/s, `uphill` at 5.0 m/s.
- Field coordinates (m, map frame): `ramp_a.point_1`, `ramp_a.point_2` and `tracking_zone_vertices` in `nav2_params.yaml`; `NLJG_pose_x/y` and `outpost_pose_x/y` in `can_params.yaml`; `sentry_nav_bt/config/waypoints.json`.
- `rm_referee/launch/referee_node.launch.py`: serial device `/dev/ttyUSB0`, `new_vt` (921600 baud for the VT03 video link, otherwise 115200) and `raw_data_path`.
- `src/perception/d435_process_pcl/config/params.yaml`: D435 pose on `base_link` (`tf_x` -0.12 m, roll -90 deg, yaw 90 deg), depth range 0.2 to 3.0 m, camera topics.
- `target_frame_node.cpp`: adds 180 deg to the received yaw because 0 deg means the rear of `base_link`. Change this if your gimbal uses another zero.

## Worth reusing

- `referee_node.cc` and `referee_replay_node.cc`: referee system to ROS 2 topics, with recording and timed replay from a chosen `game_progress`. Needs `librm` and `rm_referee_msgs`.
- `start.launch.py`: generic launcher that starts nodes or commands in order from a YAML list. Needs only ROS 2 launch and PyYAML.
- `pri_adaptive_mppi`: switches MPPI parameter sets when the path crosses a configured line such as a ramp. Needs Nav2 MPPI; `test_adaptive_mppi.launch.py` tests it in Gazebo.
- `ground_pos_relay_sim_node.cpp`: complete example of building a `0x0301` robot-to-robot frame with CRC8 and CRC16. Needs `rm_referee_msgs` and the `/rm_referee/tx` service.
- `sentry_nav_bt.launch.py`: saves full terminal output to a dated folder per run, and `validate_bt_only` checks tree XML without running it.
- `goal_selector_node.cpp` and `random_selector_node.cpp`: small waypoint nodes for BehaviorTree.CPP. They need `waypoint_<name>` poses on the blackboard.

## Watch out

- `target_frame_node.cpp` has no input timeout. If target data stops while the last distance is above 0, it keeps publishing the old target with a new timestamp, so the planner's 1.0 s lost-target timeout may not trigger.
- `target_frame_node.cpp` sets `nav_goal_active_` to true even when Nav2 rejects the goal. No result then arrives to clear it, so automatic tracking goals can stay blocked until restart.
- `yaw_controller_node.cpp`: on embedded yaw timeout the log says the last offset is kept, but the code recomputes it from old yaw and current TF yaw. The yaw command then shifts as the robot turns.
- `yaw_controller_node.cpp` computes the target yaw once per trigger. If the robot then drives elsewhere, the angle is wrong until `/yaw_controller` is sent again. There is no off command.
- `nav2_params.yaml`: `uphill` allows 5.0 m/s, but `velocity_smoother` is set to limit x and y to 2.5 m/s each. `movement_time_allowance` is 999 s, so the progress checker will rarely report a stuck robot.
- Fix personal absolute paths in `sim_nav2_params.yaml` (`/home/mac/...`, package `elastic_tracker_sim`, not `sim`), `test_map.launch.py` (`/media/gc/...`) and `referee_node.launch.py` (`/home/nuc/...`, lacks the `communication` folder).
- `start.launch.py` waits fixed times and never checks that a node is ready. Its unused helper `_make_absolute_path` refers to undefined names and would fail on a relative path.
- No license is stated for the repository. Bundled third-party code has its own terms (ETL is MIT), and `librm` is included twice, so check each package before copying.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
