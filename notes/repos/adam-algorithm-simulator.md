# hk_sim: closed-loop auto-aim simulator for FYT2024 and sp_vision_25 (team unknown, 2026)

<!-- source: https://github.com/Adam-algorithm/simulator -->
<!-- section: autonomy/simulation -->
<!-- about: ROS 2 Jazzy simulator setup that runs the FYT2024 or sp_vision_25 auto-aim stack against moving targets in Daedalus and reports hit rate over the last 100 shots. -->

Connects the Daedalus 3D RoboMaster simulator to ROS 2 so two open-source auto-aim stacks, FYT2024 and SuperPower sp_vision_25, can detect, track, aim and fire at simulated target robots. It reports hit rate over the last 100 shots. The team behind it is not stated.

[Repository](https://github.com/Adam-algorithm/simulator) · C++ · 2026 · license: not stated · last change 2026-08-06 · **[Code tour](../code-tours/adam-algorithm-simulator.md)**

## What you need

- Ubuntu 24.04 x86_64
- ROS 2 Jazzy (desktop, cv-bridge, image-transport, tf2, foxglove-bridge)
- GPU with Vulkan support; tested on an NVIDIA RTX 4060 Laptop
- 16 GB RAM or more, 30 GB free disk or more
- Rust stable, to build Daedalus
- Sophus and g2o, built from `third_party/`
- OpenCV, Eigen, Ceres, fmt, spdlog, yaml-cpp, SuiteSparse
- SuperPower only: OpenVINO 2024.6 C++ Runtime
- SuperPower on GPU: Intel GPU or iGPU with `intel-opencl-icd` and `libze-intel-gpu1`

## Build and run

1. Place the project at `~/Desktop/hk_sim` (the path README commands use) and install the apt packages in README section 3.2, the GPU driver and Rust stable.
2. Build Sophus and g2o with CMake, installing both into `third_party/install` (full commands in README section 3.4).
3. In `sim_integration_ws/src`, recreate the links to `armor_detector`, `armor_solver`, `rm_interfaces` and `rm_utils` from `integrations/FYT2024_vision` (section 3.5).
4. Source ROS 2 Jazzy, add `third_party/install` to `CMAKE_PREFIX_PATH`, run `rosdep install`, then `colcon build --symlink-install` in `sim_integration_ws`.
5. Run `source scripts/env_sim.sh`, then in `bevy_robomaster_simulator` run `cargo build --release --no-default-features --features ros2`.
6. For SuperPower, install OpenVINO, then configure `integrations/sp_vision_25` into `build-sim` and build target `daedalus_sp_vision` (section 3.7).
7. Terminal 1: `./scripts/start_sim.sh`. Terminal 2: `./scripts/start_fyt.sh` or `./scripts/start_sp_vision.sh`, never both. Run `./scripts/stop_autoaim.sh` before switching.
8. In the Daedalus window press F5 to toggle auto-aim. Space fires manually; `./scripts/fire_once.sh` fires one shot. Check `/simulator/projectile_stats` for hits.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Adam-algorithm/simulator/blob/main/README.md) | Install, start, keyboard controls, tuning, ROS topics and troubleshooting, in Chinese |
| [`INTEGRATION.md`](https://github.com/Adam-algorithm/simulator/blob/main/INTEGRATION.md) | By its name, integration notes; its content was not read for this note |
| [`scripts/`](https://github.com/Adam-algorithm/simulator/tree/main/scripts) | Environment setup and start, stop and single-shot scripts |
| [`bevy_robomaster_simulator/`](https://github.com/Adam-algorithm/simulator/tree/main/bevy_robomaster_simulator) | Daedalus simulator, built with Rust |
| `bevy_robomaster_simulator/config.toml` | Vehicle speed and acceleration, target motion, projectile speed and cooldown |
| `integrations/FYT2024_vision/` | FYT auto-aim: armor plate detector and solver |
| `integrations/FYT2024_vision/rm_bringup/config/node_params/` | FYT detector and solver YAML parameters |
| `integrations/sp_vision_25/` | SuperPower auto-aim with the simulator program `daedalus_sp_vision` |
| `integrations/sp_vision_25/configs/demo.yaml` | Default SuperPower configuration in simulation; `sentry.yaml` loads only if passed by hand |
| `integrations/TJURM-2024/` | TJURM auto-aim source, kept but not runnable here |
| [`sim_integration_ws/`](https://github.com/Adam-algorithm/simulator/tree/main/sim_integration_ws) | ROS 2 workspace that links to the FYT packages |
| [`third_party/`](https://github.com/Adam-algorithm/simulator/tree/main/third_party) | Sophus and g2o sources |

## Good to know

- Not modeled: real camera noise, serial or CAN delay, mechanical backlash, motor current loops and air disturbance. Hit rates in simulation may not carry over to a real robot.
- The README gives no measured hit rates or frame rates. It warns that 1440x1080 images, FYT on CPU and several Foxglove panels load the CPU heavily; it suggests fewer panels, no shadows or lower capture resolution.
- Example `config.toml` values for 17 mm projectiles: speed 25.0, cooldown 0.04. Vehicle top speed is 6.0; the automatic target moves at 0.5 and spins at 1.0. The README gives no units; m/s, s and rad/s are likely.
- Most speed and target settings, FYT YAML values (about 0.25 s after saving) and SuperPower `demo.yaml` reload live. Spawn position, collision parts, and FYT model or frame settings need a restart.
- OpenVINO `device: GPU` means an Intel GPU, not NVIDIA CUDA. If GPU inference fails, set `device` to `CPU` in `demo.yaml` to check the rest of the pipeline.
- TJURM-2024 source is included but cannot run in the loop because its upstream project does not supply the required ONNX model.
- The bundled upstream projects contain local changes needed for the simulator. The README warns against `git reset --hard` or replacing these folders with fresh clones.
- If no target is detected, check that the enemy color is set to blue (`detect_color: 1` or `enemy_color: "blue"`), turn ROI off, lower the thresholds, and make sure only one stack is running.
- Install steps start from `hk_sim-source.tar.gz`, with no download location given; after cloning, check that the bundled folders are complete. No license is stated. `HANDOFF.md` is in the README's folder list but not at the top level.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
