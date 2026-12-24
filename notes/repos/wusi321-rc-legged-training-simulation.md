# RC_Legged_Training_Simulation: RL training for a 16-DOF wheel-legged robot, HYNova, RC2026

<!-- source: https://github.com/wusi321/RC_Legged_Training_Simulation -->
<!-- section: autonomy/learning -->
<!-- about: PPO training and MuJoCo simulation for HYNova's 16-DOF four-legged wheeled robot (RC2026), with robot model and two sample policies; the required mjlab folder is missing. -->

Reinforcement learning and MuJoCo simulation code for a four-legged robot with wheels (16 DOF, serial legs), by team HYNova of Shandong Huayu University of Technology for RC2026, not RoboMaster. Includes the robot model, three training tasks and two sample policies. Real-robot code is kept elsewhere, and the bundled mjlab folder is missing.

[Repository](https://github.com/wusi321/RC_Legged_Training_Simulation) · Python · HYNova (Shandong Huayu University of Technology) · 2026 · license: MIT (training repo and full project repo); CC BY-NC-SA 4.0 (post) · last change 2026-08-28

## What you need

- Ubuntu 22.04 or another Linux distribution
- Python 3.10 or 3.11
- NVIDIA GPU with working CUDA
- `uv` package manager
- `mjlab[cu128]`, expected as a local editable copy in `rc_mjlab/mjlab/`
- MuJoCo, PyTorch, warp-lang, pynput (versions locked in `uv.lock`)
- Pygame and a local display, or a configured remote display, for the viewers

## Build and run

1. Check that `rc_mjlab/mjlab/` exists. It is not in the file list, so you will probably have to supply a compatible mjlab copy before installing.
2. Install: `cd rc_mjlab`, then `uv sync`. If your CUDA, PyTorch or MuJoCo versions conflict with the lock file, edit the index and CUDA extra in `pyproject.toml` and sync again.
3. Check the robot model without the training framework: `uv run python mujoco_sim/run.py`.
4. Replay the sample rough-terrain policy: `uv run python sim2sim/sim2sim.py` (loads `model_rough.pt` by default).
5. Try interactive navigation with the rough and crawl policies: `uv run python sim2sim/nav_sim2sim.py`.
6. Train one task: `uv run train Robot-Flat-v0` (flat ground), `Robot-Rough-v0` (mixed obstacles) or `Robot-Crawl-v0` (slopes and low clearance).
7. Replay a policy in mjlab: `uv run play Robot-Rough-v0`.

## Where things are

| Path | What is there |
|---|---|
| [`rc_mjlab/mjcf/wheelleg.xml`](https://github.com/wusi321/RC_Legged_Training_Simulation/blob/main/rc_mjlab/mjcf/wheelleg.xml) | MJCF robot model; `scene.xml` and the STL meshes are in the same folder |
| [`rc_mjlab/src/robot/__init__.py`](https://github.com/wusi321/RC_Legged_Training_Simulation/blob/main/rc_mjlab/src/robot/__init__.py) | Registers the flat, rough and crawl tasks |
| [`rc_mjlab/src/robot/config/env_cfgs.py`](https://github.com/wusi321/RC_Legged_Training_Simulation/blob/main/rc_mjlab/src/robot/config/env_cfgs.py) | Observations, rewards, events, terrain and termination settings |
| [`rc_mjlab/src/robot/config/rl_cfg.py`](https://github.com/wusi321/RC_Legged_Training_Simulation/blob/main/rc_mjlab/src/robot/config/rl_cfg.py) | PPO network, learning rate, discount factor, KL target, iterations |
| [`rc_mjlab/src/robot/robot_cfg.py`](https://github.com/wusi321/RC_Legged_Training_Simulation/blob/main/rc_mjlab/src/robot/robot_cfg.py) | Model loading, actuators and physical settings |
| [`rc_mjlab/src/robot/mdp/rewards.py`](https://github.com/wusi321/RC_Legged_Training_Simulation/blob/main/rc_mjlab/src/robot/mdp/rewards.py) | Reward terms: speed tracking, attitude, contact, energy, action smoothness |
| [`rc_mjlab/src/robot/mdp/lowpass_actions.py`](https://github.com/wusi321/RC_Legged_Training_Simulation/blob/main/rc_mjlab/src/robot/mdp/lowpass_actions.py) | Low-pass filter and delay model for leg position and wheel speed actions |
| [`rc_mjlab/src/robot/mdp/curriculums.py`](https://github.com/wusi321/RC_Legged_Training_Simulation/blob/main/rc_mjlab/src/robot/mdp/curriculums.py) | Terrain curriculum and adaptive speed command curriculum |
| [`rc_mjlab/src/robot/terrains/competition_terrains.py`](https://github.com/wusi321/RC_Legged_Training_Simulation/blob/main/rc_mjlab/src/robot/terrains/competition_terrains.py) | Generator for contest-style obstacle terrain |
| [`rc_mjlab/sim2sim/`](https://github.com/wusi321/RC_Legged_Training_Simulation/tree/main/rc_mjlab/sim2sim) | Policy replay in plain MuJoCo, with keyboard input, logging and disturbance tools |
| [`rc_mjlab/mujoco_sim/`](https://github.com/wusi321/RC_Legged_Training_Simulation/tree/main/rc_mjlab/mujoco_sim) | Standalone kinematics, dynamics and MPC debugging tools |
| [`rc_mjlab/pyproject.toml`](https://github.com/wusi321/RC_Legged_Training_Simulation/blob/main/rc_mjlab/pyproject.toml) | Dependencies, package index and CUDA extra |

## Good to know

- The README describes a local `rc_mjlab/mjlab/` dependency, but the file list has no such folder. `uv sync` will likely fail until you add it, and the README does not say which mjlab version to use.
- The robot has four legs, each with hip abduction, hip pitch, knee and wheel joints. It is not a two-wheeled balancing infantry, so the model, rewards and sample policies do not carry over directly.
- The policy runs at 50 Hz with a 2 ms physics step. The default actor and critic networks are (512, 256, 128).
- Training randomizes friction, center of mass, encoder bias, actuator stiffness and damping, torque limits and payload mass, and adds pushes and sustained external forces to help transfer to hardware.
- No training curves, success rates or real-robot results are given. The authors say the sample policies are only for replay and interface checks, with no promise of real performance.
- For another robot, recheck the MJCF model, joint order, zero positions, directions, action scaling, observation size, control rate and actuator limits.
- The authors warn that passing simulation does not make it safe to power the robot. Lift it off the ground and confirm the emergency stop for first tests.
- ROS 2/C++ control and deployment are in a separate project, RC_Legged_Control, but the README link leads only to a GitHub profile (Dichen33). The full project is listed as github.com/zeitvex/RC_WheelLeg.
- MIT license for this package. Third-party dependencies, meshes and sample policy weights remain under their own terms, which the README does not spell out.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
