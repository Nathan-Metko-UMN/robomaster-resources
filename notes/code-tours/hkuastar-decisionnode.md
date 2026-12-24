# Code tour: DecisionNode: sentry behavior tree and serial link, HKU Astar, season 2026

<!-- source: https://github.com/HKUAstar/DecisionNode -->
<!-- section: autonomy/decision -->
<!-- about: ROS 1 sentry decision package from HKU Astar: an XML behavior tree picks goals and robot flags, and a serial node links to the embedded controller. -->

ROS 1 (Noetic) package that picks the sentry's goal point and its motion, recovery and ammo flags with a BehaviorTree.CPP v3 tree, plus a serial node to the embedded controller. It runs on the onboard computer (a NUC in the comments). The main path is written; the vision and timer nodes are empty stubs.

[Repository](https://github.com/HKUAstar/DecisionNode) · HerKules (The University of Hong Kong) · 2026 · license: not stated · commit `89cbc11` of 2026-10-19 · [README notes](../repos/hkuastar-decisionnode.md)

## How it runs

1. `launch/decision_with_communicator.launch` includes `mcu_communicator.launch` (serial) and `strategy_decision_tmp.launch` (decision). The second loads goal points into `/goals/...` and thresholds into the private parameters of `strategy_node`.
2. `src/mcu_communicator.cpp` opens `/dev/ttyUSB0` at 921600 baud, 8N1. If the port is missing, the node stays up and keeps retrying. `receiveThread` handles incoming data.
3. `include/decision_node/mcu_comm.hpp` defines the incoming 82-byte `MCUDataFrame`: 9-byte header, 69-byte `HKGameData`, CRC16, trailer `K` `H`. Comments give a 10 Hz rate.
4. `src/mcu_communicator.cpp` publishes the fields on `/referee/*`, `/robot/*`, `/enemy/*`, `/radar/*` and `/mcu/*`. It estimates both scores itself: start at 200, minus 1 per second for the side whose opponent holds the point.
5. `src/strategy_node.cpp` keeps the latest values in `RefereeState` and `NavigationState`, fills the blackboard with defaults, reads the XML file named by `bt_xml` and builds the tree with `createTreeFromText`.
6. The main loop in `src/strategy_node.cpp` calls `ros::spinOnce()` and `tree.tickRoot()` at `tick_hz` (20 Hz). `UpdateRefereeBB`, `UpdateNavigationBB` and `UpdateDerivedFlags` refresh the blackboard, including damage over the last 2 s.
7. `config/strategy_tree.xml` picks the first matching branch. README order: `INIT`, `PUSH`, `RESPAWN`, `SUPPLY`, `OCCUPY`, `RADICAL` then `RADICAL1`, `PUSH`, and `WAITFOROP` as fallback.
8. Action nodes publish results: goal on `/clicked_point` (`src/strategy_node.cpp`, `src/chase.cpp`), `motion` (`src/motion_change.cpp`), `recover`, `bullet_up` and `bullet_num` (`src/recover_change.cpp`).
9. Navigation, which is not in this repository, answers with `/cmd_vel` and `/dstar_status`. `src/mcu_communicator.cpp` packs them into a 21-byte `NavigationCommandFrame` (mm/s, 0.01 rad/s, arrived flag) and sends it at 50 Hz.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/HKUAstar/DecisionNode/blob/89cbc11ad841bcbd83777b98d611cfb41d364865/README.md) | Chinese overview: tree layout, priority table, data flow, build and launch commands |
| [`src/decision_node/launch/decision_with_communicator.launch`](https://github.com/HKUAstar/DecisionNode/blob/89cbc11ad841bcbd83777b98d611cfb41d364865/src/decision_node/launch/decision_with_communicator.launch) | Match launch: serial node plus decision node; also sets the `RADICAL` goal points |
| [`src/decision_node/launch/strategy_decision_tmp.launch`](https://github.com/HKUAstar/DecisionNode/blob/89cbc11ad841bcbd83777b98d611cfb41d364865/src/decision_node/launch/strategy_decision_tmp.launch) | Decision only: all thresholds, goal coordinates, tree path and goal topic |
| [`src/decision_node/config/strategy_tree.xml`](https://github.com/HKUAstar/DecisionNode/blob/89cbc11ad841bcbd83777b98d611cfb41d364865/src/decision_node/config/strategy_tree.xml) | Active strategy; branch order is priority (contents not in the source reviewed) |
| [`src/decision_node/config/backup_tree.xml`](https://github.com/HKUAstar/DecisionNode/blob/89cbc11ad841bcbd83777b98d611cfb41d364865/src/decision_node/config/backup_tree.xml) | Backup strategy for rollback (contents not in the source reviewed) |
| [`src/decision_node/src/strategy_node.cpp`](https://github.com/HKUAstar/DecisionNode/blob/89cbc11ad841bcbd83777b98d611cfb41d364865/src/decision_node/src/strategy_node.cpp) | Main decision program: shared state, blackboard updates, conditions, node registration, tick loop |
| [`src/decision_node/src/motion_change.cpp`](https://github.com/HKUAstar/DecisionNode/blob/89cbc11ad841bcbd83777b98d611cfb41d364865/src/decision_node/src/motion_change.cpp) | `CheckArrived`, `CheckAttacked`, `SetMotionFlag` with a 5 s cooldown, `PublishMotion` |
| [`src/decision_node/src/recover_change.cpp`](https://github.com/HKUAstar/DecisionNode/blob/89cbc11ad841bcbd83777b98d611cfb41d364865/src/decision_node/src/recover_change.cpp) | Health and ammo checks, `SetBulletNum` (`DELTA` or `FIXED` mode), publishers for recovery and ammo |
| [`src/decision_node/src/central_occupiable.cpp`](https://github.com/HKUAstar/DecisionNode/blob/89cbc11ad841bcbd83777b98d611cfb41d364865/src/decision_node/src/central_occupiable.cpp) | Occupation counter, one-shot trigger, `IsOccupyStatusFavorable` |
| [`src/decision_node/src/chase.cpp`](https://github.com/HKUAstar/DecisionNode/blob/89cbc11ad841bcbd83777b98d611cfb41d364865/src/decision_node/src/chase.cpp) | `InitChase`, `UpdateChaseTarget`, `PublishChaseGoal`, `ResetChase`: follow the enemy suggested by the radar station |
| [`src/decision_node/include/decision_node/mcu_comm.hpp`](https://github.com/HKUAstar/DecisionNode/blob/89cbc11ad841bcbd83777b98d611cfb41d364865/src/decision_node/include/decision_node/mcu_comm.hpp) | Serial frame structs, size asserts, CRC8 and CRC16 tables and functions |
| [`src/decision_node/src/mcu_communicator.cpp`](https://github.com/HKUAstar/DecisionNode/blob/89cbc11ad841bcbd83777b98d611cfb41d364865/src/decision_node/src/mcu_communicator.cpp) | Serial node: receive thread, topic publishers, score estimate, 50 Hz navigation frame |
| [`src/decision_node/launch/mcu_communicator.launch`](https://github.com/HKUAstar/DecisionNode/blob/89cbc11ad841bcbd83777b98d611cfb41d364865/src/decision_node/launch/mcu_communicator.launch) | Serial node only: port, baud rate, send frequency |
| [`src/decision_node/src/test.cpp`](https://github.com/HKUAstar/DecisionNode/blob/89cbc11ad841bcbd83777b98d611cfb41d364865/src/decision_node/src/test.cpp) | `continuous_forwarder`: type fake referee and arrival data by hand to test without a robot |
| [`src/decision_node/src/command_test.cpp`](https://github.com/HKUAstar/DecisionNode/blob/89cbc11ad841bcbd83777b98d611cfb41d364865/src/decision_node/src/command_test.cpp) | Interactive menu that publishes `cmd_vel`, `/dstar_status`, `motion` and the recovery and ammo topics |
| [`devel/`](https://github.com/HKUAstar/DecisionNode/tree/89cbc11ad841bcbd83777b98d611cfb41d364865/devel) | Committed build output from the team's own computer; not source |

## To run it on your robot

- Goal coordinates: set supply, wait, retreat, radical and the four occupy points for your own map in `launch/strategy_decision_tmp.launch`. Chase goals use frame `map`, set in `src/chase.cpp`.
- `RADICAL` points: also change `radical_x`, `radical_y`, `radical1_x` and `radical1_y` in `launch/decision_with_communicator.launch`, because its values override the ones in `strategy_decision_tmp.launch`.
- Thresholds in `launch/strategy_decision_tmp.launch`: `danger_hp` 200, `max_hp` 380, `sufficient_bullet` 150, `max_bullet` 750, `fixed_supply` 50, harm on/off 50/10 HP in 2 s. Match them to your robot and rules.
- Serial link: `serial_port` (`/dev/ttyUSB0`), `baudrate` (921600) and `nav_frequency` (50 Hz) in `launch/mcu_communicator.launch`.
- Frame layout: your embedded controller must send and accept the exact packed structs in `include/decision_node/mcu_comm.hpp`, or you edit `HKGameData` and `NavigationCommandData` on both sides.
- Navigation interface: your planner must accept a `PointStamped` goal on `/clicked_point` (arg `goal_topic`) and publish `/cmd_vel` and the `Bool` `/dstar_status`. Topic names are fixed in `src/mcu_communicator.cpp`.
- Dependencies: `behaviortree_cpp_v3`, `serial`, `tf2`, `tf2_ros`, `tf2_geometry_msgs`, `nav_msgs` on ROS Noetic. Delete the committed `devel/` and rebuild; its files point to `/home/sentry/AstarTraining`.
- Simulation or bag replay: `launch/strategy_decision_tmp.launch` sets `use_sim_time` to false, so change it if you need simulated time.

## Worth reusing

- `include/decision_node/mcu_comm.hpp`: packed frames with `static_assert` size checks plus table-based CRC8 and CRC16. Needs only the C++ standard library.
- `src/mcu_communicator.cpp`: serial bridge that survives a missing port at start-up. Needs ROS 1, the `serial` package and `mcu_comm.hpp`.
- `UpdateDerivedFlags` and `IntenseHarm` in `src/strategy_node.cpp`: damage over a 2 s window with separate on and off thresholds. Need ROS time and BehaviorTree.CPP v3.
- `SetMotionFlag` in `src/motion_change.cpp`: 5 s cooldown between motion states 0, 1 and 2 to stop rapid switching. Needs ROS time and the blackboard.
- `src/chase.cpp`: complete set of nodes to follow a moving enemy position. Needs the `ref.enemy_*` and `ref.suggested_target` blackboard entries.
- `src/test.cpp`: small console tool to fake referee data. Needs only `roscpp` and `std_msgs`.

## Watch out

- `decision_with_communicator.launch` sets both `RADICAL` points to (5.0, 5.0), replacing the measured-looking values in `strategy_decision_tmp.launch`. Occupy points 2 and 3 are (3, 3) and (4, 4), which look like placeholders.
- `mcu_communicator` does not subscribe to `motion`, `recover`, `bullet_up` or `bullet_num`, and its outgoing frame has no field for them. With this code alone those decisions do not reach the embedded controller.
- No timeout on `/cmd_vel`: the 50 Hz timer in `src/mcu_communicator.cpp` keeps sending the last velocity if navigation stops. Add a watchdog before driving a real robot.
- `bullet_num` is sent as `UInt8`, but `DELTA` mode in `src/recover_change.cpp` can give up to `expected_bullet` (default 999). Values above 255 wrap around.
- `continuous_forwarder` says game progress 1 means in progress, but `IsGameStarted` needs 4. Enter `1 4`, then `send`. `command_test.launch` has no closing `</launch>` tag in the source shown.
- `AccumulateCentralOccupiable` never reads its `threshold` port. It uses the private parameter `central_threshold` (default 20), which the launch files do not set, so changing `occupy_threshold` does not affect it.
- Motion value 3 means push in the README but respawn in the comments of `src/motion_change.cpp`. Chase coordinates start at (0, 0), so a chase before any radar station data heads for the map origin.
- Not seen for this tour: both XML trees, `CMakeLists.txt`, and the middle of `strategy_node.cpp` and `mcu_communicator.cpp`. No license is stated, so ask the team before reusing code.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
