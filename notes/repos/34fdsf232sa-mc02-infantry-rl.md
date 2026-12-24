# MC02-Infantry-RL: wheel-legged balancing infantry URDF, MuJoCo sim and PPO training

<!-- source: https://github.com/34fdsf232sa/MC02-Infantry-RL -->
<!-- section: autonomy/learning -->
<!-- about: Wheel-legged balancing infantry URDFs, MuJoCo 3.4 five-terrain PPO training and an ONNX policy for RDK X5; 38 of 40 simulated runs passed without gas springs. -->

URDF models, MuJoCo simulation, PPO training code and trained policies for a wheel-legged balancing infantry, kept as the `rl` submodule of the MC02-Infantry repository. Covers the full robot and the bare chassis. Results are simulation only; the README reports no test on the real robot. Team not stated.

[Repository](https://github.com/34fdsf232sa/MC02-Infantry-RL) · Python · license: not stated · last change 2026-12-17

## What you need

- MuJoCo 3.4
- Python; the README gives no version or package list
- CUDA GPU for the documented training command (`--device cuda`, 1024 environments, 12 threads)
- ROS 2 and RViz for the URDF packages; distribution not stated
- RDK X5 onboard computer for the ONNX policy
- 4 Xiaomi first-generation CyberDog hip motors, 24 V rated, 32.0 N·m peak, 220 rpm maximum
- 2 DJI M3508 wheel motors with a 15.8:1 open-source gearbox (described as HKUST, 26)
- 6-inch pneumatic tires, 0.075 m radius
- Git LFS, only for 3 original RViz CAD meshes over 50 MB each

## Build and run

1. Clone the repository. Simulation and inference work without Git LFS; LFS is needed only for the 3 large RViz meshes.
2. Run `cd balance_full_vehicle_description`.
3. Generate the terrain scene with `python simulation/scene_generator_full.py`.
4. Start `training/train_full_vehicle.py` with `--model simulation/balance_full_multiscene.xml --out runs/v4_20guide_wheels_6dof --device cuda`.
5. To continue from the supplied checkpoint, add `--resume training_results_full_vehicle/best.pt`.
6. Add the documented settings: `--num-envs 1024 --threads 12 --horizon 32 --minibatch 8192 --epochs 8 --steps 38000000`.
7. Add the model options: `--gas-spring-force 0.0 --hip-span 0.35 --arch history_encoder --symmetry-aug --aux-world-model`.
8. The README also sets `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1` before `python -u`. That prefix is Bash syntax.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/34fdsf232sa/MC02-Infantry-RL/blob/main/README.md) | Robot parameters, test results and the training command |
| [`balance_full_vehicle_description/`](https://github.com/34fdsf232sa/MC02-Infantry-RL/tree/main/balance_full_vehicle_description) | Full-robot ROS 2 URDF (17 links plus 6 guide wheel axles), MuJoCo simulation and training code |
| `balance_full_vehicle_description/simulation/scene_generator_full.py` | Script to run before training; generates the scene |
| `balance_full_vehicle_description/training/train_full_vehicle.py` | Training entry point |
| `balance_full_vehicle_description/training_results_full_vehicle/` | `actor_best.onnx`, `actor_best.jit.pt` and the resumable `best.pt` (6.22 MB) |
| `balance_full_vehicle_description/live_gui_assets/` | JupyterLab live monitoring panel for MuJoCo |
| [`balance_chassis_description/`](https://github.com/34fdsf232sa/MC02-Infantry-RL/tree/main/balance_chassis_description) | 15-link chassis URDF, RViz joint slider node, standing and multi-terrain baseline training |
| `docs/guide_wheels_cad_spec.md` | Guide wheel CAD and physics specification |
| `docs/training_strategy_log.md` | Training log |
| `docs/opensource_rl_benchmarks.md` | Comparison with other open-source RL projects |
| [`deploy/`](https://github.com/34fdsf232sa/MC02-Infantry-RL/tree/main/deploy) | Not described in the README; the name suggests deployment files |
| [`recovery/`](https://github.com/34fdsf232sa/MC02-Infantry-RL/tree/main/recovery) | Not described in the README |

## Good to know

- The best checkpoint (update 960, 31,457,280 steps) passed 38 of 40 blind simulated runs with full randomization; a 3-second stall counted as failure. Flat, slopes and mixed 100%, rough 88.9%, steps 87.5%.
- In those 40 runs, mean survival was 9.80 s of 10.00 s, mean speed error 0.1045 m/s and height error 2.74 cm.
- No gas springs are modeled (0 N), so the 4 hip motors carry all balancing and climbing loads. Simulated torque is capped at 26.0 N·m per hip motor and 4.2 N·m per wheel.
- 20 passive guide wheels on 6 free-spinning axles help the chassis clear obstacles: 4 of 40 mm and 16 of 30 mm diameter. Modeled robot mass is 15.971 kg.
- Physics runs at 500 Hz and the policy at 50 Hz. The policy takes 145 inputs (29 body and gimbal observations over 5 frames) and gives 6 outputs: 4 hips and 2 wheels.
- The README has no install steps, dependency list, playback command or RDK X5 deployment steps. Check `deploy/` before planning real-robot use.
- For another robot, expect to replace the URDF, meshes, masses, motor limits and wheel radius, then retrain. The supplied policy is trained for this geometry.
- The full 815 MB checkpoint with world model and optimizer is in GitHub Release `v4-6dof-champ`, with an earlier v3.4 version without guide wheels (listed at 97.5%) and SHA-256 checksums.
- No license is stated, so reuse terms are unclear; ask the author before reusing code or models.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
