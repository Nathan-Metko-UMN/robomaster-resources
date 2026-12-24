# wheel_leg_robot_work: wheel-legged robot navigation in MuJoCo with PPO, RM2026 field

<!-- source: https://github.com/w1731331226-code/wheel_leg_robot_work -->
<!-- section: autonomy/learning -->
<!-- about: MuJoCo simulation of a five-bar wheel-legged robot that drives and jumps across the RM2026 field, using PPO for skill choice and classical control for balance. -->

MuJoCo simulation of a five-bar wheel-legged robot that drives and jumps between a start and goal on a RoboMaster 2026 University Championship style field. A planner picks the route, PPO picks skills and speeds, and classical control balances. Includes source code, robot model, calibration, batch configs and frozen weights. Team not stated.

[Repository](https://github.com/w1731331226-code/wheel_leg_robot_work) · Python · 2026 · license: not stated · last change 2026-11-28

## What you need

- Linux, or Windows with WSL2 (Ubuntu)
- Python virtual environment; packages in `requirements.txt`
- MuJoCo
- Field asset package from GitHub release `batch8-v1` (separate download)
- About 16 GB RAM (from the library index, not the README)
- ROS is not needed

## Build and run

1. In WSL2 Ubuntu, clone the repository into the Linux home directory and install dependencies as described in `docs/USAGE.md`.
2. Download the field package from the `batch8-v1` release and extract it as the manual describes.
3. From the repository root, run `source .venv/bin/activate`, then `export PYTHONPATH=.:wheelleg_ppo/tools`.
4. Plan a route: `python tools/run_batch8.py plan --case 3`.
5. Run it: `python tools/run_batch8.py navigate --case 3 --output runs/fly`. Case 3 shows a ramp jump, landing and continued driving.
6. For the live window and the 15-run comparison, use the commands in `docs/USAGE.md`.

## Where things are

| Path | What is there |
|---|---|
| `docs/USAGE.md` | WSL2 installation and usage manual |
| `tools/run_batch8.py` | Entry point with `plan` and `navigate` commands |
| `config/batch8/protocol.json` | Batch 8 configuration and the five start and goal pairs |
| `config/batch8/comparison_metrics.json` | Data from the 15 final comparison runs |
| `config/batch8/final_controller_sources.json` | Source file hashes for the final comparison runs |
| [`wheelleg_ppo/`](https://github.com/w1731331226-code/wheel_leg_robot_work/tree/main/wheelleg_ppo) | Robot model subproject with its own MIT license; its `tools/` folder must be on PYTHONPATH |
| [`wheelleg_warp/`](https://github.com/w1731331226-code/wheel_leg_robot_work/tree/main/wheelleg_warp) | Second code folder; the README does not describe it |
| [`models/`](https://github.com/w1731331226-code/wheel_leg_robot_work/tree/main/models) | Models folder; contents not listed in the README |
| [`requirements.txt`](https://github.com/w1731331226-code/wheel_leg_robot_work/blob/main/requirements.txt) | Python dependencies |

## Good to know

- Control is layered. The planner compares driving and jumping passages by path length on a CAD candidate graph. PPO sets early preparation, approach speed, skill switching and some takeoff parameters.
- Classical control handles balance, leg length and wheel torque, and uses contact state to run takeoff, attitude correction in the air, landing and driving on.
- Supported tasks: point-to-point driving, ramp jumps, low-clearance tunnels, low barriers, platform jumps, bumpy road, and combinations of these.
- Final comparison, one run per route: PPO after training passed 5 of 5, fixed rules 4 of 5, PPO before training 3 of 5. All three used the same final controller and planner entry point.
- On the 4 routes that both passed, trained PPO averaged 33.27 s against 31.47 s for the rules (5.7% slower) and 303.43 J against 312.77 J of positive mechanical work (about 3.0% less).
- The evidence is narrow: five routes used during development and one action-sampling seed. The README gives no results on unseen routes.
- The 24 formal training runs scored 20 of 24. All 24 routes have a pass only after some were rerun with frozen weights, under different controller versions and conditions.
- Navigation depends on a pre-registered CAD map plus live lidar, IMU and encoder data. The README gives no hardware deployment steps, real-robot results or instructions for adapting it to another robot.
- The README names an MIT license only for the robot model subproject (`wheelleg_ppo/LICENSE`). No license is stated for the rest of the repository.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
