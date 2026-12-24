# RMUA2026-re: reverse-engineering notes and map data for the RMUA 2026 drone simulator

<!-- source: https://github.com/voicepeak/RMUA2026-re -->
<!-- section: autonomy/simulation -->
<!-- about: Unofficial analysis of the RMUA 2026 drone simulator 12.0.0.5, with gate and route CSVs for 12 maps, seed effects, ROS control topics and training notes. -->

Unofficial study of RoboMaster's official autonomous drone (RMUA) simulator, version 12.0.0.5, which is built on Unreal Engine 4.27 and AirSim. It holds documents, CSV map data, decompiled code and experiment logs for teams training flight policies. It is not a simulator or a flight controller, and official scoring is not covered.

[Repository](https://github.com/voicepeak/RMUA2026-re) · Python · 2026 · license: not stated · last change 2026-11-05

## What you need

- Official simulator package `simulator_12.0.0.5.zip`, about 2.0 GB, downloaded separately
- About 4.3 GB for unpacked assets, plus about 2.4 GB for JSON exports of all 12 maps
- Windows PowerShell for the download script; Linux or WSL for the map export scripts
- Python 3
- repak, UAssetAPI and Ghidra to repeat the unpacking and decompiling
- ROS, to control the simulator through its AirSim bridge (`libairsimros.so`)

## Build and run

1. To use only the data, open the CSV files in `artifacts/tables/`. No simulator or build is needed.
2. To repeat the analysis, download and check the simulator: `powershell -ExecutionPolicy Bypass -File repro\download_simulator.ps1`
3. Unpack it: `tar -xf D:\RMUA2026-re\simulator_12.0.0.5.zip -C D:\RMUA2026-re\sim`
4. Follow `docs/07_reproduction.md` for the repak, UAssetAPI and Ghidra steps.
5. Change the hard-coded `D:\RMUA2026-re` paths in the scripts to match your computer.
6. Rebuild the map data on Linux or WSL: run `scripts/extract_all_maps.sh`, then `python3 scripts/combine_maps.py` and `python3 scripts/export_map_tables.py`. The README starts the `.sh` file with `python3`, which looks like a mistake.
7. For training, start the simulator with `run_simulator_offscreen.sh` or `-RenderOffscreen`, and remove unused cameras from `settings.json` to cut rendering load.
8. Control the drone through `/airsim_node/drone_1/rotor_pwm_cmd` (4 PWM channels) or the velocity topics. Reset an episode with the `/airsim_node/reset` service.

## Where things are

| Path | What is there |
|---|---|
| [`artifacts/tables/`](https://github.com/voicepeak/RMUA2026-re/tree/main/artifacts/tables) | CSV files: `gates.csv` (world position, yaw, scale), `routes.csv` (spline points), `factories.csv`, `ports.csv`, `check_ports.csv` |
| [`artifacts/maps/maps_summary_all.json`](https://github.com/voicepeak/RMUA2026-re/blob/main/artifacts/maps/maps_summary_all.json) | Structured summary of all 12 maps: routes, gates, factories, ports, spline points |
| [`docs/15_seed_dependency_matrix.md`](https://github.com/voicepeak/RMUA2026-re/blob/main/docs/15_seed_dependency_matrix.md) | Table of what the seed changes: gates, trees, vehicles, line obstacles, wind |
| [`docs/03_seed_config_game_logic.md`](https://github.com/voicepeak/RMUA2026-re/blob/main/docs/03_seed_config_game_logic.md) | Seed, the 7 GameConfig fields, timers, state machine, internal Score |
| [`docs/04_ros_interface.md`](https://github.com/voicepeak/RMUA2026-re/blob/main/docs/04_ros_interface.md) | ROS topics, services, control modes and sensors |
| [`docs/05_airsim_dynamics.md`](https://github.com/voicepeak/RMUA2026-re/blob/main/docs/05_airsim_dynamics.md) | AirSim flight controller and physics, vehicle parameters, noise |
| [`docs/10_drl_training_notes.md`](https://github.com/voicepeak/RMUA2026-re/blob/main/docs/10_drl_training_notes.md) | Reinforcement learning notes: training signals, rewards, parallel runs |
| [`docs/16_headless_requirements.md`](https://github.com/voicepeak/RMUA2026-re/blob/main/docs/16_headless_requirements.md) | Tested limits of running without rendering, and needs for many parallel instances |
| [`docs/20_final_acceptance.md`](https://github.com/voicepeak/RMUA2026-re/blob/main/docs/20_final_acceptance.md) | What is done, partial or blocked, and known limits |
| [`docs/07_reproduction.md`](https://github.com/voicepeak/RMUA2026-re/blob/main/docs/07_reproduction.md) | Full steps to download, unpack, parse, decompile and regenerate the data |
| [`artifacts/configs/`](https://github.com/voicepeak/RMUA2026-re/tree/main/artifacts/configs) | Simulator settings: GameConfig, ROSConfig, engine and AirSim files |
| [`experiments/`](https://github.com/voicepeak/RMUA2026-re/tree/main/experiments) | Test logs, including benchmarks with 4 and 8 simulator containers; at least 5,791 files |

## Good to know

- Each of the 12 maps has 12 route segments and 12 gates. The gate layout is the same on all maps, only rotated and shifted, although a later README section calls OL2 to OL12 different layouts. The route order on OL1 differs from OL2 to OL12.
- The seed (default 1) changes random trees, vehicles, line obstacles and outdoor wind. It does not move gates or select the map. The simulator opens map OL1 by default; other maps need a changed map URL or launch argument.
- `GameConfig.json` accepts 7 true/false fields, such as `IgnoreOverTime`, `IgnoreWind` and `IgnoreAllHitCollision`. The author says to use them only for data collection and training, not to fake official results.
- The internal Score is a counter that goes up when the route segment state changes. The official referee score is not in the client, so this repository cannot confirm the final scoring formula.
- In the author's tests, 4 parallel instances finished two 300 s runs. Tests with 6 and 8 instances each had one segmentation fault (SIGSEGV). The author plans for 4 instances.
- ROS node and topic names are fixed, so instances on one ROS master conflict. Give each instance its own container and ROS master.
- World coordinates in `routes.csv` are calculated from component position and rotation, and leave out scale. The README suggests checking them against `initial_pose` or `pose_gt` in the simulator. Gate opening size was not measured.
- The README refers to `scripts/` and `repro/`. The file list used for this note stops at 6,000 files, before it would reach those names, so their contents were not checked. Confirm they exist before planning to repeat the analysis.
- No license is stated. The repository also contains files extracted from the official simulator. Findings apply to version 12.0.0.5 and may not hold for other releases.

## Known problems and fixes

- **Which routes make up each official stage of the RMUA 2026 simulator?** Going 1 to 3 is stage 1, then shuttle legs to 5, 8, 12, 10, 7. Each stage is the previous end route flown back plus the next route out. Stage 1 = spline0 + reverse(spline2) in route_1_3.yaml. Older 1_1+2_1 proxy results are void. ([issue 2](https://github.com/voicepeak/RMUA2026-re/issues/2))
- **How many scoring gates does stage 1 have (OL1 map, seed 123)?** Runtime audit saw 33 + 30 = 63 scoring components, index order 32 to 0, then 0 to 29. The 12 named *_Gate actors and 10 vision gates are not the scoring count. Gate opening size and the official stage 2 transition are still unverified. ([issue 2](https://github.com/voicepeak/RMUA2026-re/issues/2))
- **Can /rmua/controller/events be used as the official score or gate sequence?** No. route_follower publishes it from its own gate chain, so it is controller diagnostics only. /airsim_node/custom_msgs was not seen in the topic list at rest or in periodic sampling during a flight, though a short-lived publisher could be missed. ([issue 2](https://github.com/voicepeak/RMUA2026-re/issues/2))
- **Is the hub section of route_1_3.yaml official geometry?** No. route_1_3 has 269 points: 101 + 101 match the official splines, and the 67 between them are a Bezier connector generated by connect_routes in splines_to_yaml.py. Do not treat the connector as verified. ([issue 2](https://github.com/voicepeak/RMUA2026-re/issues/2))
- **route_follower reports some gates as MISSED at about 10 m/s** The author blames the default 1.5 m gate tolerance and uses the run only as a smoke test, not as a result. ([issue 2](https://github.com/voicepeak/RMUA2026-re/issues/2))
- **rmua_noetic container has an NVML driver mismatch** Rebuilding the container from the rmua/noetic-xal:latest image got GPU, ROS and the official simulator working on Ubuntu 22.04 with an RTX 3060 Laptop 6 GB. ([issue 2](https://github.com/voicepeak/RMUA2026-re/issues/2))
- **How do you use the audited stage 1 training environment, and what are its limits?** Set SimFastConfig(track_mode="stage1_audited"). The default is still the old proxy, and the training CLI is not connected to the new mode. OL1 stage 1 only. Obstacles are off unless stage1_enable_obstacles=True. Gate sizes and hub path are approximations. ([issue 2](https://github.com/voicepeak/RMUA2026-re/issues/2))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
