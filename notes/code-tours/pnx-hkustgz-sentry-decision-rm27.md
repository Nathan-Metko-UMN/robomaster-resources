# Code tour: sentry_decision_RM27: ROS 2 sentry decision module, PnX (HKUST Guangzhou), season 2027

<!-- source: https://github.com/PnX-HKUSTGZ/sentry_decision_RM27 -->
<!-- section: autonomy/decision -->
<!-- about: ROS 2 Jazzy decision module for a 2027 sentry: picks tasks from referee data, sends Nav2 goals and ammo or respawn requests, and includes a referee simulator and web panel. -->

C++ node for the sentry's onboard computer (Ubuntu 24.04, ROS 2 Jazzy). It reads referee data and odometry, picks one main task, and outputs Nav2 goals, a task state and referee requests such as ammo exchange. It has unit tests, a referee simulator and a web panel. The launch files say to use the 2027 profile after map calibration.

[Repository](https://github.com/PnX-HKUSTGZ/sentry_decision_RM27) · PnX (Hong Kong University of Science and Technology, Guangzhou) · 2027 · license: not stated · commit `81d2fa8` of 2026-12-08 · [README notes](../repos/pnx-hkustgz-sentry-decision-rm27.md)

## How it runs

1. Start: `main` in `src/sentry_decision_bringup/src/task_node.cpp` loads the profile given by `--config`, then spins `RosIoNode` and `TaskDecisionNode` in one multithreaded executor. The tick rate is 20 Hz unless `--rate` is given.
2. Config: `load_policy_config` in `src/sentry_decision_bringup/src/config_loader.cpp` reads the profile, then `maps/<map_profile>.yaml` and `policies/<strategy_profile>.yaml` beside it. Nested keys become flat names such as `nav.retreat_hp`.
3. Input: `src/sentry_decision_io/src/ros_io_node.cpp` subscribes to `GameInfo`, `SentryInfoOnline`, `SentryInfoOffline`, `TeamInfo` and odometry. `merge` in `sentry_bridge.cpp` decodes the referee messages into `UpstreamState`.
4. World state: each `tick()` in `task_node.cpp` calls `WorldModel::snapshot` (`src/sentry_decision_core/src/world_model.cpp`, not read for this tour). It is built with timeouts for referee data, odometry and navigation.
5. Decision: `TaskRunner::tick` in `src/sentry_decision_core/src/task_runner.cpp` calls the policy when a task ends, when no task is active, or every 1 s. Invalid referee data or a match that is not running also triggers it.
6. Policy: `make_task_policy` in `src/sentry_decision_core/src/task_policy.cpp` returns `UtilityTaskPolicy` (scored candidates) if `strategy.use_utility` is true, else `RuleBasedTaskPolicy` (fixed priority order).
7. Execution: `TaskRuntime` in `src/sentry_decision_core/src/task_runtime.cpp` starts, ticks, times out and aborts one main task: `Navigate`, `Scan`, `Outpost`, `Respawn` or `Heal`. A new plan waits while `Respawn` runs, because it cannot be aborted.
8. Ammo purchase: `ResourceController` (`src/sentry_decision_core/src/resource_controller.cpp`, not read for this tour) runs `ResourceTask` beside the main task. `task_node.cpp` uses its action only when the main task has none.
9. Safety and requests: `SafetySupervisor::apply` filters the output, `NavGoalTracker` decides to send or cancel a goal, and `src/sentry_decision_core/src/action_dispatcher.cpp` removes duplicate referee requests and checks results.
10. Output: `ros_io_node.cpp` sends `NavigateToPose` goals and publishes `/sentry/decision_command`. The task state is sent on change and every 100 ms. `decision_state_publisher.cpp` publishes `/decision/state` and `/decision/world_state`.

## Read in this order

| File | What is there |
|---|---|
| [`src/sentry_decision_bringup/src/task_node.cpp`](https://github.com/PnX-HKUSTGZ/sentry_decision_RM27/blob/81d2fa81d39dedc871cf942ba02bc2840760f40a/src/sentry_decision_bringup/src/task_node.cpp) | Main program. `TaskDecisionNode::tick()` shows the whole loop in one function. |
| [`src/sentry_decision_core/include/sentry_decision_core/task.hpp`](https://github.com/PnX-HKUSTGZ/sentry_decision_RM27/blob/81d2fa81d39dedc871cf942ba02bc2840760f40a/src/sentry_decision_core/include/sentry_decision_core/task.hpp) | Task interface, parameters for each task, and the `TaskCall`, `TaskPlan`, `TaskSnapshot`, `TaskResult` and `TaskOutput` types. |
| [`src/sentry_decision_core/src/task_policy.cpp`](https://github.com/PnX-HKUSTGZ/sentry_decision_RM27/blob/81d2fa81d39dedc871cf942ba02bc2840760f40a/src/sentry_decision_core/src/task_policy.cpp) | Rule policy: respawn, heal, return for ammo, continue the current task, attack the enemy outpost, scan. Also selects rule or utility policy. |
| [`src/sentry_decision_core/src/utility_task_policy.cpp`](https://github.com/PnX-HKUSTGZ/sentry_decision_RM27/blob/81d2fa81d39dedc871cf942ba02bc2840760f40a/src/sentry_decision_core/src/utility_task_policy.cpp) | Utility policy: scores candidates from health, outpost control, travel distance and `utility.*` weights. |
| [`src/sentry_decision_core/src/task_runner.cpp`](https://github.com/PnX-HKUSTGZ/sentry_decision_RM27/blob/81d2fa81d39dedc871cf942ba02bc2840760f40a/src/sentry_decision_core/src/task_runner.cpp) | Joins policy, runtime and ammo purchase. Tracks which free ammo batches were claimed. |
| [`src/sentry_decision_core/src/task_runtime.cpp`](https://github.com/PnX-HKUSTGZ/sentry_decision_RM27/blob/81d2fa81d39dedc871cf942ba02bc2840760f40a/src/sentry_decision_core/src/task_runtime.cpp) | Task registry and life cycle: start, switch, deferred switch, timeout, result. |
| [`src/sentry_decision_core/src/tasks/`](https://github.com/PnX-HKUSTGZ/sentry_decision_RM27/tree/81d2fa81d39dedc871cf942ba02bc2840760f40a/src/sentry_decision_core/src/tasks) | One file per task: heal, navigate, outpost, resource, respawn, scan. |
| [`src/sentry_decision_core/src/action_dispatcher.cpp`](https://github.com/PnX-HKUSTGZ/sentry_decision_RM27/blob/81d2fa81d39dedc871cf942ba02bc2840760f40a/src/sentry_decision_core/src/action_dispatcher.cpp) | Sends referee requests with a `request_id`, avoids repeats, and confirms success from referee data. |
| [`src/sentry_decision_io/src/`](https://github.com/PnX-HKUSTGZ/sentry_decision_RM27/tree/81d2fa81d39dedc871cf942ba02bc2840760f40a/src/sentry_decision_io/src) | ROS adapter: subscriptions, Nav2 action client, message conversion, state publishing and the read-only `/decision/debug` service. |
| [`src/sentry_interfaces/msg/`](https://github.com/PnX-HKUSTGZ/sentry_decision_RM27/tree/81d2fa81d39dedc871cf942ba02bc2840760f40a/src/sentry_interfaces/msg) | Message contract with the auto-aim program, including `GameInfo`, `SentryInfoOnline` and `DecisionCommand`. |
| [`config/`](https://github.com/PnX-HKUSTGZ/sentry_decision_RM27/tree/81d2fa81d39dedc871cf942ba02bc2840760f40a/config) | Profiles, map points (`maps/`), strategy values (`policies/`) and simulator settings (`sim.yaml`). The values were not read for this tour. |
| [`src/sentry_decision_sim/src/referee_sim_node.cpp`](https://github.com/PnX-HKUSTGZ/sentry_decision_RM27/blob/81d2fa81d39dedc871cf942ba02bc2840760f40a/src/sentry_decision_sim/src/referee_sim_node.cpp) | Simulated referee, odometry and `NavigateToPose` server. Runs scenario scripts and checks their expected results. |
| [`src/sentry_decision_sim/scenario/`](https://github.com/PnX-HKUSTGZ/sentry_decision_RM27/tree/81d2fa81d39dedc871cf942ba02bc2840760f40a/src/sentry_decision_sim/scenario) | YAML scenarios with a start pose, a world state and timed `set_world` and `expect` events. |
| [`src/sentry_decision_viz/web/`](https://github.com/PnX-HKUSTGZ/sentry_decision_RM27/tree/81d2fa81d39dedc871cf942ba02bc2840760f40a/src/sentry_decision_viz/web) | Browser panel through rosbridge. `calibrate.html` is the map point editor with YAML import and export. |
| [`arena/bridge/main.cpp`](https://github.com/PnX-HKUSTGZ/sentry_decision_RM27/blob/81d2fa81d39dedc871cf942ba02bc2840760f40a/arena/bridge/main.cpp) | Runs the same decision core without ROS, using JSON lines on standard input and output. The Python side is in `arena/python/`. |
| [`src/sentry_decision_core/test/`](https://github.com/PnX-HKUSTGZ/sentry_decision_RM27/tree/81d2fa81d39dedc871cf942ba02bc2840760f40a/src/sentry_decision_core/test) | Unit tests for the core. `test_task_policy.cpp` is a readable list of the rule policy's expected choices. |

## To run it on your robot

- Map points: edit `config/maps/*.yaml` for your map frame. The policies look up fixed names such as `own_base_supply`, `enemy_outpost_buff`, `enemy_outpost_front` and `highland_area_center`. Heal points need a radius above 0 m.
- Profile: the launch files default to `profiles.yaml`. Pass `config:=<path>` to use `profiles_rmuc27.yaml` or `profiles_rmuc27_utility.yaml` with 2027 points.
- Team color: `own_color` in `ros_io_node.cpp` defaults to `red`; any value except `blue` means red. It affects how referee event bits are decoded. The launch files do not set it, so run `task_node` with `--ros-args -p own_color:=blue`.
- Frames: `odom_topic` defaults to `/aft_mapped_to_init`. Leave `odom_frame` empty only if that odometry is already in the map frame. Otherwise set it so `ros_io_node.cpp` applies the map-to-odom TF.
- Referee data: your auto-aim or serial program must publish `sentry_interfaces` messages on `/sentry/game_info`, `/sentry/online_info`, `/sentry/offline_info` and `/sentry/team_info`. No task starts until the first two have both arrived.
- Command receiver: your side must read `DecisionCommand` on `/sentry/decision_command`, act on `task_state`, and forward referee requests. Scanning, aiming and firing are not done in this module.
- Navigation: provide a Nav2 `NavigateToPose` server. The action name is the `navigate_action` parameter in `ros_io_node.cpp`, default `navigate_to_pose`.
- Strategy values: edit `config/policies/*.yaml`. A missing `self.max_hp`, `match.duration_s`, `safety.*` or `timeouts.*` key stops start-up. A missing `nav.retreat_hp` or `nav.low_ammo` gives no error, but disables that retreat in the rule policy.

## Worth reusing

- `TaskRuntime` and `TaskRegistry` (`task_runtime.cpp`, `task.hpp`): a small task executor with timeouts and deferred switching. Needs only the core types, not ROS.
- `ActionDispatcher` (`action_dispatcher.cpp`): sends referee requests once and verifies them from returned data. Depends on core types, `action_factory.hpp` and the logger.
- Scenario tests (`scenario.cpp`, `referee_sim_node.cpp`): scripted match states with timed checks. The parser needs yaml-cpp; the node needs ROS 2 and `nav2_msgs`.
- `NavSimulator` (`nav_simulator.cpp`): a fake robot moving straight to its goal at constant speed, for tests without navigation. Depends on `io.hpp`, not ROS.
- Map point editor (`calibrate.html`, `calibrate.js`, `field.js`): static page with no ROS link. Needs a field image plus its resolution and origin in `field.js`.
- `pose_to_map` (`pose_transform.hpp`): header-only 2D odometry-to-map conversion that also rotates body-frame velocity correctly. Depends only on `SelfState`.

## Watch out

- No license is granted yet: the README says it is undecided. Ask the team before reusing code.
- The README names BehaviorTree.CPP v4, but the policy, runner and task files use plain C++ classes. The file list has no behavior tree XML.
- README links to `docs/SIMULATION.md`, `docs/ROADMAP.md` and `docs/OVERVIEW.md` do not match the file list. The first two exist only under `docs/archive/`; no overview file is listed.
- All four referee topics refresh one shared timestamp in `ros_io_node.cpp`. If `GameInfo` stops while another topic continues, old match data still looks fresh.
- The rule policy sends `Navigate` with a fixed 0.2 m arrival radius and 30 s timeout. If Nav2 reports success farther than 0.2 m from the point, `navigate_task.cpp` marks the task as failed.
- `send_goal` in `ros_io_node.cpp` ignores the point's yaw and always sends orientation `w = 1.0`. If the action server is not ready, it logs a warning and does not send the goal.
- `task_node.cpp` never calls `set_velocity`, so this program sends no velocity commands even though `RosIoNode` creates a `cmd_vel` publisher. Stopping the robot depends on the navigation side.
- Some scenarios check fixed map coordinates. `heal_outpost_smoke.yaml` expects a goal at (-2.43, -2.21) m, so changing map points can break these tests.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
