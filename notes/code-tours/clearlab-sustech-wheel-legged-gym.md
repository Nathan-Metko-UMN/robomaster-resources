# Code tour: Wheel-Legged-Gym: RL training for wheel-legged robots (SUSTech CLEAR Lab, 2024)

<!-- source: https://github.com/clearlab-sustech/Wheel-Legged-Gym -->
<!-- section: autonomy/learning -->
<!-- about: Isaac Gym and PPO training code for wheel-legged balancing robots, with end-to-end and leg-length/leg-angle (VMC) tasks, playback and actor export; no real-robot code. -->

Python code that trains a balancing and driving policy for a two-wheel-legged robot with PPO in Isaac Gym Preview 4, normally on an NVIDIA GPU PC. It covers training, playback and policy export. It has no code that runs on a real robot, and the file tree shows no trained weights.

[Repository](https://github.com/clearlab-sustech/Wheel-Legged-Gym) · 2024 · license: not stated · commit `c354431` of 2024-06-19

## How it runs

1. `wheel_legged_gym/scripts/train.py` reads the arguments and calls `task_registry.make_env`. `envs/__init__.py` has registered three tasks: `wheel_legged`, `wheel_legged_vmc` and `wheel_legged_vmc_flat`.
2. `utils/task_registry.py` applies command line overrides, sets the seed, builds the simulator parameters and creates `LeggedRobot` or `LeggedRobotVMC`. The default is 4096 parallel robots.
3. `make_alg_runner` builds `OnPolicyRunner` (`rsl_rl/runners/on_policy_runner.py`), which creates the network, PPO and rollout storage. `save_cfgs` then copies the environment and config files into the log folder.
4. Each policy step, `ActorCriticSequence` (`rsl_rl/modules/actor_critic_sequence.py`) encodes 5 stacked observations of 27 values into 3 latent values. The actor takes the current 27 plus those 3 and outputs 6 actions.
5. `LeggedRobotVMC.step` (`envs/wheel_legged_vmc/wheel_legged_vmc.py`) clips the actions and runs 2 simulation steps of 5 ms, so one policy step is 10 ms. `action_fifo` adds a random delay of 0 to 10 ms.
6. In each simulation step, `leg_post_physics_step` turns joint angles into virtual leg length `L0` and angle `theta0`. `_compute_torques` then produces joint torques, which are sent to Isaac Gym.
7. `post_physics_step` in the same file updates body velocity and gravity direction, checks termination, computes rewards, resets finished robots and builds the next observations.
8. After 48 steps per robot, `PPO.update` (`rsl_rl/algorithms/ppo.py`) trains the actor and critic. A second optimizer trains the encoder so its first 3 outputs match the first 3 critic inputs, meant to be body linear velocity.
9. The runner logs to TensorBoard and saves `model_<iteration>.pt` every 100 iterations under `logs/<experiment_name>/`. Limits are 5000 iterations by default and 2000 for the flat task.
10. `wheel_legged_gym/scripts/play.py` loads the last checkpoint, exports the actor to `logs/<experiment_name>/exported/policies/policy_1.pt`, runs up to 50 robots and plots states with `utils/logger.py`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/clearlab-sustech/Wheel-Legged-Gym/blob/c354431e5633eb98d9663fa3fbe444201d2de383/README.md) | Install steps, train and play commands, task list, how to add an environment |
| [`wheel_legged_gym/envs/__init__.py`](https://github.com/clearlab-sustech/Wheel-Legged-Gym/blob/c354431e5633eb98d9663fa3fbe444201d2de383/wheel_legged_gym/envs/__init__.py) | Registers the three tasks with their environment and config classes |
| [`wheel_legged_gym/envs/base/legged_robot_config.py`](https://github.com/clearlab-sustech/Wheel-Legged-Gym/blob/c354431e5633eb98d9663fa3fbe444201d2de383/wheel_legged_gym/envs/base/legged_robot_config.py) | All default settings: observations, terrain, commands, randomization, reward scales, noise, simulator, PPO |
| [`wheel_legged_gym/envs/wheel_legged/wheel_legged_config.py`](https://github.com/clearlab-sustech/Wheel-Legged-Gym/blob/c354431e5633eb98d9663fa3fbe444201d2de383/wheel_legged_gym/envs/wheel_legged/wheel_legged_config.py) | Robot settings: URDF path, joint names and start angles, link lengths, PD gains for the end-to-end task |
| [`wheel_legged_gym/envs/wheel_legged_vmc/wheel_legged_vmc_config.py`](https://github.com/clearlab-sustech/Wheel-Legged-Gym/blob/c354431e5633eb98d9663fa3fbe444201d2de383/wheel_legged_gym/envs/wheel_legged_vmc/wheel_legged_vmc_config.py) | Leg length and leg angle gains, action scales, feedforward force |
| [`wheel_legged_gym/envs/wheel_legged_vmc/wheel_legged_vmc.py`](https://github.com/clearlab-sustech/Wheel-Legged-Gym/blob/c354431e5633eb98d9663fa3fbe444201d2de383/wheel_legged_gym/envs/wheel_legged_vmc/wheel_legged_vmc.py) | `LeggedRobotVMC`: step loop, leg kinematics, resets, observations, gain randomization |
| [`wheel_legged_gym/envs/wheel_legged_vmc_flat/wheel_legged_vmc_flat_config.py`](https://github.com/clearlab-sustech/Wheel-Legged-Gym/blob/c354431e5633eb98d9663fa3fbe444201d2de383/wheel_legged_gym/envs/wheel_legged_vmc_flat/wheel_legged_vmc_flat_config.py) | Same VMC task on a flat plane, 2000 iterations; the README lists it as the low VRAM option |
| [`wheel_legged_gym/envs/base/legged_robot.py`](https://github.com/clearlab-sustech/Wheel-Legged-Gym/blob/c354431e5633eb98d9663fa3fbe444201d2de383/wheel_legged_gym/envs/base/legged_robot.py) | Base environment class `LeggedRobot`; its source was not available for this tour |
| [`wheel_legged_gym/envs/base/base_task.py`](https://github.com/clearlab-sustech/Wheel-Legged-Gym/blob/c354431e5633eb98d9663fa3fbe444201d2de383/wheel_legged_gym/envs/base/base_task.py) | Buffers, viewer and keyboard handling (`v` toggles rendering, Escape quits) |
| [`wheel_legged_gym/scripts/train.py`](https://github.com/clearlab-sustech/Wheel-Legged-Gym/blob/c354431e5633eb98d9663fa3fbe444201d2de383/wheel_legged_gym/scripts/train.py) | Training entry point |
| [`wheel_legged_gym/scripts/play.py`](https://github.com/clearlab-sustech/Wheel-Legged-Gym/blob/c354431e5633eb98d9663fa3fbe444201d2de383/wheel_legged_gym/scripts/play.py) | Playback, policy export, scripted speed test and plots |
| [`wheel_legged_gym/utils/helpers.py`](https://github.com/clearlab-sustech/Wheel-Legged-Gym/blob/c354431e5633eb98d9663fa3fbe444201d2de383/wheel_legged_gym/utils/helpers.py) | Command line arguments, checkpoint lookup, `export_policy_as_jit` |
| [`wheel_legged_gym/utils/terrain.py`](https://github.com/clearlab-sustech/Wheel-Legged-Gym/blob/c354431e5633eb98d9663fa3fbe444201d2de383/wheel_legged_gym/utils/terrain.py) | Generates flat, slope, rough slope, stair and obstacle terrain by difficulty |
| [`wheel_legged_gym/rsl_rl/modules/actor_critic_sequence.py`](https://github.com/clearlab-sustech/Wheel-Legged-Gym/blob/c354431e5633eb98d9663fa3fbe444201d2de383/wheel_legged_gym/rsl_rl/modules/actor_critic_sequence.py) | Default network: history encoder, actor and critic |
| [`wheel_legged_gym/rsl_rl/algorithms/ppo.py`](https://github.com/clearlab-sustech/Wheel-Legged-Gym/blob/c354431e5633eb98d9663fa3fbe444201d2de383/wheel_legged_gym/rsl_rl/algorithms/ppo.py) | PPO update plus the separate encoder update |
| [`resources/robots/wl/`](https://github.com/clearlab-sustech/Wheel-Legged-Gym/tree/c354431e5633eb98d9663fa3fbe444201d2de383/resources/robots/wl) | Robot model `urdf/wl.urdf` with ROS launch files for RViz and Gazebo |

## To run it on your robot

- Robot model: add your URDF under `resources/robots/` and set `asset.file` in `wheel_legged_config.py`. Update `penalize_contacts_on` (`lf`, `rf`, `base`) and `terminate_after_contacts_on` (`base`) to your body names.
- Leg size: set `asset.offset` (0.054 m), `l1` (0.15 m) and `l2` (0.25 m) in `wheel_legged_config.py`. `forward_kinematics` uses them for leg length and angle.
- Joint names and start pose: edit `default_joint_angles` in `wheel_legged_config.py`. Gains match by the name parts `f0`, `f1` and `wheel`. The start height is 0.25 m.
- Joint order and signs: `leg_post_physics_step` in `wheel_legged_vmc.py` reads joints 0 and 1 as the left leg and 3 and 4 as the right leg with flipped signs, and adds pi/2 to the second joint. Change this if your URDF differs.
- Leg gains in `wheel_legged_vmc_config.py`: `kp_theta` 50 N*m/rad, `kd_theta` 3 N*m*s/rad, `kp_l0` 900 N/m, `kd_l0` 20 N*s/m. Set `feedforward_force` (40 N) for your robot's weight and `l0_offset` (0.175) for its leg length.
- Commands and height in `legged_robot_config.py`: speed starts at +/-1.0 m/s with curriculum caps of 2.5 and 1.5, body height range is 0.1 to 0.25 m, and `base_height_target` is 0.18.
- Randomization in `legged_robot_config.py`: added mass -2 to +3 kg, center of mass offset 0.05 m, friction 0.1 to 2.0, delay 0 to 10 ms, pushes up to 2.0 m/s every 7 s. Match these to your robot's weight and motor delay.
- Real robot: you must write the inference code. It has to rebuild the 27 scaled observations in the same order, keep the 5-step history, run encoder and actor every 10 ms, and map leg force and torque to your real linkage.

## Worth reusing

- `forward_kinematics` in `wheel_legged_vmc.py`: leg length and angle from two joint angles. It needs only PyTorch and three link sizes.
- `ActorCriticSequence` with the encoder update in `ppo.py`: estimates body velocity from observation history. It depends on `rollout_storage.py` for the history data.
- The `domain_rand` block in `legged_robot_config.py`: a starting list of what to randomize. The ranges are plain numbers that you can copy to another simulator and tune for your robot.
- `action_fifo` and `action_delay_idx` in `wheel_legged_vmc.py`: per-robot random action delay, simple to copy into another PyTorch environment.
- `utils/terrain.py`: terrain grid with rising difficulty. It depends on `isaacgym.terrain_utils`, NumPy and SciPy.
- The speed error integral in `play.py` (`CoM_offset_compensate`): corrects steady speed error from a center of mass offset. It is limited to +/-0.5 m/s and needs a speed estimate.

## Watch out

- `export_policy_as_jit` saves only the actor. With the default network, `policy_1.pt` expects 27 observations plus 3 latent values, and the encoder that makes those 3 is not exported. Export the encoder from the checkpoint as well.
- Always pass `--task`. The default in `helpers.py` is `anymal_c_flat`, which is not registered here, so `make_env` raises `ValueError`.
- `make_alg_runner` uses `os.mkdir` for `logs/<experiment_name>`, which fails if `logs/` does not exist. The file tree shows no such folder, so create `logs/` in the repository root before the first run.
- The README allows Python 3.6, but the `rsl_rl` files use `from __future__ import annotations`, which needs 3.7 or later. Use 3.8. `setup.py` also pins `numpy<1.20.0` and does not list PyTorch or SciPy.
- `tests/test_env.py` unpacks 5 values from `env.step`, but the VMC tasks return 6, so it fails there. Playback and `--resume` pick the last run by folder name (`Jun19_...`), not by date, so pass `--load_run` after a month change.
- Two options look broken: `ActorCriticRecurrent` (its batch generator yields 11 items, `PPO.update` expects 12) and `terrain.selected` (`selected_terrain` reads `self.vertical_scale`, which is never set).
- `play.py` turns off noise, pushes and most randomization, and commands 2.5 m/s forward from step 200 to 600. Smooth playback does not show the policy is ready for hardware. It also logs robot 21, so keep at least 22 robots.
- This tour did not see `legged_robot.py`, the URDF, or the middle of `wheel_legged_vmc.py`, where `_compute_torques` should be. Check the action order, torque limits and rewards in those files. `setup.py` states BSD-3-Clause.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
