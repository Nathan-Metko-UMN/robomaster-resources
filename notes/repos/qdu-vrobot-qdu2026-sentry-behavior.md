# qdu2026_sentry_behavior: ROS 2 sentry behavior tree, VRobot (Qingdao University), 2026

<!-- source: https://github.com/QDU-VRobot/qdu2026_sentry_behavior -->
<!-- section: autonomy/decision -->
<!-- about: ROS 2 Humble behavior tree workspace for the 2026 sentry of VRobot (Qingdao University), with 31 custom nodes, RMUC and RMUL trees and a referee simulator. -->

ROS 2 workspace that makes match decisions for the 2026 sentry of VRobot, Qingdao University. A behavior tree reads referee system and auto-aim data and outputs navigation goals, gimbal angles, chassis speed and spinning commands. Still in development.

[Repository](https://github.com/QDU-VRobot/qdu2026_sentry_behavior) · C++ · WEILAI (Qingdao University) · 2026 · license: Apache-2.0 · last change 2026-09-07

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- BehaviorTree.CPP 4.9.0
- BehaviorTree.ROS2, humble branch (SMBU PolarBear repository)
- auto_aim_interfaces (pulled through dependencies.repos)
- vcstool2, rosdep and colcon
- Groot2 for live tree monitoring
- Full field simulation only: Gazebo, pb2025_robot_description and a Nav2 bringup such as pb2025_nav_bringup

## Build and run

1. Create a workspace with `mkdir -p qdu2026_ws/src`, then clone the repository to `qdu2026_ws/src/qdu2026_sentry_behavior`. The README also allows using the repository root as the workspace root.
2. Get third-party code: `pip install vcstool2`, then `vcs import --recursive src < dependencies.repos`. Run it where `dependencies.repos` is, or give its path; after the nested clone it is not in `qdu2026_ws`.
3. Install system packages: `rosdep install -r --from-paths src --ignore-src --rosdistro $ROS_DISTRO -y`
4. Build: `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=release`, then `source install/setup.bash`
5. Start the referee simulator: `ros2 run referee_simulation referee_simulation_node --ros-args -r __ns:=/red_standard_robot1`
6. Start the tree server and client (default tree `rmuc_2026`): `ros2 launch qdu2026_sentry_behavior qdu2026_sentry_behavior_multi.launch.py namespace:=red_standard_robot1`
7. Test the low-HP retreat branch: `ros2 topic pub /red_standard_robot1/referee_simulation/set_hp std_msgs/msg/Int32 "{data: 90}" --once`
8. Watch the running tree in Groot2 on port 1667 (server parameter `groot2_port`).

## Where things are

| Path | What is there |
|---|---|
| `src/qdu2026_sentry_behavior/README.md` | Detailed description of the custom nodes |
| `src/qdu2026_sentry_behavior` | Main package: tree server and client, 31 custom plugin nodes, tree XML files (rmuc_2026.xml, rmul_2025.xml, rm_behavior.xml, models.xml for the Groot palette) |
| `src/referee_interfaces` | Referee system message definitions, derived from SMBU pb_rm_interfaces |
| `src/referee_simulation` | Referee system simulator with mock odometry and a mock navigate_through_poses, for testing trees offline |
| `src/qdu2026_gazebo_simulator` | Gazebo field and robot simulation, including robot models from earlier seasons |
| [`dependencies.repos`](https://github.com/QDU-VRobot/qdu2026_sentry_behavior/blob/main/dependencies.repos) | Third-party source list for vcs import |
| [`scripts/`](https://github.com/QDU-VRobot/qdu2026_sentry_behavior/tree/main/scripts) | Optional development helpers: start.sh, run_with_log.sh, diagnose_topics.sh, fake_nav2_server.py |
| `docs/dev/` | Archived troubleshooting and fix records; the team calls them rough and for internal reference |

## Good to know

- The server is a BehaviorTree.ROS2 TreeExecutionServer. It copies `/referee/*` topics to global blackboard entries named `@referee_*`, ticks the tree at 5 Hz and loads nodes as plugin shared libraries.
- Custom nodes: 14 actions (for example PubNav2Goal, CalculateAttackPose, PublishSpinSpeed), 14 conditions (IsHpLow, IsRfidDetected, IsOutpostDestroyed), 1 control (RecoveryNode) and 2 decorators (RateController, TickAfterTimeout).
- The default RMUC 2026 tree goes back to resupply and changes to a supply pose when HP or ammo is low, and otherwise runs an outpost attack loop. The RMUL tree is from the 2025 season.
- The client starts a tree by name through the `target_tree` parameter. One robot can run several trees in parallel with the multi launch file.
- Field coordinates and tactical parameters are hard-coded in the trees. Another team must replace them for its own map frame, robot and strategy.
- Full field simulation needs `pb2025_robot_description` and a Nav2 bringup, which are not in this repository. The README calls them team-internal dependencies. The referee simulator and mocks allow offline tree tests without them.
- The code may change without backward compatibility, and the documentation may be behind the code. The README gives no match results or measured performance.
- The README does not explain how to deploy on a real sentry: no onboard computer model, embedded controller link or navigation setup is given.
- The main code is Apache-2.0. `src/referee_interfaces` is MIT with its own LICENSE file, and the imported dependencies keep their own licenses.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
