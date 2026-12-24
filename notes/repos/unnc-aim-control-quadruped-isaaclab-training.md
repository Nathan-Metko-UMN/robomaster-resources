# Mastiff: quadruped walking training in Isaac Lab, AIM Robotics (UNNC), 2026

<!-- source: https://github.com/unnc-aim/Control-Quadruped-Isaaclab-Training -->
<!-- section: autonomy/learning -->
<!-- about: Isaac Lab and RSL-RL project that trains a self-built 12-joint quadruped to walk on flat and rough ground with PPO, in simulation only. -->

Trains Mastiff, a self-built 12-joint quadruped, to walk on flat and rough ground in simulation with PPO reinforcement learning. Student research platform from AIM Robotics (University of Nottingham Ningbo China). The README also teaches rewards, terrain curriculum and domain randomization. It shows no real-robot deployment.

[Repository](https://github.com/unnc-aim/Control-Quadruped-Isaaclab-Training) · Python · AIM (University of Nottingham Ningbo China) · license: not stated · last change 2026-07-30

## What you need

- NVIDIA Isaac Sim 5.1
- NVIDIA Isaac Lab 2.1 or newer
- RSL-RL (PPO implementation)
- CUDA 12.x with a driver that meets NVIDIA's minimum version
- NVIDIA GPU: 12 GB memory or more recommended, 6 GB minimum
- TensorBoard for training curves
- Robot modeled with 12 10010L motors: 40 Nm rated, 120 Nm peak, 200 rpm at 48 V

## Build and run

1. Install Isaac Lab from its official guide, then clone this repository. It is not a Python package and needs no install step of its own.
2. Work inside the Isaac Lab environment and run `cd <path-to-project>/Mastiff/scripts/rsl_rl`. The imports of `cli_args.py` depend on this working directory.
3. Debug on flat ground with a window: `isaactrain.py --task mastiff-flat-v0 --num_envs 256`
4. Full flat training: `isaactrain.py --task mastiff-flat-v0 --headless --num_envs 4096`. Add `--max_iterations 3000` to set the length.
5. Rough ground training: `isaactrain.py --task mastiff-terrain-v0 --headless --num_envs 4096`. Add `--resume` to continue from a checkpoint.
6. Watch progress from the project root: `tensorboard --logdir scripts/logs/rsl_rl/`, then open `http://localhost:6006`
7. Replay the newest checkpoint: `isaacplay.py --task mastiff-terrain-v0 --num_envs 32`. Use `--checkpoint <file>` to pick one, or `--video --video_length 500` to record.

## Where things are

| Path | What is there |
|---|---|
| `assets/Mastiff_CFG.py` | Joint, motor and physics settings of the robot |
| `assets/Mastiff.usd` | Robot model with collision bodies and visual meshes |
| `tasks/mastiff_flat_task.py` | Flat ground task, the suggested starting point |
| `tasks/mastiff_terrain_task.py` | Rough ground task with rewards, events and terrain curriculum |
| `tasks/agents/mastiff_rsl_rl_ppo.py` | PPO settings for both tasks |
| `tasks/mdp/terrain_cfg.py` | Terrain types, proportions and step heights |
| `tasks/mdp/observations.py` | Custom observation functions with NaN protection |
| `tasks/__init__.py` | Registers the two Gym environment IDs |
| `scripts/rsl_rl/train.py` | Training entry point |
| `scripts/rsl_rl/play.py` | Replay and evaluation entry point |
| `scripts/zero_agent.py` | Zero-action baseline for checking that the simulation is stable |
| [`archived/`](https://github.com/unnc-aim/Control-Quadruped-Isaaclab-Training/tree/master/archived) | Old versions kept for reference, not used by the current project |

## Good to know

- The policy outputs 12 joint position offsets from the default pose, scaled by 0.5 rad. Simulated PD control uses Kp 80 Nm/rad and Kd 2.0 Nm·s/rad on every joint.
- Observations are about 48 values on flat ground and about 217 on rough ground, which adds a 13 x 13 height scan at 0.2 m spacing. A flat policy therefore cannot be used directly in the rough ground task.
- Stated training time on an RTX 4090 with 4096 environments: 1.5 to 2 hours for 3000 flat iterations, 4 to 6 hours for 5000 rough ground iterations. No walking speed or success rate is given.
- Mass randomization and random pushes are commented out by default, and friction randomization is also listed as something to enable. To make transfer to a real robot more robust, the README advises enabling them one at a time, friction first.
- The policy input includes base linear velocity, and the rough ground task needs a height scan. The README does not explain how a real robot would measure either, and it has no export or deployment steps.
- The commands call `isaactrain.py` and `isaacplay.py`, but the documented scripts are `train.py` and `play.py`. The README does not explain the difference; they may be local shortcuts, so you may need Isaac Lab's own launcher.
- The README has no guide for other robots. Expect to replace the USD model and `Mastiff_CFG.py`, then check body names such as `Body_v1`, the 0.65 m target body height, the reward weights and the 12-joint assumption.
- A `std >= 0.0` error means NaN values from an unstable simulation: check joint stiffness and damping. Out of GPU memory: lower `num_envs`. Robot only hops: set `track_lin_vel_xy_exp` to 2.0 or more and the `feet_air_time` threshold below 0.5 s.
- No license is stated, so ask the team before reusing the code or robot model. The README is dated March 2026, while the repository last changed on 2026-07-30, so details may differ from the code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
