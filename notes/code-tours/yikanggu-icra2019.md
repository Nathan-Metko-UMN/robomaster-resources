# Code tour: ICRA2019: DJI RoboRTS stack with Python demos, Kinetic Robotics, 2019

<!-- source: https://github.com/yikangGu/ICRA2019 -->
<!-- section: autonomy/ai-challenge -->
<!-- about: ROS Kinetic workspace for the 2019 ICRA AI Challenge: DJI RoboRTS navigation, armor plate detection and behavior tree, with a YDLIDAR driver and short team Python demos. -->

A ROS Kinetic workspace for Ubuntu 16.04 that runs an ICRA 2019 AI Challenge robot: serial base link, lidar localization, planning, armor plate detection and a behavior tree. Most of it is DJI RoboRTS, plus small team demos. No robot firmware is listed, and the team's simulator is only an early demo.

[Repository](https://github.com/yikangGu/ICRA2019) · Kinetic Robotics (Dongguan University of Technology and National Chung Cheng University) · 2019 · license: not stated · commit `638555f` of 2019-04-18 · [README notes](../repos/yikanggu-icra2019.md)

## How it runs

1. Start-up: `bringup_demo/launch/roborts.launch` loads `localization.yaml` and `amcl.yaml`, then starts the base node, static tf, `map_server`, `ydlidar_node`, the scan filter, localization, both planners and `global_planner_test`.
2. Base link: `roborts_base_node.cpp` opens `serial_port` through `roborts_sdk::Handle`, creates `Chassis` and `Gimbal`, then loops `handle->Spin()` and `ros::spinOnce()` with a 1 ms sleep. It exits if the handle fails to initialize.
3. Odometry: `chassis/chassis.cpp` turns `cmd_chassis_info` from the embedded controller into the `odom` topic and the `odom` to `base_link` tf. It also publishes `uwb` poses.
4. Lidar: `ydlidar/src/ydlidar_node.cpp` publishes `scan`. `scan_filter.launch` runs a `LaserScanRangeFilter` with a lower threshold of 0.20 m.
5. Localization: `localization_node.cpp` calls the `static_map` service, waits for one scan, runs `Amcl::Update` on each scan and broadcasts the `map` to `odom` tf.
6. Global plan: `global_planner_node.cpp` serves `global_planner_node_action`. `PlanThread` replans at the configured frequency on the global costmap and returns each path as action feedback.
7. Local plan: `local_planner_node.cpp` serves `/local_planner_node_action`, calls `ComputeVelocityCommands` and publishes `cmd_vel_acc`. `chassis.cpp` converts it to mm/s and 0.1 degree/s and sends it over serial.
8. Vision, started separately by `detection.launch`: `camera_node.cpp` publishes `image_raw` per camera. `armor_detection_node.cpp` waits for an action goal with `command` 1, then runs `DetectArmor` in a thread.
9. Aiming: `gimbal_control.cpp` turns the 3D target into pitch and yaw with an air-drag trajectory model. The detection node publishes `cmd_gimbal_angle`, and `gimbal/gimbal.cpp` sends it to the gimbal.
10. Decision, not started by `roborts.launch`: `behavior_tree.h` ticks the root node. `blackboard.h` holds enemy and goal poses. `chassis_executor.cpp` sends goals to the global planner and passes its path to the local planner.

## Read in this order

| File | What is there |
|---|---|
| [`Docs/`](https://github.com/yikangGu/ICRA2019/tree/638555fce3dbd62335ca518ab1cdccb736557b37/Docs) | Beginner ROS and RoboRTS notes in Chinese (`README.md`), with a small `topic_demo` package under `src/` |
| [`Ros/src/bringup_demo/`](https://github.com/yikangGu/ICRA2019/tree/638555fce3dbd62335ca518ab1cdccb736557b37/Ros/src/bringup_demo) | Team launch files and config copies. `launch/roborts.launch` starts the robot; `launch/mapping_stage.launch` maps in the Stage simulator |
| Ros/src/nav_demo/, base_demo/, detection_demo/, shoot_demo/ | Short team demos, source not shown here. The README runs `nav_demo/src/nav_test.py` after `roborts_stage.launch` and types an x, y goal |
| [`Ros/src/map_demo/`](https://github.com/yikangGu/ICRA2019/tree/638555fce3dbd62335ca518ab1cdccb736557b37/Ros/src/map_demo) | Early demo of a planned ICRA 2019 simulator, marked in development in the README |
| [`Ros/src/RoboRTS/roborts_bringup/`](https://github.com/yikangGu/ICRA2019/tree/638555fce3dbd62335ca518ab1cdccb736557b37/Ros/src/RoboRTS/roborts_bringup) | RoboRTS launch files, maps, RViz setups, Stage worlds, and udev and upstart scripts |
| [`Ros/src/RoboRTS/roborts_base/`](https://github.com/yikangGu/ICRA2019/tree/638555fce3dbd62335ca518ab1cdccb736557b37/Ros/src/RoboRTS/roborts_base) | Serial bridge to the embedded controller: `chassis/`, `gimbal/` and the protocol code in `roborts_sdk/` |
| [`Ros/src/RoboRTS/roborts_msgs/`](https://github.com/yikangGu/ICRA2019/tree/638555fce3dbd62335ca518ab1cdccb736557b37/Ros/src/RoboRTS/roborts_msgs) | Custom actions, messages and services, such as `GimbalAngle`, `TwistAccel`, `ShootCmd` and `FricWhl` |
| Ros/src/RoboRTS/roborts_common/ and roborts_tracking/ | Shared algorithm factory, file reading, node states and error codes; and a KCF tracker with mouse target selection |
| [`Ros/src/RoboRTS/roborts_localization/`](https://github.com/yikangGu/ICRA2019/tree/638555fce3dbd62335ca518ab1cdccb736557b37/Ros/src/RoboRTS/roborts_localization) | `localization_node.cpp` and the AMCL particle filter in `amcl/` |
| [`Ros/src/RoboRTS/roborts_costmap/`](https://github.com/yikangGu/ICRA2019/tree/638555fce3dbd62335ca518ab1cdccb736557b37/Ros/src/RoboRTS/roborts_costmap) | Costmap library, with separate `.prototxt` settings for the global planner, local planner and decision |
| [`Ros/src/RoboRTS/roborts_planning/`](https://github.com/yikangGu/ICRA2019/tree/638555fce3dbd62335ca518ab1cdccb736557b37/Ros/src/RoboRTS/roborts_planning) | `global_planner/` with A*, and `local_planner/` with timed elastic band (TEB) |
| [`Ros/src/RoboRTS/roborts_camera/`](https://github.com/yikangGu/ICRA2019/tree/638555fce3dbd62335ca518ab1cdccb736557b37/Ros/src/RoboRTS/roborts_camera) | Camera node with a UVC driver. Calibration goes in `config/camera_param.prototxt` |
| [`Ros/src/RoboRTS/roborts_detection/armor_detection/`](https://github.com/yikangGu/ICRA2019/tree/638555fce3dbd62335ca518ab1cdccb736557b37/Ros/src/RoboRTS/roborts_detection/armor_detection) | Detection action server, the `constraint_set/` detector and `gimbal_control.cpp` for aiming |
| [`Ros/src/RoboRTS/roborts_decision/`](https://github.com/yikangGu/ICRA2019/tree/638555fce3dbd62335ca518ab1cdccb736557b37/Ros/src/RoboRTS/roborts_decision) | Behavior tree classes, `Blackboard`, chassis and gimbal executors, and `example_behavior/` |
| [`Ros/src/ydlidar/`](https://github.com/yikangGu/ICRA2019/tree/638555fce3dbd62335ca518ab1cdccb736557b37/Ros/src/ydlidar) | YDLIDAR ROS driver 1.3.1 with its SDK |
| Technical Proposal/ and Technical Report/ | Team documents. The index describes a 19-page English proposal |

## To run it on your robot

- Serial link: set `serial_port` in `roborts_base/config/roborts_base_parameter.yaml` (default `/dev/serial_sdk`). Your embedded controller must speak the `roborts_sdk` protocol, or you must rewrite `chassis.cpp` and `gimbal.cpp`.
- Lidar: the robot launch files set port `/dev/ydlidar`, 230400 baud, frame `base_laser_link` and ranges. `range_min` differs: 0.30 m in `bringup_demo/launch/roborts.launch`, 0.08 m or 0.20 m in the mapping files.
- Frames and mounting: edit `static_tf.launch` for sensor positions (not shown). `gimbal.cpp` hard-codes the gimbal 0.15 m above `base_link`. `blackboard.h` hard-codes the frames `map` and `base_link`.
- Camera: replace path, resolution, exposure, camera matrix and distortion in `roborts_camera/config/camera_param.prototxt`. `camera_node.h` includes only the UVC driver.
- Aiming: set camera-to-gimbal offsets (cm), angle offsets (degrees) and drag constant `init_k` (never 0: the model divides by it) in `armor_detection/config/armor_detection.prototxt`. Change the fixed 15 m/s in `gimbal_control.cpp` by hand.
- Robot shape and motion: check the footprint and map settings in `roborts_costmap/config/` and the TEB settings in `timed_elastic_band/config/`. Their values are not shown here.
- Map and start pose: `map` defaults to `icra2019` in the launch file. `localization_config.h` starts at x 1 m, y 1 m, angle 0. Parameters in `localization.yaml` can override these.
- Scan topic: the RoboRTS `localization_config.h` defaults to `scan`, but the copy in `bringup_demo/config/` uses `scan_filtered`. Check `localization.yaml` to see which one your build uses.

## Worth reusing

- `behavior_tree/behavior_node.h` and `behavior_tree.h`: selector, sequence, parallel and precondition nodes. Needs `blackboard.h` and ROS. Include in one .cpp only: `Reevaluation` is defined without `inline`.
- `gimbal_control.cpp`: `BulletModel` and `GetPitch` solve pitch with air drag in at most 20 iterations. The .cpp uses OpenCV points and C math; check `gimbal_control.h`, which is not shown here.
- `chassis_executor.cpp`: one interface for goal, speed and speed-with-acceleration commands. Needs actionlib and the RoboRTS planner actions.
- `robot_footprint_model.h`: point, circle, two-circle, line and polygon footprints with obstacle distances. Needs Eigen, Boost, `data_base.h`, `obstacle.h` and `distance_calculation.h`.
- `roborts_localization/`: AMCL as a separate node that uses tf, `static_map` and a laser scan. Needs the RoboRTS build files and glog.

## Watch out

- Possible unit mismatch: `gimbal_control.cpp` divides target coordinates by 100, but `armor_detection_node.cpp` sends the same raw values as `enemy_pos`, and `blackboard.h` transforms them to `map` with no scaling.
- False detection at start: `ExecuteLoop` sets `undetected_count_` to the full delay before the first frame, and `ActionCB` reports `detected = true` whenever that count is not 0.
- Fixed aiming numbers: `Transform` always uses 15 m/s, and the `init_v` setting is stored but not used in `gimbal_control.cpp`. The detection node also multiplies yaw by 0.7 with no explanation.
- Stopping detection: after a pause, `StopThread` can hang because it joins a thread still waiting on `condition_var_`. In `armor_detection_client.cpp`, command 2 also cancels the goal, and command 3 only cancels it, so the thread keeps running.
- No safety limits in the ROS bridge: `chassis.cpp` and `gimbal.cpp` pass commands on with no clamp or command timeout. Friction wheel values 1200 (on) and 1000 (off) and `shoot_freq` 1500 are hard-coded without units.
- Unconnected parts: `gimbal_executor.cpp` publishes `cmd_gimbal_rate`, but `gimbal.cpp` does not subscribe to it, so its `Cancel` does nothing there. `enable_uwb` is read, but `localization_node.cpp` never subscribes to UWB.
- Uninitialized values: `amcl_config.h` writes the `first_map_only` parameter into `use_map_topic`, so `first_map_only` is never set. `new_goal_` in `blackboard.h` has no starting value.
- License: the repository states none. Most RoboRTS files shown have GPL version 3 or later headers, some have no header, and some costmap and local planner files add BSD notices. Check each file before reuse.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
