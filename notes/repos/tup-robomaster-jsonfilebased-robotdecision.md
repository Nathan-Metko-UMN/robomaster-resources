# JsonFileBased_RobotDecision: JSON-configured ROS 2 decision node, T-UP, 2023 season

<!-- source: https://github.com/tup-robomaster/JsonFileBased_RobotDecision -->
<!-- section: autonomy/decision -->
<!-- about: T-UP's ROS 2 Galactic decision node: JSON rules choose waypoints and robot modes, Nav2 drives the route, and a GUI and fake match data support offline tests. -->

ROS 2 node by T-UP (Shenyang Aerospace University) that picks a robot's next waypoint and mode from rules in JSON files and sends the route to Nav2. The README calls it a behavior tree. Marked version 1.2a; it includes a status GUI and a fake message publisher, and some fields are untested or unused.

[Repository](https://github.com/tup-robomaster/JsonFileBased_RobotDecision) · C++ · TUP (Shenyang Aerospace University) · 2023 · license: Apache-2.0 · last change 2023-09-24

## What you need

- ROS 2 Galactic
- Nav2 with the `navigate_through_poses` action
- TF2 transforms or Nav2 feedback for the robot's own position (optional source)
- Custom message package `global_interface` (listed in the README's file tree)
- JsonCpp (source listed inside the decision package)
- Sources for robot HP, robot positions, game info and serial data topics

## Build and run

1. Build steps are not given. The code is laid out as ROS 2 packages under `src/`.
2. Edit the waypoint file (`waypoints.json`): unique ID, x and y in real field coordinates, and `connect`, the list of neighboring waypoint IDs.
3. Edit the decision file (`decisions.json`): conditions (time, HP, outpost HP, mode, current waypoint; -1 skips a check), `weight`, target `decide_wayPoint`, and `decide_mode` (6 cruise, 7 twisting cruise, 8 auto-aim).
4. Put both JSON files in the `shared/JsonFile` folder and the map image in `shared/resources`. The config file refers to them by file name.
5. In the config file set file names, field size, `INIT_SELFINDEX` (0-5; 5 is the sentry) and `INIT_ISBLUE`. The README marks the team color flag as important to change before each match.
6. For offline tests, start fake data: `ros2 run fake_msg_publisher fake_msg_publisher_node`
7. Start the decision node: `ros2 run robot_decision robot_decision_node`. A launch file with parameters, `decision_node_launch.py`, is also listed.
8. Set `INIT_IFSHOWUI` to true to see waypoints, decision state and robot positions in the GUI.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/tup-robomaster/JsonFileBased_RobotDecision/blob/main/README.md) | Topics, parameters, decision flowchart and commented JSON templates (Chinese) |
| `src/robot_decision/src/robot_decision/RobotDecision.cpp` | Decision system source; README tree is marked out of date, so paths may differ |
| `src/robot_decision/src/robot_decision_node.cpp` | ROS 2 node source |
| `src/robot_decision/sample/` | Sample `decisions.json` and `waypoints.json` |
| `src/robot_decision/launch/decision_node_launch.py` | Launch file with parameters |
| `src/robot_decision/resources/RMUL.png` | Obstacle map of the University League (RMUL) field |
| `src/global_interface/msg/` | Custom messages: HP, positions, game info, serial, detections, decision |
| `src/fake_msg_publisher/` | Python node that publishes fake match data |
| [`tools/`](https://github.com/tup-robomaster/JsonFileBased_RobotDecision/tree/main/tools) | Contents not described in the README |

## Good to know

- When several decisions match, the highest weight wins. A higher-weight decision also cancels one still in progress.
- Movement is either direct to the final waypoint or, with `if_succession`, through a chain of waypoints found by depth-first search. The README says the chain partly eases Nav2 navigation problems.
- The robot faces the nearest enemy inside the seek radius (5.0 m in the example). Enemies behind obstacles are filtered out by sampling along the line every 0.1 m.
- The example config is for a 12.0 x 8.0 m RMUL field and a 420 s match. Another field needs a new map image, dimensions, waypoints and match time.
- Write two waypoint files, one per side (red and blue), because teams swap ends. The authors also advise using -1 sparingly and avoiding overlapping HP and time ranges.
- Marked untested: conditions on enemy and friendly robot waypoints, and the heading angle at a waypoint. Marked unused: waypoint type, `enemyWeights`, `Debug` and `GOAL_TIME_THR_SEC`.
- HP, robot positions, game info and serial data are received with approximate time sync, so all four topics must be published. Invalid messages or an invalid own position end that decision cycle.
- The README gives no build commands, dependency list or match results, and its file tree is marked out of date. The example config sets the robot's own index to 5, the sentry.
- Apache-2.0 license. Last change was 2023-09-24.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
