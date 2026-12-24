# wheel_legged_rl: RL training for a serial-leg balancing infantry (Xuntian Yufeng, 2027)

<!-- source: https://github.com/Zerius486/wheel_legged_rl -->
<!-- section: autonomy/learning -->
<!-- about: Isaac Lab training for a 2027 serial-leg balancing infantry, with a 38,825-parameter policy exported to ONNX for STM32; no run steps or real-robot results in the README. -->

Reinforcement learning project in Isaac Sim and Isaac Lab that trains a driving, turning and leg-length policy for the Xuntian Yufeng team's 2027 serial-leg balancing infantry, with ONNX export for an STM32. The README covers network, observations, actions and rewards, but gives no commands or real-robot results.

[Repository](https://github.com/Zerius486/wheel_legged_rl) · Python · 2027 · license: BSD-3-Clause · last change 2026-12-12

## What you need

- NVIDIA Isaac Sim and Isaac Lab (versions not given in the README)
- Python; dependencies are declared in `pyproject.toml` and locked in `uv.lock`
- STM32 main controller for deployment; the load estimate assumes a 480 MHz clock, exact model not named
- STM32 toolchain that accepts ONNX opset 18, or 17 as the fallback
- Robot with 4 hip joints and 2 wheel joints whose drives run an inner PD loop
- Body angular velocity, gravity direction in the body frame, 4 hip angles and 6 joint velocities measured on the robot

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Zerius486/wheel_legged_rl/blob/master/README.md) | Network sizes, observation layout, action definition, deployment limits and reward table (Chinese) |
| [`docs/`](https://github.com/Zerius486/wheel_legged_rl/tree/master/docs) | Includes `robot_params.md`, the source of the mechanism constants used by the rewards |
| [`src/`](https://github.com/Zerius486/wheel_legged_rl/tree/master/src) | Source folder; the README cites `mdp/rewards.py` for the reward code without giving its full path |
| [`scripts/`](https://github.com/Zerius486/wheel_legged_rl/tree/master/scripts) | Scripts folder; contents not described in the README |
| [`Reference/`](https://github.com/Zerius486/wheel_legged_rl/tree/master/Reference) | Its `README.md` lists the open-source wheel-legged RL repositories and papers the project drew on |
| [`tests/`](https://github.com/Zerius486/wheel_legged_rl/tree/master/tests) | Tests folder; contents not described in the README |
| [`pyproject.toml`](https://github.com/Zerius486/wheel_legged_rl/blob/master/pyproject.toml) | Python project definition; check here for dependency versions |
| [`uv.lock`](https://github.com/Zerius486/wheel_legged_rl/blob/master/uv.lock) | Locked dependency versions |

## Good to know

- The README has no install, training, export or flashing steps. Start with `pyproject.toml` and `scripts/` to find the entry points.
- No training curves, simulation scores or real-robot tests are reported, so transfer to hardware is unproven from the README.
- The actor sees 25 values the real robot can measure. An encoder compresses the last 5 frames (50 ms at 100 Hz) into 3 values to stand in for base linear velocity, which the robot cannot measure. The critic gets extra simulation-only data and is not exported.
- The 6 actions are 4 hip position targets and 2 wheel speed targets, executed by PD loops in the motor drives. Wheel position gain must be 0, or the wheels lock at a fixed angle.
- Encoder plus actor total 38,825 parameters: 151.7 KB in fp32 or 37.9 KB in int8. One inference takes 38,400 MAC, given as about 3% of a 480 MHz clock at 100 Hz. The authors see no need to quantize fp32.
- The exported ONNX file has one input and one output, returns the mean action, and includes observation normalization, so firmware should not normalize again.
- Tracking rewards: forward speed and yaw rate (Cauchy kernel, weight 1.0 each) and leg length (Gaussian, 0.7 coarse plus 0.3 fine). Regularization terms exist but are not listed. Jumping, step climbing and fall recovery are not mentioned.
- For another robot, start from the constants in `docs/robot_params.md`, but check where the code sets them: the README does not say it reads that file. PD gains and action scales come from real-robot calibration; the README gives no values.
- License is BSD-3-Clause: reuse and modification are allowed if the copyright notice and license text are kept. The team's university is not stated.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
