# rm_behavior: sentry behavior tree decision system, Weilai (Qingdao University), 2025

<!-- source: https://github.com/QDU-VRobot/rm_behavior -->
<!-- section: autonomy/decision -->
<!-- about: ROS 2 sentry decision package from Qingdao University's 2025 season, using BehaviorTree.CPP with XML trees and C++ node examples; no build steps given. -->

A ROS 2 package that makes match decisions for the 2025 sentry of the Weilai team, Qingdao University. It runs behavior trees written in XML on BehaviorTree.CPP, with custom condition and action nodes in C++. The gimbal scan mode code was left out of this release.

[Repository](https://github.com/QDU-VRobot/rm_behavior) · C++ · WEILAI (Qingdao University) · 2025 · license: not stated · last change 2025-06-05

## What you need

- ROS 2 (distribution not stated)
- BehaviorTree.CPP, version 4 XML format (`BTCPP_format="4"`)
- `behaviortree_ros2` for nodes that call ROS 2 actions
- `nav2_msgs` (Nav2), used by the README's navigation example
- CMake with `ament_cmake_auto` style macros (`ament_auto_add_library`)

## Build and run

1. The README gives no build or launch commands. The steps below only cover adding your own node.
2. Condition node: inherit `BT::ConditionNode`, declare inputs in `providedPorts()`, and return `SUCCESS` or `FAILURE` from `tick()`.
3. Long tasks such as navigation: inherit `BT::RosActionNode<...>`, fill the goal in `setGoal()`, and handle the outcome in `onResultReceived()`.
4. Register the node in its source file with `BT_REGISTER_NODES(factory)` and `factory.registerNodeType<...>("Name")`.
5. In `CMakeLists.txt`, add `ament_auto_add_library(<name> SHARED <source>)` and `list(APPEND plugin_libs <name>)`.
6. Use the node by its registered name in a behavior tree `.xml` file, passing ports as XML attributes.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-VRobot/rm_behavior/blob/main/README.md) | Background, package layout, and code examples for custom nodes (Chinese) |
| [`rm_behavior/`](https://github.com/QDU-VRobot/rm_behavior/tree/main/rm_behavior) | Main ROS 2 package; the README describes the contents listed below |
| `rm_behavior/behavior_trees/` | XML behavior tree files, per the README |
| `rm_behavior/src/main.cpp` | Entry point that executes the tree, per the README |
| `rm_behavior/launch/` | Launch files, per the README |
| `rm_behavior/CMakeLists.txt` | Build configuration where new nodes are added, per the README |
| [`plugins/`](https://github.com/QDU-VRobot/rm_behavior/tree/main/plugins) | Top-level folder that the README does not explain |

## Good to know

- Build commands, launch file names, ROS 2 distribution, topic names and the actual match strategy are not documented. Read the source and XML files for these.
- It replaces the team's 2024 method, where embedded control firmware sent the sentry to fixed points and each logic change meant editing and reflashing code.
- The gimbal scan mode code is missing because the team considered it too messy. They said a refactored version might be added later.
- README paths disagree: the layout shows `src/nodes/` and `include/behavior_nodes/`, while the examples use `src/plugins/` and `include/rm_behavior/plugins/`. Check the real folders first.
- The README code is a template: the condition example has a placeholder where the logic goes. Section numbering jumps from 2 to 5, and the XML uses `ExampleSyncAction` and `VelocityPublisher` without showing their code.
- No license is stated, so reuse terms are unclear. Ask the authors before copying code.
- The repository was created and last changed on 2025-06-05. The README reports no test or match results.
- The README credits two other sentry decision projects as inspiration: `SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior` on GitHub and `nepenthe886/JunLin_navigation2025` on Gitee.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
