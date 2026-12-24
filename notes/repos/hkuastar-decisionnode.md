# DecisionNode: sentry decision module with a behavior tree, HKU Astar, 2026

<!-- source: https://github.com/HKUAstar/DecisionNode -->
<!-- section: autonomy/decision -->
<!-- about: HKU Astar's 2026 sentry decision package for ROS 1: a BehaviorTree.CPP strategy in editable XML, a rollback tree and a serial node for referee, radar and navigation data. -->

ROS 1 (catkin) package from HKU Astar that picks the sentry's current action and goal point with a BehaviorTree.CPP tree stored in XML. It also includes a serial node that exchanges data with the embedded controller. The README describes a complete match launch but gives no match or test results.

[Repository](https://github.com/HKUAstar/DecisionNode) · Makefile · HerKules (The University of Hong Kong) · 2026 · license: not stated · last change 2026-10-19 · **[Code tour](../code-tours/hkuastar-decisionnode.md)**

## What you need

- ROS 1 with catkin (`catkin_make`, `roslaunch`); distribution not stated
- BehaviorTree.CPP; version not stated
- Groot2 for viewing and editing the tree
- Onboard computer with a serial port, for example `/dev/ttyUSB0`
- Embedded controller linked over USART6, default 921600 bps, using the team's packet format
- Separate navigation software that accepts goal points and reports arrival

## Build and run

1. Clone the repository. It is a whole catkin workspace, so run the build from its root folder.
2. Build with `catkin_make`, then run `source devel/setup.bash`.
3. For a match, start decision and serial communication together: `roslaunch decision_node decision_with_communicator.launch`.
4. To debug strategy only, run `roslaunch decision_node strategy_decision_tmp.launch` and watch the goal points on `/clicked_point`.
5. To run only the serial link: `roslaunch decision_node mcu_communicator.launch serial_port:=/dev/ttyUSB0 baudrate:=921600`.
6. To test without a robot, run `./devel/lib/decision_node/continuous_forwarder`, publish referee and navigation data by hand, and check the decision output.
7. To change strategy, edit `strategy_tree.xml` in Groot2 or a text editor, then restart `strategy_node` with `roslaunch`. No recompile is needed.
8. To roll back, replace the contents of `strategy_tree.xml` with `backup_tree.xml` and restart the node.

## Where things are

| Path | What is there |
|---|---|
| `src/decision_node/config/strategy_tree.xml` | Current strategy: branch order, conditions and goal parameters |
| `src/decision_node/config/backup_tree.xml` | Backup strategy for quick rollback |
| `src/decision_node/src/strategy_node.cpp` | Runs the tree and registers the custom nodes |
| `src/decision_node/src/mcu_communicator.cpp` | Serial link to the embedded controller |
| `src/decision_node/src/central_occupiable.cpp` | Accumulates occupation status |
| `src/decision_node/src/chase.cpp` | Chase logic |
| `src/decision_node/src/motion_change.cpp` | Motion state logic |
| `src/decision_node/src/recover_change.cpp` | Recovery and ammo resupply logic |
| `src/decision_node/launch/` | Three launch files: match, decision only, communication only |
| `src/decision_node/CMakeLists.txt` | Build file; check it for dependencies the README does not list |

## Good to know

- Priority is set by branch order in the XML. The root refreshes the blackboard (shared data) every tick, then a `ReactiveFallback` takes the first branch that succeeds.
- Order: `INIT` before the match, `PUSH` at the start, `RESPAWN` when dead, `SUPPLY` after respawn, at low health or until resupplied, `OCCUPY` (cyclic) after arrival, `RADICAL` then `RADICAL1` with a score lead and ammo, `PUSH` if occupation is good, else `WAITFOROP`.
- Outputs: `/clicked_point` (`geometry_msgs/PointStamped`) for the goal, plus `std_msgs/UInt8` topics `motion`, `recover`, `bullet_up` and `bullet_num`. `motion` is 0 stop, 1 patrol/occupy, 2 evade, 3 push.
- The serial node publishes incoming data under `/referee/*`, `/robot/*`, `/enemy/*` and `/radar/*`. It packs `/navigation`, `/cmd_vel` and `/dstar_status` and sends them to the embedded controller at a fixed rate.
- For another robot, expect to change the goal points, the strategy thresholds and the serial packet format. The README does not document the packet layout or the threshold values.
- Navigation and embedded controller code are not described as part of this repository. It covers only the decision and serial communication layers.
- The README does not state the Ubuntu version, ROS distribution, BehaviorTree.CPP version or how to install dependencies.
- `build/` and `devel/` are committed. Catkin output usually stores paths from the original machine, so do a clean build, but keep a copy of `devel/`: the README lists no source file for the `continuous_forwarder` test program there.
- No license is stated, so ask the team before reusing the code. Created 2026-01-23, last changed 2026-10-19.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
