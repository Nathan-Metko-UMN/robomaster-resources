# Code tour: SentryWeave: sentry decision layer for ROS 2 and Nav2, Wei Lai, season 2027

<!-- source: https://github.com/yelle233/SentryWeave -->
<!-- section: autonomy/decision -->
<!-- about: ROS 2 Jazzy sentry decision layer that fuses referee and radar data, picks goals, posture and spin rate, and sends goals to Nav2 through a safety gate. -->

ROS 2 Jazzy/Python decision layer for a sentry's onboard computer. It fuses referee, radar and localization data, picks a tactical goal, posture and spin rate, and sends goals to Nav2. The ROS nodes are working code, not stubs. Device drivers are external and the file tree has no trained weights.

[Repository](https://github.com/yelle233/SentryWeave) · WEILAI (Qingdao University) · 2027 · license: Apache-2.0 · commit `820ab07` of 2026-11-18 · [README notes](../repos/yelle233-sentryweave.md)

## How it runs

1. `robot.launch.py` includes `navigation.launch.py` (Nav2 nodes plus a keepout mask from `render_keepout`) and `decision.launch.py` (`world_model`, `decision`, `executor`, `velocity_guard`). The default namespace is `sentry`.
2. `world_node.py`: `WorldNode` reads `game/status`, `robots/status`, `structures/status`, `perception/tracks`, `localization_ok` and TF. It converts observations to the map frame at their own timestamps.
3. `tracking.py`: `WorldModel` rejects old or jumping observations and keeps a timestamp per status field. `snapshot()` sets the mode to `FULL`, `PARTIAL`, `LOCAL_ONLY` or `SAFE_STOP`. `WorldNode` publishes `world/state` at 10 Hz.
4. `decision_node.py`: `DecisionNode` calls `DecisionEngine.step()` at 2 Hz, or at once when the critical state or last hit changes. It skips a world older than `self_timeout` (0.5 s).
5. `candidates.py`: `GoalGenerator` makes intercept, defense, support, contest and recovery goals, moves each to the nearest legal point, and adds preferred field points unchanged. `utility()` weighs six features. The choice is in `policy.py` (not shown).
6. `decision_node.py` publishes `tactical/task` (2.0 s lease), `referee/sentry_cmd`, `chassis/spin`, `team/intents`, `threat/state` and a JSON `tactical/trace`. `codec.py` converts between Python objects and messages.
7. `executor_node.py` cancels old Nav2 goals at start, checks the path with `ComputePathToPose`, then sends `NavigateToPose`. Its state machine is `Executor` in `execution.py`. The node publishes `motion/permit` at 20 Hz.
8. `navigation.launch.py` and `nav2.yaml` set the velocity path: controller to `cmd_vel_raw`, velocity smoother to `cmd_vel_smoothed`, collision monitor to `nav_cmd_vel`.
9. `guard_node.py`: `GuardNode` publishes `cmd_vel` at 50 Hz through `VelocityGate`. Output is zero without a permit newer than 0.3 s. Navigation speed drops to zero after 0.25 s without a command.

## Read in this order

| File | What is there |
|---|---|
| [`docs/interfaces.md`](https://github.com/yelle233/SentryWeave/blob/820ab0716d780ffa923aa35ccd21dee98e671970/docs/interfaces.md) | Input and output contract, per the README. Read it first (content not shown here). |
| [`src/sentry_bringup/launch/`](https://github.com/yelle233/SentryWeave/tree/820ab0716d780ffa923aa35ccd21dee98e671970/src/sentry_bringup/launch) | `robot.launch.py` for the real robot, `decision.launch.py` for decisions only, `navigation.launch.py` for Nav2 only. |
| [`src/sentry_interfaces/msg/`](https://github.com/yelle233/SentryWeave/tree/820ab0716d780ffa923aa35ccd21dee98e671970/src/sentry_interfaces/msg) | All custom messages, such as `RobotStatus`, `GameStatus`, `TacticalTask`, `MotionPermit` and `SentryRefereeCmd`. |
| [`src/sentry_ros/sentry_ros/world_node.py`](https://github.com/yelle233/SentryWeave/blob/820ab0716d780ffa923aa35ccd21dee98e671970/src/sentry_ros/sentry_ros/world_node.py) | Input subscriptions, TF conversion and the localization health check. |
| [`src/sentry_core/sentry_core/tracking.py`](https://github.com/yelle233/SentryWeave/blob/820ab0716d780ffa923aa35ccd21dee98e671970/src/sentry_core/sentry_core/tracking.py) | `WorldModel`: input validation, tracking, timeouts and world snapshots. |
| [`src/sentry_ros/sentry_ros/decision_node.py`](https://github.com/yelle233/SentryWeave/blob/820ab0716d780ffa923aa35ccd21dee98e671970/src/sentry_ros/sentry_ros/decision_node.py) | Loads optional models, runs the engine, publishes tasks and writes the trace log. |
| [`src/sentry_core/sentry_core/policy.py`](https://github.com/yelle233/SentryWeave/blob/820ab0716d780ffa923aa35ccd21dee98e671970/src/sentry_core/sentry_core/policy.py) | `DecisionEngine`, `safety_reason` and `defense_structure_destroyed`. The main decision logic (not shown here). |
| [`src/sentry_core/sentry_core/candidates.py`](https://github.com/yelle233/SentryWeave/blob/820ab0716d780ffa923aa35ccd21dee98e671970/src/sentry_core/sentry_core/candidates.py) | Generates candidate goals from zones, threats and teammate intents. |
| [`src/sentry_core/sentry_core/config.py`](https://github.com/yelle233/SentryWeave/blob/820ab0716d780ffa923aa35ccd21dee98e671970/src/sentry_core/sentry_core/config.py) | `Config` with every default, `validate_config`, `load_config` and the `goal_scope` rules. |
| [`src/sentry_core/sentry_core/execution.py`](https://github.com/yelle233/SentryWeave/blob/820ab0716d780ffa923aa35ccd21dee98e671970/src/sentry_core/sentry_core/execution.py) | `Executor` state machine and `VelocityGate`. No ROS code. |
| [`src/sentry_ros/sentry_ros/executor_node.py`](https://github.com/yelle233/SentryWeave/blob/820ab0716d780ffa923aa35ccd21dee98e671970/src/sentry_ros/sentry_ros/executor_node.py) | Nav2 action client, start-up takeover of old goals and the motion permit. |
| [`src/sentry_ros/sentry_ros/guard_node.py`](https://github.com/yelle233/SentryWeave/blob/820ab0716d780ffa923aa35ccd21dee98e671970/src/sentry_ros/sentry_ros/guard_node.py) | Last software gate before the chassis: `nav_cmd_vel` in, `cmd_vel` out. |
| [`src/sentry_bringup/config/`](https://github.com/yelle233/SentryWeave/tree/820ab0716d780ffa923aa35ccd21dee98e671970/src/sentry_bringup/config) | Tactics and field files per season, `nav2.yaml` and `omni_overlay.yaml`. |
| [`src/sentry_training/sentry_training/`](https://github.com/yelle233/SentryWeave/tree/820ab0716d780ffa923aa35ccd21dee98e671970/src/sentry_training/sentry_training) | `sentry_train` command: synthetic data, intent model fitting, weight search, a kinematic simulator and replay. |
| [`src/sentry_training/sentry_training/offline/`](https://github.com/yelle233/SentryWeave/tree/820ab0716d780ffa923aa35ccd21dee98e671970/src/sentry_training/sentry_training/offline) | `sentry_rl` command: builds datasets from official RMUC match logs in SQLite, then trains and tests BC, IQL and DT policies. |
| [`tests/`](https://github.com/yelle233/SentryWeave/tree/820ab0716d780ffa923aa35ccd21dee98e671970/tests) | Unit tests, plus ROS tests in `tests/integration/`. |

## To run it on your robot

- Bridges: write your own referee, radar and localization nodes that publish the `sentry_interfaces` messages. The README says the status topics and `localization_ok` need `RELIABLE` QoS. Set `*_valid = false` for unknown fields.
- Field: `field_rmuc2027.yaml` and `field_rmuc2026.yaml` describe the 28 x 15 m RMUC field. For another field, write a new file with obstacles, keepouts, structures, supply, zones and points, and name it in `field:` of the tactics file.
- Robot size: set `robot_radius` in the tactics file (0.35 m in `tactics_rmuc2026.yaml`), and `robot_radius` (0.32 m) and the `StopFootprint` points (0.80 x 0.68 m) in `nav2.yaml`.
- Speed limits: change them in `nav2.yaml`, `omni_overlay.yaml` and the `GuardNode` parameters (1.5 m/s, 2.0 rad/s). Also set `nominal_speed` (1.5 m/s) under `parameters:` in the tactics file.
- Chassis type: `nav2.yaml` alone uses a pure pursuit controller with no sideways speed. `omni_overlay.yaml` switches to MPPI with an `Omni` model. `robot.launch.py` loads it by default; `navigation.launch.py` does not.
- Frames and sensors: `nav2.yaml` expects `map`, `odom`, `base_link`, an `odom` topic and a `LaserScan` on `scan`. The launch files remap `/tf` to `tf`, so TF must be in the namespace, for example `/sentry/tf`.
- Team and map: pass `map` and `config_file` to `robot.launch.py`; neither has a default. Pass `own_team:=BLUE` for blue. `self_id` then becomes 107 (red is 7) unless the tactics file sets it.
- Spinning: read `chassis/spin` in your chassis code, or set `inject_spin_into_cmd_vel` on `velocity_guard`. `decision.launch.py` has no argument for it, so edit the node parameters there.

## Worth reusing

- `execution.py` `VelocityGate`: speed clamp with command and permit timeouts. The class itself uses only `math`, so it copies easily.
- `execution.py` `Executor`: Nav2 goal ownership with leases, cancel handling and a latched fault. Needs `geometry.py`, `config.py`, `shapes.py` and `model.py`, but not ROS.
- `tracking.py` `WorldModel`: merges partial referee and radar data by field and timestamp. Needs `config.py`, `shapes.py` and `model.py`.
- `field_rmuc2026.yaml` and `field_rmuc2027.yaml`: field obstacles as polygons in meters. Check the source note on licensing first.
- `navigation.launch.py` with `keepout.py`: turns tactics keepout areas into a Nav2 keepout mask. Needs `sentry_core` and Nav2.
- `offline/data.py`: imports RMUC match logs from SQLite into training arrays, split by match. Needs `sentry_core` and a database with the expected column names.

## Watch out

- `sentry_referee_cmd_to_msg` in `codec.py` defaults to `confirm_revive=True` and `DecisionNode` never changes it. Every `raw_sentry_cmd` therefore asks to confirm revival.
- `raw_sentry_cmd` holds only the posture code (bits 21 and 22) and the revive bit. `posture_enhanced` is a separate message field, so your referee bridge must handle it.
- `decision.launch.py` sets `require_localization_health` to false by default. `robot.launch.py` turns it on. Then `localization_ok` must be true and arrive at least every 0.5 s, or the mode is `SAFE_STOP`.
- The executor must be the only Nav2 client in its namespace. It cancels existing goals at start, and a goal from RViz or another node causes a `FOREIGN_GOAL` fault.
- Executor faults stay latched. `executor/reset_fault` clears a normal fault once navigation has ended and localization is healthy. After a start-up ownership fault or `FOREIGN_GOAL` the reset is refused and you must restart the executor.
- With spin injection on, `VelocityGate.output` replaces the navigation yaw rate and passes `vx` and `vy` unchanged. This code does not rotate them for a spinning chassis, so check your velocity frame.
- The field files treat tunnels, high points and steps as obstacles and 23 degree ramps as drivable. The file notes call these assumptions and tell you to survey your own field.
- The code is Apache-2.0, but the field numbers were read from Arena-1, which the file notes describe as non-commercial. The simulator is a simplified kinematic model, and its reports say it does not measure win rate.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
