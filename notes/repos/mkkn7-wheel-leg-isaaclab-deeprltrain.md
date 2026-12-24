# wheel_leg_isaaclab_deeprltrain: RL training for a RMUC wheel-legged infantry in Isaac Lab

<!-- source: https://github.com/MKKN7/wheel_leg_isaaclab_deeprltrain -->
<!-- section: autonomy/learning -->
<!-- about: Isaac Lab RL training for a closed-chain wheel-legged RMUC infantry, with MuJoCo checks and a C actuator core that lacks ONNX and CAN; no real-robot results shown. -->

Reinforcement learning training code by MKKN7 for a closed-chain, parallel-leg, wheel-legged RMUC infantry robot. It covers Isaac Lab training, MuJoCo sim2sim checks and a small C actuator core for the real robot. The C core does not run the ONNX policy or read CAN, and the README shows no real-robot results.

[Repository](https://github.com/MKKN7/wheel_leg_isaaclab_deeprltrain) · Python · license: not stated · last change 2026-11-09

## What you need

- Isaac Sim with Isaac Lab 2.x
- RSL-RL (the repository has its own runner package in `source/agent_rl`)
- Python with pip; the training example uses a CUDA GPU (`cuda:0`)
- MuJoCo for the sim2sim checks
- gcc with C11 support for the host-side test of the C core
- Wheel motors: RM3508 with C620 ESC and 268:17 gearbox
- Leg motors: DM-J8009P (9:1)
- Gas springs assisting the legs

## Build and run

1. Install Isaac Sim and Isaac Lab 2.x first. Run all later commands from the repository root, because `env.py` depends on the `scripts.utils` path.
2. Install the three packages: `python -m pip install -e source/agent_world`, then the same command for `source/agent_tasks` and `source/agent_rl`.
3. View the robot: `python scripts/view_robot.py --task=Robotics-RMUC-WheelLeg-Command-v0 --num_envs=1 --device=cpu`
4. Train: `python scripts/rsl_rl/train.py --task=Robotics-RMUC-WheelLeg-Command-v0 --num_envs=128 --max_iterations=2000 --device=cuda:0 --headless`
5. Drive a trained policy by keyboard: `python scripts/rsl_rl/play.py --task=Robotics-RMUC-WheelLeg-Command-v0 --num_envs=1 --checkpoint=<model.pt> --keyboard`
6. Check the policy in MuJoCo with `run_mujoco_probe.py`. Policy, damping and gas spring parameters must be given explicitly; the README does not list the arguments.
7. Test the C core on a PC: compile `sim2real_RL/deploy/rmuc_low_level.c` with `tests/test_rmuc_low_level.c` using `gcc -std=c11` and `-lm`, then run the binary. The README has the full command.

## Where things are

| Path | What is there |
|---|---|
| `configs/rmuc_wheel_leg.yaml` | Main training configuration |
| `configs/rmuc_hardware_target.yaml` | Hardware target values for the real robot |
| `source/agent_world/` | Robot asset and USD model, actuator models (including M3508), height-field terrains |
| `source/agent_tasks/agent_tasks/direct/rmuc_wheel_leg/` | RMUC environment: configuration, passive losses, gas spring, recovery |
| `source/agent_tasks/agent_tasks/manager/` | Observations, rewards, events and curriculum |
| `source/agent_rl/` | RL algorithms and runner based on RSL-RL |
| `scripts/rsl_rl/` | `train.py` and `play.py` entry points |
| `sim2real_RL/sim2sim/` | MuJoCo checks of interface, topology, leg PD and gas spring |
| `sim2real_RL/deploy/` | Portable C actuator core, `rmuc_low_level.c/h` |
| [`tests/`](https://github.com/MKKN7/wheel_leg_isaaclab_deeprltrain/tree/main/tests) | Unit tests, including the C core test |
| [`docs/`](https://github.com/MKKN7/wheel_leg_isaaclab_deeprltrain/tree/main/docs) | RMUC interface contract and migration progress documents |
| [`THIRD_PARTY_NOTICES.md`](https://github.com/MKKN7/wheel_leg_isaaclab_deeprltrain/blob/main/THIRD_PARTY_NOTICES.md) | Third-party notices; read before reusing code |

## Good to know

- The policy is end to end: 25 observations in, 6 actions out (4 leg positions and 2 wheel torques). It runs every 8 ms, with leg PD at 2 ms and physics at 1 ms.
- Wheels use direct torque control, not a speed loop. The action is scaled by 5.5 N·m and clipped to ±5.5 N·m peak, every 1 ms in the C core. 3 N·m is only a continuous thermal reference, not a limit in the C formula.
- Leg control is PD with Kp 60, Kd 2 and a ±40 N·m limit. Each gas spring is modeled as a constant -10.775 N·m at the leg output, with an equal reaction on the body.
- Wheel feedback damping has not been identified and is currently 0; deployment must fully compensate using the training value. Viscous loss (0.002 N·m·s/rad) and Coulomb loss (0.001 N·m) are applied after the torque limit.
- The C core only turns policy actions into motor torque commands. You must add ONNX inference, CAN communication and the rest of the robot firmware yourself.
- The MuJoCo model `rmuc_peak55.xml` was compared with the USD model: mass, center of mass, inertia and joint axes of 39 rigid bodies, plus four closed chains. The README gives an ONNX to TorchScript error of about 1e-7.
- The README gives no training time, GPU memory need, reward curves, walking performance or real-robot test. It does not mention a pretrained policy.
- For another robot, expect to replace the USD and MuJoCo models, motor limits, gear ratios, leg PD gains, gas spring torque and the constants in the C core.
- No license is stated for the repository. The team and season are not named.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
