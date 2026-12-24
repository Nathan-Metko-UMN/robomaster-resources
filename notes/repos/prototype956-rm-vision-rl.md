# RM Vision RL: RL armor plate choice and fire timing, Beijing Forestry University, 2027

<!-- source: https://github.com/prototype956/rm_vision_rl -->
<!-- section: autonomy/learning -->
<!-- about: Gym environments and MaskablePPO training for armor plate choice and fire timing against static and spinning targets; needs the team's simulator and vision code, with no real-robot inference yet. -->

Simulation training project for auto-aim fire control. A learned policy picks which armor plate of the tracked target to aim at and when to shoot; the team's C++ vision code still does PnP, prediction, trajectory and TinyMPC. Training and evaluation are present; model export and real-robot inference are not.

[Repository](https://github.com/prototype956/rm_vision_rl) · Python · Forestry Wolves (Beijing Forestry University) · 2027 · license: not stated · last change 2026-11-01

## What you need

- Sibling folder `../rm_simulator_2027`: Rust/Bevy simulator that supplies physics, robot assets and the synchronous training process
- Sibling folder `../rm_vision_2027`: C++ vision and fire control code, compiled directly into the bridge
- Python with `requirements.txt` for the Gym environments
- `requirements-training.txt` for PPO training
- `requirements-web.txt` for the optional web console

## Build and run

1. Place `rm_simulator_2027` and `rm_vision_2027` next to this repository, then build the bridge in `native/vision_bridge/`. The build commands are in `docs/running.md`, not in the README.
2. Install `requirements.txt` and `requirements-training.txt`. README examples use a virtual environment at `artifacts/venv`; run everything from the repository root.
3. Short pipeline check: `artifacts/venv/bin/python -m src.training.train --timesteps 1024 --output-dir artifacts/training/joint-check`
4. Full training: `python -m src.training.train`. Add `--n-envs N` to set the number of parallel CPU environments.
5. Evaluate: `python -m tools.training.analysis --run-dir <training folder>`. It selects `best.zip` by mean damage over shared random scenes and writes a report. `--no-view` keeps the replay window closed.
6. View a model: `python -m tools.training.view --checkpoint <model.zip>`, or `--replay <replay.json>` for a saved run. Add `--live` for real-time inference.
7. Compare with an older two-action model: `python -m tools.training.compare --checkpoint <new.zip> --baseline-checkpoint <old.zip>`. It runs 18 paired scenes; both models must use 5 s episodes.
8. Optional web console: install `requirements-web.txt`, run `python -m tools.training.dashboard`, then open `http://127.0.0.1:8765`.

## Where things are

| Path | What is there |
|---|---|
| `docs/running.md` | Build, manual stepping, training, resuming and scoring instructions |
| `docs/architecture.md` | Control data flow, module split and time model |
| `docs/interfaces.md` | Scenes, actions, observations, scoring and the policy contract |
| `docs/development.md` | Current abilities, gaps and development order |
| `docs/training_performance.md` | Throughput measurements with 1, 2, 4, 8 and 16 parallel environments |
| `src/environment/` | Gym environments for static and spinning targets, warm-up and evaluation sessions |
| `src/training/` | PPO entry point, scene sequences, model building and loading |
| `src/policy/` | Observation encoding and short history |
| `src/scoring/` | Evaluation scoring that credits damage by actual shot exit time |
| `native/vision_bridge/` | C++ bridge source and build entry to the vision code |
| `config/training/rotation_joint_shared_score_ppo.json` | Default training configuration |
| `tools/training/` | Analysis, replay, comparison, diagnosis and manual control tools |

## Good to know

- It cannot run alone: it needs the separate simulator and vision projects. The README gives no download links or required versions for them.
- Environments are `RMStaticFire-v0` and `RMRotationFire-v0`. Default training uses a target spinning in place at 2 to 8 m, at a constant 1 to 7 rad/s in either direction, in 5 s episodes.
- Control steps are 10 ms and physics steps are 1 ms. The README describes no target that drives around while spinning.
- Two action modes: `fire_only` has 2 actions and rules pick the plate; `joint` has 9 actions and the policy picks plate and fire timing. Two-action weights cannot be resumed in joint mode.
- The default policy `shared_score_mlp` scores all four plate candidates with one shared network. It must be trained from scratch; checkpoints of other policy types do not load into it.
- Reward is 1 per hit, with penalties for switching plates, rapid switching back and forth, and lost opportunity based on predicted plate facing at impact.
- New training allows a shot decision at random intervals of 50 to 100 ms, while other control updates stay at 10 ms. The range is set in `environment.decision_clock`.
- The README reports no hit rate or damage results. It warns that a short training run does not show convergence or an advantage over conventional fire control, and that results do not transfer directly to a real robot.
- No license is stated. A GRU policy, model export and real-robot inference are listed as later work.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
