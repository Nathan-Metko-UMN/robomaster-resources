# pb2025_sentry_behavior: sentry behavior tree, PolarBear (Shenzhen MSU-BIT Univ.), 2025

<!-- source: https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior -->
<!-- section: autonomy/decision -->
<!-- about: ROS 2 Humble behavior tree for a 2025 sentry: chooses attack positions, sends Nav2 goals, and checks hits, enemies, match status and RFID; in development. -->

A ROS 2 behavior tree framework with custom plugins that makes match decisions for a RoboMaster 2025 sentry. It picks attack positions, sends navigation goals and checks referee system and vision data. The team calls it in development and for reference only.

[Repository](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior) · C++ · Polar bear (Shenzhen MSU-BIT University) · 2025 · license: Apache-2.0 · last change 2026-12-21 · **[Code tour](../code-tours/smbu-polarbear-robotics-team-pb2025-sentry-behavior.md)**

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- BehaviorTree.CPP (developed with release 4.6.2)
- BehaviorTree.ROS2
- Navigation2 (Nav2), which receives the goal poses
- Message packages `pb_rm_interfaces` and `auto_aim_interfaces`
- `vcstool2`, `rosdepc` (or standard `rosdep`) and `colcon` for setup and build

## Build and run

1. Create a workspace: `mkdir -p ~/ros_ws`, then `cd ~/ros_ws`.
2. Install the import tool: `pip install vcstool2`.
3. `git clone https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior.git src/pb2025_sentry_behavior`
4. Fetch dependencies: `vcs import --recursive src < src/pb2025_sentry_behavior/dependencies.repos`
5. Install packages: `rosdep install -r --from-paths src --ignore-src --rosdistro $ROS_DISTRO -y`. The README uses `rosdepc`, a rosdep variant for users in China; the arguments are the same.
6. Build: `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=release`
7. Start: `ros2 launch pb2025_sentry_behavior pb2025_sentry_behavior_launch.py`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/blob/main/README.md) | Setup steps and the ports of most action and condition nodes (Chinese text) |
| [`behavior_trees/`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/tree/main/behavior_trees) | Behavior tree definitions, judging by the folder name |
| [`plugins/`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/tree/main/plugins) | Behavior tree node plugins, judging by the folder name |
| [`params/`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/tree/main/params) | Parameter files, judging by the folder name |
| [`launch/`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/tree/main/launch) | Launch files; the README starts `pb2025_sentry_behavior_launch.py` |
| [`dependencies.repos`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/blob/main/dependencies.repos) | Source dependencies imported with `vcs` |
| [`src/`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/tree/main/src) | C++ sources |
| [`include/`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/tree/main/include) | C++ headers |
| [`package.xml`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior/blob/main/package.xml) | ROS 2 package manifest |

## Good to know

- The README warns that backward compatibility is not kept and that the documentation may lag behind the code.
- `CalculateAttackPose` samples points around the enemy, filters them on the global costmap and outputs the best pose. Defaults: `attack_radius` 3.0, `num_sectors` 36, `cost_threshold` 50, `robot_base_frame` "chassis", `transform_tolerance` 0.5.
- Known problem: `SendNav2Goal` cannot be halted correctly because of a BehaviorTree.ROS2 bug (issue #18), and the tree ends up shutting down.
- The workaround is `PubNav2Goal`, which publishes the goal on a topic. The tree then gets no live feedback or result from Nav2.
- `IsAttacked` succeeds when an armor plate is hit and outputs a gimbal yaw toward the likely enemy direction, with pitch fixed at 0.0. `PubTwist` publishes chassis velocity.
- `IsStatusOK` checks minimum HP, maximum barrel heat and minimum projectile allowance. `IsGameStatus` checks match stage and remaining time. `IsDetectEnemy` filters by armor ID list and maximum distance.
- `IsRfidDetected` covers the friendly fortress buff point, two supply zone types and the center buff point (University League only). These are 2025 locations, so check them against the current rules.
- For another robot, supply the same inputs: a global costmap, auto-aim target messages, and referee system status in the `pb_rm_interfaces` types. Set `robot_base_frame` to match your TF tree.
- The README does not explain the overall match strategy, the supplied trees, how to edit them, or any test results. It names no computer or sensors. License: Apache-2.0.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
