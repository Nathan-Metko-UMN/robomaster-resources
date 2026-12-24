# 27BT_UC_RL: RMUC sentry decision code (ROS 2), QDU-Future, Qingdao University, 2027

<!-- source: https://github.com/QDU-Robomaster/27BT_UC_RL -->
<!-- section: autonomy/decision -->
<!-- about: ROS 2 Jazzy behavior trees for an RMUC sentry, with separate buying/posture, navigation and auto-aim processes; the RL policy that should drive them is not trained. -->

ROS 2 C++ behavior trees that make decisions for a sentry on the RMUC map, by Qingdao University. Buying/posture, navigation and auto-aim executors are written as separate processes. The reinforcement learning (RL) policy that should choose actions is not trained, and robot acceptance is pending.

[Repository](https://github.com/QDU-Robomaster/27BT_UC_RL) · C++ · WEILAI (Qingdao University) · 2027 · license: MIT · last change 2026-12-18

## What you need

- ROS 2 Jazzy with colcon
- Nav2 (the navigation executor uses its actions, including NavigateThroughPoses)
- Embedded controller that handles referee system traffic and speaks the LibXR bridge's 310-byte, 116-field payload
- Localization that supplies a robot pose in the map frame
- Local auto-aim program connected through a UDP bridge; the team's auto-aim repository is private
- Sentry with a folding mechanism and chassis modes named ROTOR and FOLLOW, used for tunnel crossing

## Build and run

1. Load ROS: `source /opt/ros/jazzy/setup.bash`
2. Build: `colcon build --packages-up-to ros2_libxr sentry_decide`, then `source install/setup.bash`. Do not pass `-DBUILD_TESTING=ON`; tests were removed from this branch.
3. Check `src/sentry_decide/config/decision.yaml` and the `geometry` folder beside it: points, tunnels, calibration. Keep `nav_to_field.enabled=false` until the robot is calibrated.
4. Start the referee data bridge with `bridge.launch.py` in `src/ros2_libxr/launch/`; its settings are in `src/ros2_libxr/config/bridge.yaml`.
5. Start all four processes with your team color: `ros2 launch sentry_decide sentry.launch.py own_team:=red config_file:=<path to decision.yaml>`. If one exits, the whole stack stops.
6. To debug one process, use `ros2 run sentry_decide <node>` with `sentry_decide_node`, `referee_executor_node`, `navigation_executor_node` or `aim_executor_node`. Do not run the aim node alongside the full launch.
7. Rebuild the decision tree while running: `ros2 service call /sentry/reload_decision_tree std_srvs/srv/Trigger '{}'`

## Where things are

| Path | What is there |
|---|---|
| `docs/hrl_implementation_design.md` | Main design document: manager/worker RL, observations and actions, scheduling, planned work |
| `src/sentry_decide/trees/main.xml` | Top-level behavior tree of the decision process |
| `src/sentry_decide/trees/decision.xml` | Current decision subtree |
| `src/sentry_decide/src/referee_executor.cpp` | Buying and posture executor: queues, sending, success checks |
| `src/sentry_decide/NAVIGATION_EXECUTOR_PLAN.md` | Confirmed design of navigation and tunnel crossing |
| `src/sentry_decide/trees/navigation_executor.xml` | Navigation and tunnel-crossing tree |
| `src/sentry_decide/src/aim_executor.cpp` | Auto-aim command executor |
| `src/sentry_decide/config/decision.yaml` | Main configuration, including frames and calibration |
| `src/sentry_decide/config/geometry/` | Map points, tunnels and zones |
| `src/ros2_libxr/include/ros2_libxr/referee_pack.hpp` | Exact layout of the referee data payload |
| `src/rm2027_interfaces/msg/` | ROS message definitions |
| `src/sentry_decide/launch/sentry.launch.py` | Launch file for the four processes |

## Good to know

- It will not play a match on its own. The rule-based fallback was removed, and without a fresh legal RL action the decision tree pauses. Manager/worker inference, training and rewards are not done, and training is on hold.
- Four processes (decision, buying/posture, navigation, auto-aim) communicate over ROS topics. Rebuilding the decision tree does not cancel purchases, navigation goals or aim commands already in progress.
- Buying/posture: one queue each for ammo, HP and posture. In a match, commands go out every 33.3 ms. A request fails if not confirmed within 1.1 s of first being sent, with no automatic retry; a late purchase can still go through.
- Navigation: routes between zones go through tunnels, with chassis mode and folding confirmed at each stage. An operator can take over; control returns once the operator's point is reached and the robot has been out of combat for 10 s straight.
- Auto-aim: commands are resent every 20 ms until receipt is acknowledged. A receipt only means the command arrived, not that a target was hit. The gimbal pre-aim design (cue stream, 15 degree sweep each way) still needs robot integration.
- Tests and simulation are not in this branch. The README says 14 `sentry_decide` tests passed in an earlier delivery and points to branch `backup/old-version-20261129` for them. Software stubs were used, so this does not prove robot behavior.
- Still open on the robot: localization calibration, joint navigation and mechanism tests, embedded-side support for the bridge, and auto-aim integration.
- For another robot, expect to change map points, calibration, the referee payload on the embedded side, the auto-aim link and the tunnel folding steps. README commands use a developer's home path; substitute your own.
- MIT license. The README is in Chinese and lists no full dependency versions, onboard computer model or sensors. A separate fallback decision repository for RMUC, RMUL and the campus field is mentioned without a link.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
