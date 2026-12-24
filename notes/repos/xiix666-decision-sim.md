# decision_sim: PyQt6 simulator for testing a ROS 2 sentry decision node (team not stated)

<!-- source: https://github.com/xiix666/decision_sim -->
<!-- section: autonomy/decision -->
<!-- about: PyQt6 GUI that sends simulated referee, camera and navigation topics to a ROS 2 sentry decision node, plots its goal points on a field map and replays rosbags. -->

Desktop GUI by GitHub user xiix666 that feeds simulated referee, camera and navigation topics to a sentry's ROS 2 decision node at 10 Hz and shows the node's goal points on a field map. It also replays rosbag2 recordings. The decision node itself is not included.

[Repository](https://github.com/xiix666/decision_sim) · Python · license: MIT · last change 2026-08-20

## What you need

- ROS 2 (distribution not stated)
- Python 3; the test bag scripts are called with `/usr/bin/python3.10`
- PyQt6 (installed by `setup_env.sh`)
- matplotlib (installed by `setup_env.sh`)
- `rm_interfaces` message package (included)
- Your own ROS 2 decision node to test

## Build and run

1. First time only: `bash setup_env.sh` installs the Python dependencies and compiles `rm_interfaces` and `sentry_simulator`.
2. After code changes: `bash build_and_run.sh` clears the old build and recompiles.
3. Start the ROS 2 decision node you want to test before the simulator.
4. Start the GUI with `bash run_simulator.sh`.
5. Set values in the three left tabs (referee data, camera data, other topics), then click the start publishing button. `game_progress` defaults to 4, which triggers the behavior tree.
6. On the map, left-click sets the sentry position and right-click adds an enemy by camera and robot type. Press Enter to apply edited fields while publishing.
7. Watch `/goal_pose` as a red dot on the map, and the other outputs in the output panel and log.
8. Optional replay: run `/usr/bin/python3.10 sentry_simulator/scripts/gen_test_bag.py`, then load `/tmp/test_sentry_bag` in the rosbag panel and play it.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xiix666/decision_sim/blob/main/README.md) | Usage guide in Chinese: setup, map controls, topic list, rosbag replay |
| [`setup_env.sh`](https://github.com/xiix666/decision_sim/blob/main/setup_env.sh) | First-time dependency install and build |
| [`build_and_run.sh`](https://github.com/xiix666/decision_sim/blob/main/build_and_run.sh) | Clean rebuild of the packages |
| [`run_simulator.sh`](https://github.com/xiix666/decision_sim/blob/main/run_simulator.sh) | Starts the GUI |
| [`rm_interfaces/msg/`](https://github.com/xiix666/decision_sim/tree/main/rm_interfaces/msg) | 18 custom message definitions, including ReceiveLLC, CameraMsg, NavMsg and StatusMsg |
| [`sentry_simulator/sentry_simulator/ros2_node.py`](https://github.com/xiix666/decision_sim/blob/main/sentry_simulator/sentry_simulator/ros2_node.py) | ROS 2 node module; start here when adapting topics |
| [`sentry_simulator/sentry_simulator/gui/`](https://github.com/xiix666/decision_sim/tree/main/sentry_simulator/sentry_simulator/gui) | Main window, map, configuration, output and rosbag panels |
| [`sentry_simulator/sentry_simulator/rosbag_player.py`](https://github.com/xiix666/decision_sim/blob/main/sentry_simulator/sentry_simulator/rosbag_player.py) | Rosbag replay module |
| [`sentry_simulator/sentry_simulator/tf_broadcaster.py`](https://github.com/xiix666/decision_sim/blob/main/sentry_simulator/sentry_simulator/tf_broadcaster.py) | TF broadcaster module |
| [`sentry_simulator/config/default.json`](https://github.com/xiix666/decision_sim/blob/main/sentry_simulator/config/default.json) | Default configuration file |
| [`sentry_simulator/scripts/`](https://github.com/xiix666/decision_sim/tree/main/sentry_simulator/scripts) | Generators for a 20 s single-target bag and a 30 s bag with 5 enemies and a moving sentry |
| [`map_uc.yaml`](https://github.com/xiix666/decision_sim/blob/main/map_uc.yaml) | Map description file, paired with `map_uc.png` |

## Good to know

- Topics sent to the decision node: `/receiveLLC_pack`, `/gimbal_camera_topic`, `/sentry/lock_enemy`, `/cmd_vel_base`, `/goal_pose_op`, `/radar/sentry/proposed_goal`, `/decision_change`, `/aim_enable_nav`, and TF `map` to `base_link`.
- Topics read back from the decision node: `/goal_pose`, `/nav_pack`, `/status_pack`, `/sentry/radar/nav_feedback`, `/enemy_invincible`, `/rm_task`.
- Another team's node must use the same topic names and `rm_interfaces` messages, or you must edit the simulator or add a bridge node.
- The README describes no physics, opponent behavior or path following. You place the sentry and enemies by hand or replay a bag, so it checks decisions, not match results.
- During bag replay, normal publishing stops to avoid conflicts. Recorded inputs are republished with original timing, so you can compare live goal points with the recorded scene.
- `stage_remain_time` counts down in real time from when publishing starts. Editing it and pressing Enter restarts the countdown from the new value.
- Configurations save and load as JSON. The last one is saved on exit to `~/.sentry_simulator/last_config.json`.
- The README does not state the ROS 2 distribution, operating system or season, and gives no test results. It says the build script compiles three packages, but the file list shows only two.
- MIT license. The repository was created and last changed on 2026-08-20.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
