# tars_sentry_decision: ROS 2 behavior tree for the sentry, TARS_Go (Jilin University), 2025

<!-- source: https://github.com/TARS-Go-Nav/tars_sentry_decision -->
<!-- section: autonomy/decision -->
<!-- about: C++ behavior tree for a 2025 sentry by TARS_Go (Jilin University), for ROS 2 Humble and Nav2, with chase, resupply and chassis-align actions, a semantic map and a mock referee system UI. -->

Decision layer for an autonomous sentry, by the TARS_Go team of Jilin University for the 2025 season. A C++ behavior tree based on the roborts_decision part of RoboRTS sends goals to Nav2 and handles resupply, chasing and spinning. It includes a mock referee system UI and an example test node, not a full sentry stack.

[Repository](https://github.com/TARS-Go-Nav/tars_sentry_decision) · C++ · TARS Go (Jilin University) · 2025 · license: GPL-3.0 · last change 2025-06-14

## What you need

- ROS 2 Humble (the only environment tested)
- Nav2, reached through `chassis_executor.hpp`
- `rosdep` and `colcon` for dependencies and build
- Costmaps for chasing: `/local_costmap/costmap` and `/global_costmap/costmap` (`nav_msgs::msg::OccupancyGrid`)
- Front camera auto-aim on `/front/tracker/target` (`TrackedTarget`)
- Back camera auto-aim on `/back/targeter/target` (`Target`, a different type from the front)
- A serial node that publishes `/serial_receive` (`tars_msgs::msg::SerialReceive`) with referee system data
- Nodes that act on the outputs `/tuoluo`, `/ai_tuoluo` (both `Int8`) and `/cmd_vel_chassis` (`Twist`)

## Build and run

1. Put the packages in the `src` folder of a ROS 2 workspace and go to the workspace root.
2. Install dependencies: `rosdep install -r --from-paths src --ignore-src --rosdistro $ROS_DISTRO -y`
3. Build: `colcon build --symlink-install`
4. In each terminal, load the workspace: `source install/setup.bash`
5. Start the mock referee system UI: `ros2 run simple_rf simple_rf`. Set the match progress field to 4 to start the countdown; the other values can be edited freely.
6. Start the behavior test: `ros2 run tars_decision behavior_test_node`, then type the number of the behavior to test.
7. For your own field, set the tree parameters in `tars_decision/config/dog.yaml` and the region corner points in `tars_decision/config/rmuc_map.xml`.

## Where things are

| Path | What is there |
|---|---|
| `tars_decision/behavior_test.cpp` | Example behavior tree; start reading here |
| `tars_decision/actions/` | Action nodes: goal, wait, stop, get supply, twist (chassis align), follow (chase) |
| `tars_decision/behavior_tree/` | Core behavior tree classes: node, state, tree |
| `tars_decision/blackboard/blackboard.hpp` | Shared data: spinning and projectile parameters, target conversion to the world frame |
| `tars_decision/blackboard/semantic_map.hpp` | Semantic map code |
| `tars_decision/config/dog.yaml` | Behavior tree parameters |
| `tars_decision/config/rmuc_map.xml` | Semantic map regions, defined by corner points |
| `tars_decision/executor/chassis_executor.hpp` | Interface to Nav2 |
| `tars_decision/launch/start.launch.py` | Example launch file |
| `tars_msgs/msg/` | Serial messages: `SerialReceive.msg` from the embedded controller, `SerialSend.msg` to it |
| `auto_aim_interfaces/msg/` | Auto-aim messages, needed for the chase behavior |
| [`simple_rf/`](https://github.com/TARS-Go-Nav/tars_sentry_decision/tree/master/simple_rf) | Mock referee system UI for testing the tree |

## Good to know

- Navigation, auto-aim, serial and velocity conversion nodes are not in the file list. You must supply them and match the topic names and message types.
- The goal action resends its target continuously so the sentry does not get stuck, and judges arrival by distance to the target. The README says `chassis_executor->Update()` can be used instead if you do not resend.
- Navigation runs in a virtual chassis frame that always faces the map's forward direction, so it cannot control chassis angle. The twist action reads the real chassis frame and publishes angular velocity to align for tunnels.
- The follow action adopts the chase method of Sichuan University's Huoguo (Hotpot) team: it converts the enemy position to the world frame, then picks the best attack point from the costmaps.
- `tuoluo` switches fast spinning run by embedded control (1 on, 0 off). `ai_tuoluo` goes to the velocity conversion package: 2 = embedded spinning on, low travel speed; 1 = slower spinning from the onboard computer, medium; 0 = no spinning, fast.
- The semantic map mainly selects the spinning mode by region, for example slow spinning while moving in the central highland. The README credits a talk by South China University of Technology's South China Tiger team.
- Resupply logic checks the projectile allowance gained each minute and works out usable projectiles from the real magazine size. The get supply action cancels navigation and stops spinning until health is full.
- The README gives no match results, robot hardware or onboard computer model, and does not explain the settings in `dog.yaml`.
- License is GPL-3.0. The last change was 2025-06-14, three days after the repository was created.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
