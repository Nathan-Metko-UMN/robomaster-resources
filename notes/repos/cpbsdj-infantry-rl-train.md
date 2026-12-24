# Infantry_RL_train: RL training for a serial-leg wheel-legged infantry (team not stated)

<!-- source: https://github.com/cpbsdj/Infantry_RL_train -->
<!-- section: autonomy/learning -->
<!-- about: Python environment based on mjlab and MuJoCo for training a serial-leg wheel-legged infantry to track velocity commands on flat and rough terrain. -->

A Python training environment that teaches a simulated RoboMaster wheel-legged infantry with serial legs to follow velocity commands on flat or rough terrain. It is built on mjlab, which uses MuJoCo. It covers training and simulated playback; the README describes no deployment to a real robot.

[Repository](https://github.com/cpbsdj/Infantry_RL_train) · Python · license: not stated · last change 2026-08-05

## What you need

- NVIDIA GPU (model and memory not stated); multiple GPUs supported
- Python 3.10 or newer
- uv package manager
- mjlab, installed by `uv sync`
- MuJoCo, installed through mjlab
- Weights & Biases account and API key for experiment logging
- Web browser if using the Viser viewer

## Build and run

1. Install uv: `curl -LsSf https://astral.sh/uv/install.sh | sh`
2. Clone and install: `git clone https://github.com/cpbsdj/Infantry_RL_train`, `cd Infantry_RL_train`, then `uv sync`. This creates the virtual environment and installs mjlab and the infantry package.
3. Check that the tasks are registered: `uv run list-envs` should show `Mjlab-Velocity-Flat-Infantry` and `Mjlab-Velocity-Rough-Infantry`.
4. Set up logging: `pip install wandb`, `wandb login`, then set `WANDB_ENTITY` to your own W&B team. The README uses the authors' team, `wheelleg_RL_train_group`.
5. Train on one GPU: `uv run train Mjlab-Velocity-Flat-Infantry`. For two GPUs add `--gpu-ids 0,1`.
6. Find checkpoints named `model_xxxx.pt` in `logs/rsl_rl/<experiment_name>/<timestamp>/`.
7. Play back a policy: `uv run play Mjlab-Velocity-Flat-Infantry --checkpoint-file <path to .pt> --num-envs 1`. Add `--viewer viser` to view it in a browser at `http://localhost:8080`.
8. If the GPU machine is remote, forward the port with `ssh -L 8080:localhost:8080 <user>@<server-ip>`, then open the same address locally.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/cpbsdj/Infantry_RL_train/blob/main/README.md) | Setup, logging, training and playback instructions, in Chinese |
| [`pyproject.toml`](https://github.com/cpbsdj/Infantry_RL_train/blob/main/pyproject.toml) | Python project definition |
| [`uv.lock`](https://github.com/cpbsdj/Infantry_RL_train/blob/main/uv.lock) | Locked dependency versions used by uv |
| `src/infantry/tasks/velocity/config/infantry/` | Environment and RL settings, with flat and rough terrain variants |
| `src/infantry/tasks/velocity/mdp/` | Custom observations and rewards |
| `src/infantry/tasks/velocity/rl/` | RL runner registration |
| `src/infantry/assets/` | Robot model: MJCF/XML plus mesh files |

## Good to know

- No license is stated, so reuse terms are unclear. Ask the author before building on the code.
- The README gives no training results: no reward curves, tracking error, training time or number of parallel environments. It also mentions no pretrained checkpoint.
- Nothing is said about sim-to-real transfer: no policy export, motor or actuator identification, or embedded control code.
- The README does not give the robot's mass, link lengths, motors or joint limits. Look for these in the model files under `src/infantry/assets/`.
- For a different robot, expect to replace the MJCF/XML model and meshes, then revise the environment settings, observations and rewards. The README has no porting guide.
- README commands show only the flat task. The rough terrain task is registered under `Mjlab-Velocity-Rough-Infantry`, but its training status is not described.
- If `WANDB_ENTITY` is not set, runs are logged to your personal W&B account, where teammates cannot see them.
- The Viser viewer can switch between all `.pt` checkpoints in the same folder while running. Without a display, playback selects Viser automatically.
- The project is new and little used: created 2026-07-29, last changed 2026-08-05, 1 star.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
