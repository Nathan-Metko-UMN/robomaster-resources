# Code tour: pb2025_sentry_behavior: sentry behavior tree on ROS 2, PolarBear (SMBU), 2025

<!-- source: https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior -->
<!-- section: autonomy/decision -->
<!-- about: ROS 2 Humble behavior tree server and node plugins that make a 2025 sentry's decisions from referee, vision and costmap data and send navigation, gimbal and chassis commands. -->

Decision layer for a sentry: a ROS 2 Humble action server that runs BehaviorTree.CPP trees on the onboard computer (Ubuntu 22.04). It reads referee, vision and costmap topics and publishes navigation, gimbal and chassis commands. The nodes are complete, but the README calls it in development.

[Repository](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior) · Polar bear (Shenzhen MSU-BIT University) · 2025 · license: Apache-2.0 · commit `d111b63` of 2025-03-26 · [README notes](../repos/smbu-polarbear-robotics-team-pb2025-sentry-behavior.md)

## How it runs

1. `launch/pb2025_sentry_behavior_launch.py` starts `pb2025_sentry_behavior_server` and `pb2025_sentry_behavior_client` with `params/sentry_behavior.yaml`, an optional namespace, and `/tf` remapped to `tf`.
2. `src/pb2025_sentry_behavior_server.cpp`: `SentryBehaviorServer` extends `BT::TreeExecutionServer`. The YAML gives it the plugin folder, the tree folder, a 5 Hz tick rate and Groot2 port 1667.
3. Same file: `subscribe<T>()` copies each message to the global blackboard. Inputs are seven `referee/*` topics, `detector/armors`, `tracker/target` and `global_costmap/costmap`. Example key: `referee_robotStatus`, read in trees as `{@referee_robotStatus}`.
4. `src/pb2025_sentry_behavior_client.cpp`: `sendGoal()` sends an `ExecuteTree` goal with `target_tree` (`rmul_2025` in the YAML). When the tree ends, `resultCallback()` restarts the 100 ms timer, so the tree is sent again.
5. `plugins/condition/*.cpp`: `IsGameStatus`, `IsStatusOK`, `IsAttacked`, `IsDetectEnemy` and `IsRfidDetected` read the blackboard and return SUCCESS or FAILURE. `IsAttacked` also outputs `gimbal_yaw` toward the armor plate that was hit.
6. `plugins/action/calculate_attack_pose.cpp`: transforms the target to the costmap frame, puts `num_sectors` points on a circle around it, drops points with unknown or high cost, and outputs the one nearest the robot, facing the enemy, as `goal`.
7. `plugins/action/pub_nav2_goal.cpp` publishes that goal as a `PoseStamped` in frame `map`. `plugins/action/send_nav2_goal.cpp` sends it as a `NavigateToPose` action instead, but the README warns of a halt bug on that route.
8. `plugins/action/pub_gimbal_absolute.cpp` and `pub_gimbal_velocity.cpp` publish `GimbalCmd`. `pub_spin_speed.cpp` publishes a `Float32` spinning speed and `pub_twist.cpp` a `Twist`; these two send zero when halted.
9. `plugins/control/recovery_node.cpp` and `plugins/decorator/*.cpp` shape the timing: `RecoveryNode` retries its first child after its second succeeds, `RateController` limits tick rate, `TickAfterTimeout` skips its child for a set time after a success.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/blob/d111b635d326775c6c19aa12500a0bbd6a27a588/README.md) | Chinese README: install steps, ports of the main nodes, and the warning about `SendNav2Goal`. |
| [`params/sentry_behavior.yaml`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/blob/d111b635d326775c6c19aa12500a0bbd6a27a588/params/sentry_behavior.yaml) | Tree to run, tick rate, plugin and tree folders, and `CalculateAttackPose` settings. |
| [`launch/pb2025_sentry_behavior_launch.py`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/blob/d111b635d326775c6c19aa12500a0bbd6a27a588/launch/pb2025_sentry_behavior_launch.py) | Starts server and client. Arguments: `namespace`, `use_sim_time`, `params_file`, `log_level`. |
| [`behavior_trees/rmul_2025.xml`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/blob/d111b635d326775c6c19aa12500a0bbd6a27a588/behavior_trees/rmul_2025.xml) | By its name, the University League tree; the YAML selects `rmul_2025`. Its contents were not available for this tour. |
| [`behavior_trees/dev_rm.xml`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/blob/d111b635d326775c6c19aa12500a0bbd6a27a588/behavior_trees/dev_rm.xml) | Second tree file, contents not available for this tour. `Project.btproj` beside it is the Groot2 project. |
| [`behavior_trees/models.xml`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/blob/d111b635d326775c6c19aa12500a0bbd6a27a588/behavior_trees/models.xml) | Node model list for the Groot2 editor, rewritten by the server when it exits. |
| [`src/pb2025_sentry_behavior_server.cpp`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/blob/d111b635d326775c6c19aa12500a0bbd6a27a588/src/pb2025_sentry_behavior_server.cpp) | Topic subscriptions, blackboard keys, tree callbacks and `main()`. |
| [`src/pb2025_sentry_behavior_client.cpp`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/blob/d111b635d326775c6c19aa12500a0bbd6a27a588/src/pb2025_sentry_behavior_client.cpp) | Sends the chosen tree and sends it again each time it finishes. |
| [`plugins/condition/`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/tree/d111b635d326775c6c19aa12500a0bbd6a27a588/plugins/condition) | Five checks: match status, robot status, hits, visible enemies, RFID zones. |
| [`plugins/action/calculate_attack_pose.cpp`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/blob/d111b635d326775c6c19aa12500a0bbd6a27a588/plugins/action/calculate_attack_pose.cpp) | Attack position search on the costmap, plus RViz markers. The largest algorithm here. |
| [`plugins/action/`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/tree/d111b635d326775c6c19aa12500a0bbd6a27a588/plugins/action) | Publishers for Nav2 goals, gimbal angle and velocity, spinning speed and chassis velocity. |
| [`plugins/control/recovery_node.cpp`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/blob/d111b635d326775c6c19aa12500a0bbd6a27a588/plugins/control/recovery_node.cpp) | Two-child retry node, `num_attempts` default 999. |
| [`plugins/decorator/`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/tree/d111b635d326775c6c19aa12500a0bbd6a27a588/plugins/decorator) | `RateController` and `TickAfterTimeout`. |
| [`include/pb2025_sentry_behavior/custom_types.hpp`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/blob/d111b635d326775c6c19aa12500a0bbd6a27a588/include/pb2025_sentry_behavior/custom_types.hpp) | Parses `x;y;yaw` or seven-value strings from tree XML into `PoseStamped`. |
| [`dependencies.repos`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/blob/d111b635d326775c6c19aa12500a0bbd6a27a588/dependencies.repos) | Extra repositories imported with `vcs import`. Its contents were not available for this tour. |

