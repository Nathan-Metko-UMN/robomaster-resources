# RMul_27: ROS 2 sentry decision workspace for RMUL 2027 (team not stated)

<!-- source: https://github.com/WEN491/RMul_27_1 -->
<!-- section: autonomy/decision -->
<!-- about: ROS 2 Humble sentry decision workspace for RMUL 2027: referee and radar input, Python threat scoring with A*, a BT.CPP v4 behavior tree, tests and a log-only shadow mode. -->

A single ROS 2 Humble workspace for sentry decisions. It takes referee serial and radar station data, scores threats in Python, and feeds a behavior tree that drives auto-aim, navigation and chassis. It has pipeline tests and a log-only shadow mode; no match results are given.

[Repository](https://github.com/WEN491/RMul_27_1) · C++ · 2027 · license: not stated · last change 2026-12-22

## What you need

- ROS 2 Humble with colcon
- BehaviorTree.CPP v4 (source included in the workspace)
- Python 3
- Referee serial link, example `/dev/ttyUSB0` at 921600 baud
- Radar link with separate TX and RX serial ports, examples `/dev/ttyUSB0` and `/dev/ttyUSB1`
- STM32 that passes referee serial frames through to the onboard computer

## Build and run

1. In the workspace root, run `source /opt/ros/humble/setup.bash`. The README uses the author's path `/home/w/pd2027/RMul_27`; use your own.
2. Build with `colcon build --parallel-workers 3` (about 7 to 8 minutes for a full build), then `source install/setup.bash`.
3. Check the decision chain offline: `python3 test/test_pipeline.py` and `python3 test/test_radar.py`.
4. Start the referee link: `ros2 launch rm_referee referee.launch.py port:=/dev/ttyUSB0 baud:=921600`.
5. Start scoring: `ros2 run rm_referee tactics_node`. It publishes `/tactics/decision` at 1 Hz.
6. Start the radar link: `ros2 launch rm_referee radar.launch.py tx_port:=/dev/ttyUSB0 rx_port:=/dev/ttyUSB1`.
7. Start the tree: `ros2 run rm_behavior_tree rm_behavior_tree --ros-args -p bt_xml:=$PWD/src/rm_behavior_tree/rm_behavior_tree/config/rmul_2027_sentry_tactics.xml`.
8. To log without taking control: `python3 tools/shadow_recorder.py --out tools/shadow/run1.jsonl`, then `python3 tools/shadow_report.py tools/shadow/run1.jsonl`.

## Where things are

| Path | What is there |
|---|---|
| `src/rm_tactics/rm_tactics/threat.py` | Threat scoring and A*; all weights and thresholds are in `CFG` |
| `src/rm_tactics/docs/CONTRACT.md` | Input and output contract of the tactics module |
| `src/rm_tactics/maps/` | Field map files named `rmuc_2027_6` |
| `src/rm_referee/` | Serial and radar I/O, frame assembly and `tactics_node` |
| `src/rm_referee/rm_referee/protocol.py` | Protocol and field definitions, edited together with `msg/` |
| `src/rm_referee_interfaces/` | 12 message types, including Decision and EnemyRobots |
| `src/rm_behavior_tree/rm_behavior_tree/config/rmul_2027_sentry_tactics.xml` | Tactical decision tree and its fallback behavior |
| `src/rm_behavior_tree/rm_behavior_tree/config/rmul_2027_sentry.xml` | Earlier 12-action tree, kept |
| [`docs/`](https://github.com/WEN491/RMul_27_1/tree/main/docs) | Design documents: full-chain overview (README says read first), STM32 serial pass-through V1.1, patrol interface V1.1, operator takeover |
| [`test/`](https://github.com/WEN491/RMul_27_1/tree/main/test) | Offline tests of the decision chain, plus `itest_radar.sh`, a live ROS test using only radar for enemy data |
| [`tools/`](https://github.com/WEN491/RMul_27_1/tree/main/tools) | Shadow recorder and report, `shadow_demo.sh`, `bt_test` node tests |
| `start_all.sh, start_gazebo_debugger.sh` | Top-level start scripts; the README does not describe them |

## Good to know

- The tactics core is pure Python with no ROS dependency, so scoring can be tested without a robot.
- Edit weights only in `threat.py`, tree structure only in the tactics XML, and protocol only in `protocol.py` plus `msg/`. Weights placed in the XML would break comparison with the Python reference.
- The bundled map is named `rmuc_2027_6` while the tree files are named `rmul_2027`. The README does not explain this, so check the map against your field.
- The README examples assign `/dev/ttyUSB0` to both the referee link and radar TX. It does not say whether they share a port; set the ports for your wiring.
- A document in `docs/` covers operator takeover of the behavior tree through referee command 0x0303, including the rule limits and interface.
- The scoring formula and the source of each constant are in a design specification that the README places outside this repository, so it may be unavailable.
- A top-level folder with a Chinese name (behavior tree debugging console) is not described in the README.
- No license is stated. The README gives no robot hardware list, computer specification, dependency install steps or measured performance.
- Created and last changed on 2026-12-22, with 0 stars. The README is in Chinese, and the documents it lists appear to be too.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
