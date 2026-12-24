# Code tour: SE3 wheel-legged RL training in MJLab (PPO), 3SE Competitive Robotics Team, season 2027

<!-- source: https://github.com/3SE-Competitive-Robotics-Team/se3_rl -->
<!-- section: autonomy/learning -->
<!-- about: PPO training code in MJLab for a 6-DOF wheel-legged robot with serial legs, with flat, rough, jump and crawl tasks, ONNX export and MuJoCo checks. -->

Trains PPO policies for a 6-DOF wheel-legged robot with serial legs on a Linux PC with an NVIDIA GPU, then exports ONNX files for checks in CPU MuJoCo. Has flat, rough, jump, crawl and wheeled-dog tasks. Last commit shown is 2026-10-20. The policy runtime is in the `se3-sim2x` submodule.

[Repository](https://github.com/3SE-Competitive-Robotics-Team/se3_rl) · 3SE (Southeast University) · 2027 · license: not stated · commit `35bc52d` of 2026-10-20 · [README notes](../repos/3se-competitive-robotics-team-se3-rl.md)

## How it runs

1. Start: `uv run se3-train <task id>` runs `main()` in `src/se3_train/cli.py`. It sets Weights & Biases (W&B) defaults and calls `mjlab.scripts.train.main`.
2. Registration: importing `src/se3_train/__init__.py` calls `register_all_tasks()` in `src/se3_train/tasks/__init__.py`, which registers the rough, flat, jump_mimic, wheel_dog and crawl tasks with MJLab.
3. Robot: `get_serialleg_closedchain_cfg()` in `src/se3_train/robot_cfg.py` loads the MJCF, deletes its `floor` geom so MJLab supplies the terrain, and adds motor models with torque-speed limits from `src/se3_shared/motor.py`.
4. Commands: `VelocityHeightCommandTerm` in `src/se3_train/mdp/commands.py` samples forward speed, yaw rate, pitch, roll and body height. A set share of robots gets a stand-still command.
5. Actions: the policy runs at 50 Hz (`sim_dt` 0.005 s x 4). `SerialLegDelayedAction` in `src/se3_train/mdp/actions.py` clips and delays its 6 outputs, then makes 4 leg-rod position targets and 2 wheel speed targets.
6. Wheel motors: with a lag range set (Rough default), `LaggedDcMotorActuator` in `src/se3_train/actuators.py` adds first-order lag to wheel torque. Comments say training with 5 to 15 ms lag stopped an 8 Hz standing oscillation on the real robot.
7. Learning signals: each task folder sets rewards, terminations and curricula. In `src/se3_train/tasks/crawl/curriculums.py`, flat-ground crawl speed rises only after the guide wheels carry enough weight.
8. Training: `src/se3_train/runner.py` and `src/se3_train/ppo.py` hold the PPO side (source not shown). `src/se3_train/async_logging.py` batches GPU-to-CPU log copies at the end of each iteration.
9. Export: ONNX files with robot and control metadata go to `logs/rsl_rl/<task_name>/<run_id>/onnx/`. `src/se3_train/onnx_metadata.py` handles the metadata (source not shown).
10. Check: `scripts/run_sim2x.sh` serves a browser viewer, usually at `http://127.0.0.1:8080/`. `Episode` in `src/se3_tools/bench/sim.py` runs one ONNX policy in MuJoCo with optional mass, friction, gain and delay errors.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/3SE-Competitive-Robotics-Team/se3_rl/blob/35bc52dbb0dcbed41499946b93bc2c6babf71018/README.md) | Setup with `uv`, the smoke test, training and viewer commands, and links to the docs (Chinese) |
| [`docs/how_to_start.md`](https://github.com/3SE-Competitive-Robotics-Team/se3_rl/blob/35bc52dbb0dcbed41499946b93bc2c6babf71018/docs/how_to_start.md) | Beginner guide; `docs/train.md` and `docs/task_architecture.md` follow it (contents not shown here) |
| [`src/se3_shared/robot.py`](https://github.com/3SE-Competitive-Robotics-Team/se3_rl/blob/35bc52dbb0dcbed41499946b93bc2c6babf71018/src/se3_shared/robot.py) | Joint order, default pose, gains, action scales and timing in `RobotConfig`, `Joint` and `JointGroup` |
| [`src/se3_shared/motor.py`](https://github.com/3SE-Competitive-Robotics-Team/se3_rl/blob/35bc52dbb0dcbed41499946b93bc2c6babf71018/src/se3_shared/motor.py) | `MotorSpec` plus data for the DM8009P leg motor and the M3508 wheel motor at 14:1 |
| [`src/se3_shared/fourbar.py`](https://github.com/3SE-Competitive-Robotics-Team/se3_rl/blob/35bc52dbb0dcbed41499946b93bc2c6babf71018/src/se3_shared/fourbar.py) | Conversion between motor rod angles, knee angles and wheel position (source not shown) |
| [`src/se3_shared/leg_policy.py`](https://github.com/3SE-Competitive-Robotics-Team/se3_rl/blob/35bc52dbb0dcbed41499946b93bc2c6babf71018/src/se3_shared/leg_policy.py) | Leg angle observations and position errors that handle angle wrap, in NumPy and Torch |
| [`src/se3_train/robot_cfg.py`](https://github.com/3SE-Competitive-Robotics-Team/se3_rl/blob/35bc52dbb0dcbed41499946b93bc2c6babf71018/src/se3_train/robot_cfg.py) | Builds the training robot from the MJCF, with options for gains, torque limits, guide wheels and wheel lag |
| [`src/se3_train/mdp/`](https://github.com/3SE-Competitive-Robotics-Team/se3_rl/tree/35bc52dbb0dcbed41499946b93bc2c6babf71018/src/se3_train/mdp) | Shared actions, commands, observations, rewards, events, curricula and terminations |
| [`src/se3_train/tasks/flat/`](https://github.com/3SE-Competitive-Robotics-Team/se3_rl/tree/35bc52dbb0dcbed41499946b93bc2c6babf71018/src/se3_train/tasks/flat) | Baseline task `SE3-WheelLegged-Flat-MLP`; the crawl task is built on top of it |
| [`src/se3_train/tasks/crawl/`](https://github.com/3SE-Competitive-Robotics-Team/se3_rl/tree/35bc52dbb0dcbed41499946b93bc2c6babf71018/src/se3_train/tasks/crawl) | Best-documented example task: moving with the body resting on 6 passive guide wheels, on flat ground and slopes |
| [`src/se3_train/tasks/rough/`](https://github.com/3SE-Competitive-Robotics-Team/se3_rl/tree/35bc52dbb0dcbed41499946b93bc2c6babf71018/src/se3_train/tasks/rough) | Rough terrain and stairs task `SE3-WheelLegged-Rough` (source not shown) |
| [`src/se3_train/cts_observer.py`](https://github.com/3SE-Competitive-Robotics-Team/se3_rl/blob/35bc52dbb0dcbed41499946b93bc2c6babf71018/src/se3_train/cts_observer.py) | `CTSVxObserverModel`: teacher-student actor that estimates forward speed from 16 past frames |
| [`src/se3_train/tasks/wheel_dog/`](https://github.com/3SE-Competitive-Robotics-Team/se3_rl/tree/35bc52dbb0dcbed41499946b93bc2c6babf71018/src/se3_train/tasks/wheel_dog) | Separate 16-joint four-legged wheeled robot, with flat and blind-climb tasks |
| [`src/se3_tools/bench/`](https://github.com/3SE-Competitive-Robotics-Team/se3_rl/tree/35bc52dbb0dcbed41499946b93bc2c6babf71018/src/se3_tools/bench) | Scoring of ONNX policies in MuJoCo: test cases, scenes, metrics, figures and report |
| [`scripts/make_rmuc2027_field_scene.py`](https://github.com/3SE-Competitive-Robotics-Team/se3_rl/blob/35bc52dbb0dcbed41499946b93bc2c6babf71018/scripts/make_rmuc2027_field_scene.py) | Builds the RMUC 2027 field scene; see `docs/rmuc2027_field.md` (source not shown) |
| [`assets/robots/serialleg/`](https://github.com/3SE-Competitive-Robotics-Team/se3_rl/tree/35bc52dbb0dcbed41499946b93bc2c6babf71018/assets/robots/serialleg) | MJCF models and mesh manifests, including the training model, stair scenes and the 2027 field |

## To run it on your robot

- Robot model: replace the MJCF files in `assets/robots/serialleg/mjcf/` and the paths `_MJCF_PATH` and `GUIDE_WHEEL_MJCF_PATH` in `src/se3_train/robot_cfg.py`.
- Joint names, order and signs: edit `Joint`, `_MJCF_NAMES`, `JointGroup` and `active_rod_angle_coeffs` in `src/se3_shared/robot.py`. The leg rods are `lf0_Joint`, `l_drive_bar_Joint`, `rf0_Joint` and `r_drive_bar_Joint`.
- Leg geometry: rewrite `src/se3_shared/fourbar.py` for other linkages. Also reset `default_dof_pos`, the passive joint defaults and the rod angle limit (0 to 86.49 deg) in `src/se3_shared/robot.py`.
- Motors: edit `src/se3_shared/motor.py`. Now DM8009P at 9:1 (40 N·m peak, 20 N·m rated, 160 rpm no load) and M3508 with C620 at 14:1 (about 3.32 N·m peak, 2.21 N·m rated).
- Gains and springs: `RobotConfig` has `leg_kp` 60, `leg_kd` 3, `wheel_kd` 0.2 N·m·s/rad and `knee_gas_spring_force` 300 N. The springs are also MJCF actuators (`l_knee_gas_spring`, `r_knee_gas_spring`), so change both places.
- Wheel size: 0.06 m radius is repeated in `src/se3_train/mdp/commands.py`, in `events.py` and `rewards.py` under `src/se3_train/tasks/crawl/`, and in `src/se3_tools/bench/sim.py`. `commands.py` also has a 0.20 m half track.
- Standing height: `default_base_height` is 0.22 m in `src/se3_shared/robot.py`. The pose must match `src/se3_shared/height_default.py` and the MJCF standing keyframe; `tests/test_default_pose_balance.py` guards this.
- Main controller limits: `src/se3_train/tasks/crawl/rl_cfg.py` uses a small actor (128/64/32, about 60 KB) to fit about 600 KB of flash on an STM32H723 and a 20 ms control period. Resize it for your board.

## Worth reusing

- `src/se3_shared/motor.py`: torque-speed limits for the DM8009P and M3508 at the output shaft. Needs only NumPy.
- `src/se3_train/actuators.py`: DC motor model with a random first-order torque lag per robot. Needs MJLab, Torch and `mujoco_warp`.
- `src/se3_train/cts_observer.py`: teacher-student actor with an ONNX export that uses only the student path. Needs `rsl_rl`, `tensordict` and matching observation groups.
- `src/se3_train/async_logging.py`: delays episode log copies to the end of each iteration to avoid GPU stalls. Needs an RSL-RL logger.
- `src/se3_train/terrains/gap_ramp_facility.py`: gap plus reverse ramp terrain with adjustable difficulty, up to a 0.65 m gap and 0.35 m ramp at the reference level. Needs MJLab.
- `scripts/build_leg_coacd_collision.py`: splits link meshes into convex collision parts and writes them into an MJCF. Needs `coacd` and `trimesh`; link names are hard-coded.

## Watch out

- No license file appears in the file list and the index says the license is not stated. Ask the team before copying code or models.
- `src/se3_train/cli.py` turns W&B upload on by default and falls back to the authors' account name `luzhongjin365-se3`. Set `WANDB_ENTITY` and `WANDB_MODE` first.
- The default action delay of 4 to 6 ms rounds to exactly 1 physics step at `sim_dt` 0.005 s, so the default randomization has no effect. See `src/se3_shared/action_delay.py`; check whether your task overrides it.
- Observation sizes differ by task. `src/se3_shared/tasks/` defines 32 and 42 values, but comments give 34 for Flat and crawl, and 30 per frame for rough. Check the ONNX metadata before deploying.
- `scripts/apply_sw_collision_to_mjcf.py` overwrites the training MJCF in place. All its targets have hard-coded entries, so manifest meshes are never used, and it strips drive bar and coupler collisions made by the COACD script.
- The guide-wheel MJCF is a hand-kept copy of the main training MJCF. Any change to the main model must be repeated in `serialleg_closed_chain_v3_guide_wheels.xml`.
- `action_scale` in `RobotConfig` lists 45 rad/s for the wheels, but comments say Flat uses 15. Read the scale from the task or the ONNX metadata, not from `RobotConfig` alone.
- `scripts/build_sw_collision_envelopes.py` reads SolidWorks STL exports from `.tmp/sw_collision_raw`, which is not in the file list, and picks parts by Chinese file names.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
