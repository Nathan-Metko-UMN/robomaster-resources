# se3_rl: RL training for a serial-leg wheel-legged robot (3SE, season 2027)

<!-- source: https://github.com/3SE-Competitive-Robotics-Team/se3_rl -->
<!-- section: autonomy/learning -->
<!-- about: PPO training in MJLab and MuJoCo sim2sim checking for 3SE's 6-DOF serial-leg wheel-legged robot, with flat and rough terrain tasks and an RMUC 2027 field scene. -->

Trains PPO locomotion policies for 3SE Competitive Robotics Team's 6-DOF serial-leg wheel-legged robot in MJLab (GPU MuJoCo-Warp), then checks them in standard CPU MuJoCo. Flat and rough terrain tasks are runnable; no real-robot results are given in the README.

[Repository](https://github.com/3SE-Competitive-Robotics-Team/se3_rl) · Python · 3SE (Southeast University) · 2027 · license: not stated · last change 2026-11-07 · **[Code tour](../code-tours/3se-competitive-robotics-team-se3-rl.md)**

## What you need

- Python 3.11 (`>=3.11,<3.12`)
- `uv` package manager
- Training: Linux, NVIDIA GPU, CUDA 12.4+
- Sim2sim and diagnostic tools: macOS, Linux or Windows (WSL)
- MJLab, MuJoCo, PyTorch, Viser
- Git submodule `se3-sim2x`
- Weights & Biases settings in `.env` for metric upload

## Build and run

1. Fetch the submodule: `git submodule update --init --recursive`
2. Install dependencies: `uv sync`. Contributors also run `uv run prek install` for the ruff commit checks.
3. Check the GPU: `uv run python -c "import torch; print(torch.cuda.is_available())"`
4. Smoke test, 5 iterations, no W&B upload: `SE3_SMOKE=1 uv run se3-train SE3-WheelLegged-Flat-MLP --env.scene.num-envs 1 --gpu-ids None`
5. Create `.env` for W&B, then train on flat ground: `uv run --env-file .env se3-train SE3-WheelLegged-Flat-MLP --env.scene.num-envs 1024`
6. Train on rough terrain: `uv run --env-file .env se3-train SE3-WheelLegged-Rough --env.scene.num-envs 1024`
7. Start the sim2sim viewer with `./scripts/run_sim2x.sh` and open the printed address, usually `http://127.0.0.1:8080/`
8. In the viewer's `Models` tab pick task, run ID and ONNX file. New exports under `logs/rsl_rl/<task_name>/<run_id>/onnx/` appear automatically.

## Where things are

| Path | What is there |
|---|---|
| `docs/how_to_start.md` | Beginner guide |
| `docs/train.md` | Training guide |
| `docs/task_architecture.md` | How the training tasks are structured |
| `src/se3_shared/` | Settings shared by training and sim2sim: joint conventions, PD gains, action scaling, delays |
| `src/se3_train/` | MJLab environment: rewards, observations, events, PPO configuration |
| `src/se3_tools/` | Diagnostics for joint direction and default pose |
| `assets/robots/serialleg/` | Robot model |
| `submodules/se3-sim2x/` | Shared ONNX runtime and the MuJoCo/Viser adapter |
| `docs/onnx_runtime.md` | ONNX artifact requirements and calling convention |
| `docs/rmuc2027_field.md` | RMUC 2027 field scene |
| `docs/plan/crawl_guide_wheels_20261017.md` | Plan for a task that moves the robot while lying on the ground |
| [`scripts/`](https://github.com/3SE-Competitive-Robotics-Team/se3_rl/tree/main/scripts) | Helper scripts, including `run_sim2x.sh` |

## Good to know

- Training and sim2sim read the same robot constants, observation dimensions and action delay settings from `se3_shared`, which is meant to keep the gap between the two simulators under control.
- Policies deploy as a single ONNX file with `se3.meta.v2` metadata; v1 files still work. The runtime handles MLP, History-MLP and GRU policies.
- The current sim2sim entry point is the separate `se3-sim2x` repository, included here as a submodule, so a clone without submodules lacks it.
- The README gives no training time, reward curves, sim2sim error or real-robot test results.
- The README does not explain how to run a policy on the robot's main controller or onboard computer, and lists no motors or boards.
- The README has no steps for another robot. Expect to replace the model in `assets/robots/serialleg/` and revise joint conventions, PD gains and action scaling in `se3_shared`.
- If W&B fails at startup or mid-run, logging falls back to local TensorBoard while training and checkpoint saving continue.
- Checkpoints (`model_*.pt`) are kept out of Git and shared separately. The README links no pretrained policy.
- No license is stated, so ask the team about reuse terms. The linked docs were not read for this note; they may cover points missing from the README.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
