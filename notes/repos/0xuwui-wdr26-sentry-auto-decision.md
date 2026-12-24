# WDR 2026 sentry auto decision: ROS 2 behavior tree workspace (Hefei Univ. of Technology)

<!-- source: https://github.com/0xUwUi/wdr26_sentry_auto_decision -->
<!-- section: autonomy/decision -->
<!-- about: ROS 2 Humble workspace from team WDR that chooses 2026 sentry tasks with a behavior tree, sends Nav2 goals, and selects attack points from a YAML zone matrix. -->

ROS 2 workspace that picks tasks for team WDR's 2026 sentry with a BehaviorTree.CPP tree, sends goals to Nav2, and publishes navigation and action modes to the auto-aim side. It extends SCURM_SentryNavigation and covers decision making only, with debug tools.

[Repository](https://github.com/0xUwUi/wdr26_sentry_auto_decision) · C++ · Wandering (Hefei University of Technology, Xuancheng) · 2026 · license: not stated · last change 2026-08-09

## What you need

- ROS 2 Humble (recommended by the README)
- BehaviorTree.CPP (version not stated)
- Nav2 with a running `NavigateToPose` action server
- RViz for the waypoint editor and target display
- A semantic map file for zone queries
- An upstream source of `/target` messages (`NavSend.msg`), or the included debug GUI
- Groot2 (optional, for behavior tree debugging)

## Build and run

1. Edit `rm_decision_cpp/config/node_params.yaml`: replace the absolute paths to the behavior tree XML, waypoint YAML and semantic map files with paths on your machine.
2. Load ROS 2: `source /opt/ros/humble/setup.bash`
3. Build from the workspace: `colcon build --symlink-install`, then `source install/setup.bash`
4. Start decision, bridge and zone query together: `ros2 launch rm_decision_cpp run.launch.py`
5. To test offline without a match server, publish fake `/target` data at a fixed rate: `ros2 launch nav_send_debug_gui nav_send_debug_gui.launch.py`
6. Show auto-aim target positions in RViz: `ros2 launch target_visualizer target_visualizer.launch.py`
7. Check input and output: `ros2 topic echo /target` and `ros2 topic echo /cmd_wdr`
8. Zone query alone: `ros2 launch zone_query_service zone_query.launch.py`. Get the robot's zone: `ros2 service call /query_robot_zone zone_query_service/srv/GetRobotZone`

## Where things are

| Path | What is there |
|---|---|
| `rm_decision_cpp/behavior_tree/Main_Tree.xml` | Main decision tree: inputs, task choice and task execution |
| `rm_decision_cpp/behavior_tree/NavMode_Tree.xml` | Tree that publishes navigation mode, action mode and WDR status |
| `rm_decision_cpp/config/node_params.yaml` | Tree files, tick period, service names, thresholds, file paths and `groot_port` |
| `rm_decision_cpp/config/nav_points.yaml` | Ordinary navigation goal points |
| `rm_decision_cpp/config/attack_zone_matrix.yaml` | Matrix that maps target zones to attack points |
| `rm_decision_cpp/config/attack_waypoints.yaml` | Table of attack points |
| `rm_decision_cpp/src/behaviors/lookup_attack_pose.cpp` | Attack point lookup used by the current strategy |
| [`rm_bridge/`](https://github.com/0xUwUi/wdr26_sentry_auto_decision/tree/main/rm_bridge) | Combines `cmd_vel`, `/Nav_mode`, `/Action_mode` and `/NavUl_state` into `/cmd_wdr` |
| [`zone_query_service/`](https://github.com/0xUwUi/wdr26_sentry_auto_decision/tree/main/zone_query_service) | Services `/query_zone` (any point) and `/query_robot_zone` (robot position), based on a semantic map |
| [`wdr_msgs/`](https://github.com/0xUwUi/wdr26_sentry_auto_decision/tree/main/wdr_msgs) | Interfaces `NavSend.msg`, `NavUl.msg` and `SetNavMode.srv` |
| [`nav_points_rviz_plugins/`](https://github.com/0xUwUi/wdr26_sentry_auto_decision/tree/main/nav_points_rviz_plugins) | RViz plugins to edit and display navigation points |
| [`nav_send_debug_gui/`](https://github.com/0xUwUi/wdr26_sentry_auto_decision/tree/main/nav_send_debug_gui) | GUI that publishes `NavSend` on `/target` for offline tests |

## Good to know

- Task switching uses HP, ammo, match stage, fortress and base state, outpost state, and how long the target has been lost.
- Attack points are data driven: the zone service finds the semantic zones, then the YAML matrix selects a point. For another field or strategy, start with the two attack YAML files, `nav_points.yaml` and the semantic map.
- `rm_decision_cpp/src/behaviors/attack.cpp` is leftover code that does not work, and the current strategy does not use it. Do not build on it or on the `Attack` tree node.
- The node fails to start or does not load its configuration until the absolute paths in `node_params.yaml` are corrected.
- The top-level list shows no localization, mapping or Nav2 setup package. The README does not say how to provide these; the base project PolarisXQ/SCURM_SentryNavigation is the place to look.
- To use this on your own sentry, your software must publish `NavSend` on `/target` and read `/cmd_wdr`. Otherwise, adapt `rm_bridge` and the messages in `wdr_msgs`.
- READMEs inside the packages may still describe older seasons. The root README says it takes precedence.
- No license is stated, so reuse terms are unclear. Ask the authors, and check the license of the base project too.
- The README gives no match results, test data, computer model or dependency install steps. The repository was created and last changed on 2026-08-09.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
