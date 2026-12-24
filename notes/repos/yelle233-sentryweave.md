# SentryWeave: ROS 2 sentry decision layer with optional offline RL (Wei Lai, RMUC 2027)

<!-- source: https://github.com/yelle233/SentryWeave -->
<!-- section: autonomy/decision -->
<!-- about: ROS 2 Jazzy decision layer for an RMUC 2027 sentry: fuses referee and radar data, sends goals to Nav2, and supports optional offline-trained policies; simulation-tested, no weights. -->

Tactical decision software for the sentry, by maintainer yelle233 of team Wei Lai. It fuses referee, radar station and camera data, picks a task and goal, and sends it to Nav2 or your own planner. Tested in simulation; the README shows no real-robot results and ships no trained weights.

[Repository](https://github.com/yelle233/SentryWeave) · Python · WEILAI (Qingdao University) · 2027 · license: Apache-2.0 · last change 2026-11-18 · **[Code tour](../code-tours/yelle233-sentryweave.md)**

## What you need

- Ubuntu 24.04
- Python 3.12
- ROS 2 Jazzy (not needed for the pure Python core)
- NumPy and PyYAML for the on-robot core; no GPU or PyTorch
- Nav2, or your own planner that accepts PoseStamped or TacticalTask
- Localization: TF map -> odom -> base_link or self_pose, plus localization_ok
- Your own bridge from referee, radar station and camera data to the sentry_interfaces messages
- Docker (optional, for the ROS 2 Jazzy image)
- Training only: PyTorch 2.9.1 (CUDA 12.8 example given, CPU also possible)

## Build and run

1. Clone the repository, then run `python3 -m venv .venv` and `.venv/bin/python -m pip install -e '.[dev]'`. Check with `.venv/bin/python -m pytest tests -q`.
2. Check the field file: `.venv/bin/sentry-field src/sentry_bringup/config/tactics_rmuc2027.yaml --own-team RED`, then repeat with `BLUE`.
3. Try it without ROS: `.venv/bin/sentry-train simulate --scenario conflict --seed 101 --duration 30 --trace artifacts/demo/conflict.jsonl`, then `.venv/bin/sentry-train replay --trace artifacts/demo/conflict.jsonl`.
4. Build for ROS 2: `docker build -t sentryweave:main -f docker/Dockerfile .`, or in a Jazzy workspace `colcon build --symlink-install && source install/setup.bash`.
5. Start with Nav2: `ros2 launch sentry_bringup decision.launch.py own_team:=BLUE`. In Docker, prefix it with `docker run --rm -it sentryweave:main bash tools/ros_exec.bash`.
6. For your own planner, add `enable_executor:=false enable_velocity_guard:=false` and use `/sentry/tactical/task`. Wiring is in `docs/navigation-integration.md`.
7. To train a policy, install `.[dev,rl]` in a separate venv, then run `sentry-rl fetch`, `build`, `train` and `evaluate`. Full arguments are in the README and `docs/offline-rl.md`.
8. Load a policy with `rl_model:=<path to actor.json> rl_blend:=0.0` (logs proposals only, rules keep control). The README suggests `rl_blend:=0.25` after that check.

## Where things are

| Path | What is there |
|---|---|
| `docs/getting-started.md` | Setup, simulation, training and Docker walkthrough |
| `docs/interfaces.md` | Every input and output field, validity flags, bridge code examples |
| `docs/navigation-integration.md` | Three ways to connect navigation, TF and spinning conventions, troubleshooting |
| `docs/real-robot.md` | Field calibration, bench tests and staged first runs on a robot |
| `docs/architecture.md` | Module boundaries, posture and spinning logic, goal generation |
| `docs/benchmarks.md` | Simulation results with radar dropout, timing and memory data |
| `src/sentry_core/` | Decision core without ROS: data fusion, scoring, NumPy inference, field checks |
| `src/sentry_ros/` | ROS 2 nodes: world model, decision, Nav2 executor, velocity guard |
| `src/sentry_interfaces/` | ROS 2 message definitions |
| `src/sentry_bringup/` | Launch files, RMUC 2026 and 2027 field and tactics configs, Nav2 reference config |
| `src/sentry_training/` | Training, evaluation, light simulation and replay |
| [`integrations/`](https://github.com/yelle233/SentryWeave/tree/main/integrations) | Pinned upstream reference versions and license records |

## Good to know

- It picks goals, posture, spin rate and a packed 0x0120 referee command. By default it also runs a Nav2 executor and a velocity guard that turns `nav_cmd_vel` into `cmd_vel`. You supply localization, the path planner (Nav2 or your own) and the bridge from your robot's data.
- Game status and localization are mandatory: it orders HOLD if game status is over 2.0 s old or localization over 0.5 s old. Radar station, robot health and building data may be missing; it then plays more defensively.
- Publish game, robot and structure status and `localization_ok` as RELIABLE. BEST_EFFORT publishers are silently dropped because the QoS does not match.
- Learned policies (BC, IQL, Decision Transformer) can only shift the goal of non-urgent SUPPORT or DEFEND tasks and influence posture. Their weight falls to 0 as position data goes missing.
- Simulation: all 180 matches in Arena-1 finished with 0 policy errors or timeouts. As radar loss rose from 0% to 100%, rule-only DEFEND time rose from 19% to 51% and INTERCEPT fell from 12% to 0%.
- The authors say the results do not predict real win rates. The tested policies were trained on RMUC 2026 public logs and moved to the 2027 field.
- On x86_64 with the 2027 field, a rule-only decision step takes 3.11 ms at p50 and 17.10 ms at p95. The ROS 2 decision node uses 3.7 to 4.4% of one core and about 78 MiB RAM.
- For another robot or field, edit the tactics and field YAML files. Write the field from the red side; blue is mirrored automatically. `goal_scope` can keep the sentry in its own half or off the highland.
- Code is Apache-2.0. Arena-1, the simulator used for the match tests, is not included and has its own non-commercial learning license. Match data, weights and prebuilt images are not included either.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
