# sentry-rl-decision: RMUC 2027 sentry tactics simulator and trained RL policies

<!-- source: https://github.com/biqibao112212-bot/rmuc2027-sentry-rl -->
<!-- section: autonomy/learning -->
<!-- about: 2D RMUC 2027 tactics simulator with PPO self-play training and pretrained sentry and two-infantry decision models in PyTorch and ONNX. -->

A 2D tactical simulator, self-play training code and pretrained policies that choose where a sentry goes, its stance and its economy actions under RMUC 2027 V1.0.0 rules. A second model controls two cooperating infantry and can produce hints for human operators. The team is not named. All reported results are from simulation.

[Repository](https://github.com/biqibao112212-bot/rmuc2027-sentry-rl) · Python · 2027 · license: not stated · last change 2026-12-15

## What you need

- Python 3 with a virtual environment (exact version not in README)
- PyTorch, NumPy, PyYAML, Gymnasium, Matplotlib, pytest, onnx
- GPU for the sentry training preset, which runs 16 parallel processes; `--device auto` selects the device
- On a robot: a runtime for ONNX opset 17 models, called at 1 Hz
- On a robot: referee system, radar station and line-of-sight data to build the 201-value observation

## Build and run

1. Create and activate an environment: `python3 -m venv .venv`, then `source .venv/bin/activate`.
2. Install: `pip install -e .`, then `pip install torch numpy pyyaml gymnasium matplotlib pytest onnx`.
3. Run the 24 unit tests with `pytest -v`. Draw the 56-node map with `python scripts/inspect_arena.py`.
4. Export a match replay for the browser: `python scripts/export_replay_html.py --checkpoint pretrained/v8_0_rmuc2027_pointer_heat/best.pt --scenario normal --out artifacts/replay_v80.html`
5. Train the sentry with the 5M-step preset: `python scripts/train_ppo.py --preset v8_0_rmuc2027_pointer_heat --num-envs 16 --device auto`
6. Train the infantry pair against frozen v8.0 sentries: `python scripts/train_infantry_ppo.py --total-steps 3000000 --num-envs 12 --device auto`
7. Export the sentry policy: `python scripts/export_onnx.py --checkpoint pretrained/v8_0_rmuc2027_pointer_heat/best.pt --out artifacts/sentry_actor_v80.onnx`

## Where things are

| Path | What is there |
|---|---|
| `pretrained/v8_0_rmuc2027_pointer_heat/` | Recommended sentry model: `best.pt` (4.76M steps), 1.55 MB ONNX file, training log |
| `pretrained/v8_0_rmuc2027_pointer_heat/model_card.json` | ONNX tensor shapes, action lists and coordinates of the 56 nodes |
| `pretrained/v8_1_infantry_coop/` | Two-infantry model; `latest_3m.pt` is the recommended checkpoint |
| `configs/rules_rmuc2027.yaml` | Rule values: base health, stances, 17 mm barrel heat, experience, faults |
| `configs/map_rmuc2027.yaml` | 28 m x 15 m field as 56 nodes with heights, tunnels and forbidden zones |
| `configs/missions.yaml` | Templates for scripted opening orders, such as power rune, outpost or fortress |
| `configs/train_ppo.yaml` | Training presets and hyperparameters |
| `src/sentry_sim/engine.py` | 5 Hz simulation of combat, heat, economy, faults and movement delays |
| `src/sentry_sim/gym_env.py` | Gymnasium environment: observations, node features and action space |
| `src/sentry_sim/mission.py` | State machine that runs opening orders, then hands over to the policy |
| `src/sentry_sim/rl/` | Policy network, PPO trainers, parallel environments and self-play |
| [`scripts/`](https://github.com/biqibao112212-bot/rmuc2027-sentry-rl/tree/main/scripts) | Training, evaluation, plotting, ONNX export and HTML replay tools |

## Good to know

- It makes tactical decisions only. Outputs are a target node, one of 6 stances, a combat/interact/siege intent and an economy action. The README describes no path following, localization, auto-aim or ROS interface, so your robot must supply them.
- Author's simulation result for the sentry `best.pt`: 57.5% wins over 40 full 7-minute games against a scripted opponent. The rule-based sentry won 40.0%. With samples this small, the margin is uncertain.
- Aim quality dominates the outcome. With 30% aim for its own side against 65% for the enemy, the policy won 4% of 25 games. With the values reversed it won 100%.
- Infantry result: replacing scripted infantry with the 3.00M-step model raised team wins from 50.0% to 66.7% over 30 games per setup, with v8.0 sentries on both sides.
- Opening orders are set in YAML and need no retraining. When they finish or an interrupt condition is met, the neural network takes over.
- The sentry is modeled as a low robot that passes through tunnels. The map marks which robot types can use each route, so check these assumptions against your own sentry's size and climbing ability.
- At run time, feed each `h_out` back as the next `h_in`, starting from zeros. You must also build the node features and the masks for legal nodes and economy actions; the README points to `build_sentry_obs` and `build_sentry_node_feats`.
- Rules and map follow RMUC 2027 V1.0.0 (2026.10.15). Compare them with the current rulebook before training or deployment. Older models in `pretrained/` use earlier maps or networks.
- No license is stated, so ask the author about reuse terms. The README gives no training time, GPU model or real-robot test.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
