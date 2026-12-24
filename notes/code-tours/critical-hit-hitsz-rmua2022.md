# Code tour: RMUA 2022 AI Challenge perception and decision ROS code, Critical HIT (HIT Shenzhen)

<!-- source: https://github.com/Critical-HIT-hitsz/RMUA2022 -->
<!-- section: autonomy/ai-challenge -->
<!-- about: ROS code for RMUA 2022 autonomous robots: armor plate auto-aim, four-camera robot detection, behavior-tree decisions, and arena sentry-post tracking with TensorRT. -->

ROS C++ nodes for autonomous robots: armor plate auto-aim, four-camera robot detection, decision making, and a separate tracker for two fixed arena sentry-post cameras. Detection networks need an NVIDIA GPU (CUDA, TensorRT). Localization, path planner, camera driver and referee system link are not in the file list.

[Repository](https://github.com/Critical-HIT-hitsz/RMUA2022) · Critical HIT (Harbin Institute of Technology, Shenzhen) · 2022 · license: MIT; README limits use to technical exchange between RoboMaster teams, no commercial use · commit `dadeb19` of 2023-02-08 · [README notes](../repos/critical-hit-hitsz-rmua2022.md)

## How it runs

1. Sentry post: `robot_sentry/src/sentry_beta/sentry_node.cpp` takes two compressed camera topics, undistorts each image and warps it to a 900x480 top view using `master_H.yaml` and `slave_H.yaml`.
2. `sort/trrt_detector.cpp` runs the network at 640x640, keeps scores above 0.7, applies rotated-box NMS, and `yolo2xya` converts boxes to arena x, y (808x448 map) and heading for the camera's sentry ID.
3. `sentry_node.cpp` passes detections to `R_SORTER` (`sort/rsort.cpp`, not shown) for tracking. It advertises `SentryData` on `/wireless/sentry_send` and `/zmq/sentry_send`; the publishing code was cut from my view.
4. Omni: `robot_omni/src/robot_detector_node.cpp` runs YOLO on four camera topics, then at 30 Hz uses results newer than 0.5 s. `RobotMatch` in `RobotDetector.cpp` assigns armor plates to robots by confidence vote.
5. `location_estimation` in `RobotDetector.cpp` gets range from box height, then body x, y. The node averages same-ID robots closer than 0.5 m and publishes `GlobalMap` on `/omni_detector`.
6. Auto-aim: `robot_detection/detection_node.cpp` receives `/mvsua_cam/image_raw1`. `armor_detect/armor_detection.cpp` finds light bars by color, pairs them, and runs `solvePnP` to choose a target.
7. `gimbal_control/gimbal_control.cpp` solves pitch with air drag. `kalman_filter/kalman_filter.cpp` predicts pitch and yaw over the flight time. The node publishes `cmd_gimbal_angle` and `armor_detection_info`.
8. With no armor plate in view, `detection_node.cpp` coasts on the filter for 20 frames, then turns the gimbal toward the enemy position from `robot_zmq_pose`, if that and `eskf_pose` are available.
9. Decision: `robot_decision/blackboard.hpp` stores 11 input topics. `decision_node.cpp` runs the tree at 5 Hz in this order: wait for start, leave buff, add blood, add bullet, retreat, fight, patrol.
10. The chosen behavior calls `executor/chassis_executor.hpp`, which sends a goal on `decision_goal_pose` to an external planner. `buff_executor.hpp` publishes `self_game_buff`; `self_info_executor.hpp` publishes `self_info`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Critical-HIT-hitsz/RMUA2022/blob/dadeb194c367c83706bc1b5f5d50231ef4162277/README.md) | Module list and build rule: the sentry-post module builds alone; the other three need `robot_msgs`. Each module has its own README. |
| [`robot_msgs/msg/`](https://github.com/Critical-HIT-hitsz/RMUA2022/tree/dadeb194c367c83706bc1b5f5d50231ef4162277/robot_msgs/msg) | Shared ROS messages in `referee`, `robot`, `wireless` and `net` folders. Contents were not shown to me. |
| [`robot_detection/detection_node.cpp`](https://github.com/Critical-HIT-hitsz/RMUA2022/blob/dadeb194c367c83706bc1b5f5d50231ef4162277/robot_detection/detection_node.cpp) | Auto-aim node: topics, parameter loading, target state logic, gimbal command. |
| [`robot_detection/armor_detect/armor_detection.cpp`](https://github.com/Critical-HIT-hitsz/RMUA2022/blob/dadeb194c367c83706bc1b5f5d50231ef4162277/robot_detection/armor_detect/armor_detection.cpp) | Classical OpenCV armor plate detector: `DetectLights`, `PossibleArmors`, `SelectFinalArmor`. |
| [`robot_detection/gimbal_control/gimbal_control.cpp`](https://github.com/Critical-HIT-hitsz/RMUA2022/blob/dadeb194c367c83706bc1b5f5d50231ef4162277/robot_detection/gimbal_control/gimbal_control.cpp) | Trajectory model with drag and iterative pitch solver (`BulletModel`, `GetPitch`, `Transform`). |
| [`robot_detection/kalman_filter/kalman_filter.cpp`](https://github.com/Critical-HIT-hitsz/RMUA2022/blob/dadeb194c367c83706bc1b5f5d50231ef4162277/robot_detection/kalman_filter/kalman_filter.cpp) | Three-state filter (angle, rate, acceleration), one instance each for pitch and yaw. |
| robot_detection/launch and robot_detection/camera_param | Color thresholds, gimbal offsets, muzzle speed, and four camera calibration files. |
| [`robot_decision/decision_node.cpp`](https://github.com/Critical-HIT-hitsz/RMUA2022/blob/dadeb194c367c83706bc1b5f5d50231ef4162277/robot_decision/decision_node.cpp) | Builds the behavior tree, runs the loop, draws the debug map. |
| [`robot_decision/behavior_tree.h`](https://github.com/Critical-HIT-hitsz/RMUA2022/blob/dadeb194c367c83706bc1b5f5d50231ef4162277/robot_decision/behavior_tree.h) | `TreeNode`, `ActionNode` and `SequenceNode` base classes. |
| [`robot_decision/blackboard.hpp`](https://github.com/Critical-HIT-hitsz/RMUA2022/blob/dadeb194c367c83706bc1b5f5d50231ef4162277/robot_decision/blackboard.hpp) | Subscribers, match state, tuning parameters, and arena coordinates for buffs, barriers and patrol points. |
| [`robot_decision/behaviors/`](https://github.com/Critical-HIT-hitsz/RMUA2022/tree/dadeb194c367c83706bc1b5f5d50231ef4162277/robot_decision/behaviors) | One header per behavior. `add_bullet.hpp` holds the opening plan; `attack_enemy.hpp` and `sentry.hpp` pick firing positions. |
| [`robot_decision/executor/`](https://github.com/Critical-HIT-hitsz/RMUA2022/tree/dadeb194c367c83706bc1b5f5d50231ef4162277/robot_decision/executor) | Output side: chassis goals, buff zone flags, teammate info. `log_executor.hpp` is disabled and `map_executor.hpp` is a stub. |
| [`robot_omni/src/`](https://github.com/Critical-HIT-hitsz/RMUA2022/tree/dadeb194c367c83706bc1b5f5d50231ef4162277/robot_omni/src) | Four-camera detector node and the `RobotDetector` class. Settings are in `robot_omni/config/robot_detector.yaml`. |
| [`robot_sentry/src/sentry_beta/`](https://github.com/Critical-HIT-hitsz/RMUA2022/tree/dadeb194c367c83706bc1b5f5d50231ef4162277/robot_sentry/src/sentry_beta) | Sentry-post node, tracker (`sort`), TensorRT wrapper (`tensorrt`) and compiled model. |
| [`robot_sentry/src/tools/`](https://github.com/Critical-HIT-hitsz/RMUA2022/tree/dadeb194c367c83706bc1b5f5d50231ef4162277/robot_sentry/src/tools) | `homography.cpp` (not shown), started by `homograpy.launch`, and the two saved homography matrices. |
| [`robot_sentry/pytorch/`](https://github.com/Critical-HIT-hitsz/RMUA2022/tree/dadeb194c367c83706bc1b5f5d50231ef4162277/robot_sentry/pytorch) | Training code for the sentry-post network: ShuffleNetV2 backbone, `LightFPN`, extra heading output, ONNX export. |

## To run it on your robot

- Auto-aim: replace the files in `robot_detection/camera_param`; `robot_id` and `robot_version` in the launch file select one. Set `enemy_color` to red or blue there. The image topic is fixed in `detection_node.cpp`.
- Armor plate size: 127.5 x 60 mm is set in the `ArmorDetection` constructor in `armor_detection.cpp`. Change it for other plates or all distances will be wrong.
- Gimbal geometry: `gimbal_offset_x/y/z` in `robot_detection.launch` (0, 119.5, 153). The code divides by 1000, so they are millimeters, although the comment in `gimbal_control.h` says cm.
- Projectile: `bullet_init_v` (20 m/s) is replaced by measured muzzle speed from `gimbal_angle_info`. Drag `bullet_init_k` is set in `detection_node.cpp`: 0.001 for `robot_id` 1, 0.036 for 2.
- Omni cameras: `robot_omni/config/robot_detector.yaml` holds topics, intrinsics `In1` to `In4`, extrinsics `Ex1` to `Ex4`, and the `Heights` (pixels) to `Distances` (0.5 to 5 m) table. Remeasure all of them.
- Arena: `buff_pos_`, `barries_pos` and `patrol_pos` in `blackboard.hpp` are in meters for this field. Goal limits (x 0.3 to 7.8, y 0.3 to 4.2) are in `sentry.hpp` and `attack_enemy.hpp`. `add_bullet.hpp` has fixed waypoints.
- Sentry-post cameras: intrinsics, distortion and the 1280x1024 image size are hard-coded in `sentry_node.cpp`. The homographies are in `tools/homo_mat`. Set `color_flag` in `demo.launch`: 0 red, 2 blue.
- External nodes: supply `eskf_pose`, `gimbal_angle_info`, `robot_zmq_pose`, the referee system topics, and a planner that takes `decision_goal_pose` and answers on `decision_goal_pose_back`.

## Worth reusing

- `armor_detection.cpp/.h`: light-bar armor plate detector with PnP. Needs only OpenCV; set parameters with `LoadParam`. It does not read plate numbers. Remove the unconditional `imshow` in `DetectLights`.
- `gimbal_control.cpp/.h`: drag trajectory and pitch solver. Needs OpenCV point types and ROS logging. Carries a GPL v3 header.
- `RobotDetector.cpp/.h`: matches armor plates to robots and estimates position from box height. Needs OpenCV, Eigen and the `SimpleYolo` TensorRT library.
- `behavior_tree.h` with `blackboard.hpp`: small decision framework. Node constructors take all four executors, so remove those before reuse elsewhere.
- `calc_fight_pose` in `attack_enemy.hpp`: samples 16 points on a 1.8 m circle and picks the nearest with a clear line to the enemy. Needs `line_barriers_check`.
- `Hungarian.cpp/.h` (BSD) and `pv_kalman_filter.cpp/.h`: assignment solver and 2D position-velocity filter for tracking. The filter needs only Eigen.

## Watch out

- License: the repository is MIT, but the README limits use to RoboMaster teams and forbids commercial use, and `gimbal_control` and `kalman_filter.cpp` have GPL v3 headers.
- `chassis_executor.hpp` includes `robot_msgs/OdomMsg.h`, but the file list has only `OdomGoalMsg.msg`. Expect a build error until the message is added or renamed.
- `SequenceNode` in `behavior_tree.h` is really a selector: it stops at the first child that returns SUCCESS. A behavior returns FAILURE to pass control to the next one.
- `decision_node.cpp` starts its thread before setting `decision_thread_running_` to true. The flag has no initial value, so the loop can exit at once. Set it first.
- `robot_detection.launch` has `robot_id` and `robot_version` commented out, so it loads `camera_param_icra2.yaml` and drag 0.036. Its own `bullet_init_k` value is ignored.
- `detection_node.cpp` takes the filter time step from `std::clock()`, which is CPU time, not elapsed time. `kalman_filter.cpp` also writes `2/3` as integers, so that part of `q11` is 0.
- `sentry_node.cpp` uses `std::adopt_lock` on mutexes it never locked, which is undefined behavior. `TeamPathCallback` also reads `pos_y[2]` for the second robot, where `pos_y[1]` looks intended.
- `robot_omni` has package name `omni_detect`. `maps/around.png`, `background.png` and the `.onnx` files needed to rebuild the TensorRT models are not in the file list. `blackboard.hpp` does not subscribe to `/omni_detector`.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