## To run it on your robot

- Topics: the input names and blackboard keys are hard-coded in the `SentryBehaviorServer` constructor in `src/pb2025_sentry_behavior_server.cpp`. Rename them there or remap them in the launch file.
- Messages: `pb_rm_interfaces` and `auto_aim_interfaces` are custom RoboMaster packages. Your referee and vision nodes must publish them, or you must edit the server, the condition nodes, `CalculateAttackPose` and the gimbal publishers.
- Field positions: goals are `x;y;yaw` (meters, radians) in the `map` frame. Check every goal in `behavior_trees/*.xml` against your own map. The tree files were not visible for this tour.
- Frames: set `robot_base_frame` (`chassis`) in `params/sentry_behavior.yaml`. `map` is hard-coded in `pub_nav2_goal.cpp` and `send_nav2_goal.cpp`, so the global costmap must use the same frame.
- Attack distance: tune `attack_radius` (2.0 m), `num_sectors` (36) and `cost_threshold` (50 on a 0 to 100 scale) in `params/sentry_behavior.yaml` for your shooter range and costmap.
- Armor plate layout: `plugins/condition/is_attacked.cpp` assumes IDs 0 to 3 run anticlockwise from the front at 0, 90, 180 and -90 degrees. Change the `switch` if yours are mounted differently.
- Match limits: defaults are `hp_min` 300, `heat_max` 350, `ammo_min` 0 in `is_status_ok.cpp` and `max_remain_time` 420 s in `is_game_status.cpp`. Set them in the tree XML for your competition and season rules.
- Command outputs: your chassis and gimbal drivers must accept `GimbalCmd`, `Float32` spinning speed and `Twist`. Output topic names are node ports, so check `topic_name` in the tree XML.

## Worth reusing

- `CalculateAttackPose`: picks a reachable firing position around a target. Needs an `OccupancyGrid`, TF, `nav2_util`, BehaviorTree.ROS2 and the `auto_aim_interfaces` `Target` message.
- `SentryBehaviorServer::subscribe<T>()`: a short template that mirrors any ROS 2 topic to the global blackboard. Needs only BehaviorTree.ROS2.
- `RecoveryNode`, `RateController` and `TickAfterTimeout`: general nodes with no RoboMaster code. They need only BehaviorTree.CPP 4.
- `custom_types.hpp`: string to `PoseStamped` conversion for tree XML. Mark the function `inline` if several source files in one library include it.
- `PubNav2Goal`: topic-based way to send Nav2 goals that avoids the action halt bug. Needs BehaviorTree.ROS2 and `geometry_msgs`.
- The server and client pair: a small template for running a tree in a loop through the `ExecuteTree` action. Needs `btcpp_ros2_interfaces`.

## Watch out

- The README says `SendNav2Goal` cannot be halted properly because of a BehaviorTree.ROS2 bug, which shuts the tree down. The substitute `PubNav2Goal` gives no feedback, so the tree cannot tell from it whether the robot arrived.
- The blackboard keeps the last message forever and no condition node checks its age. If the referee or vision link drops, the tree keeps acting on old data.
- `IsDetectEnemy` calls `std::stoi` on `armor.number` with no error handling, so a non-numeric label throws. Its distance uses only x and y; in a camera optical frame that leaves out depth. Check the message frame.
- `CalculateAttackPose` checks only the cost of the end cell, not line of sight, so a wall may block the shot. If the target is lost, the goal becomes the enemy's last position itself, not a point at `attack_radius`.
- `CalculateAttackPose` reads parameters under its node name in the tree. If you rename the node in the XML, the YAML section is ignored and code defaults apply, such as a 3.0 m radius instead of 2.0 m.
- The gimbal publishers define no halt message here, unlike `PublishSpinSpeed` and `PublishTwist`. Check that your gimbal driver stops by itself after a velocity command ends.
- `TickAfterTimeout` starts its timer when the tree is built, and each new goal builds it again, so the child is skipped for the first `timeout` seconds of every run. The tree ticks at 5 Hz, so a `RateController` `hz` above 5 has no effect.
- The YAML sets `use_sim_time: true`, but the launch file overrides it with `false` by default. If you load this YAML another way, nodes use simulation time and their clock reads zero until something publishes `/clock`.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
