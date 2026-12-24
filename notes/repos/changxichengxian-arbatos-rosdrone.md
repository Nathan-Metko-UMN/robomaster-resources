# ARBATOS RMUA 2026: ROS drone flight controller for the AirSim-based simulator

<!-- source: https://github.com/Changxichengxian/ARBATOS--ROSDRONE -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: ROS drone controller for the RMUA 2026 simulator that follows a preset centerline and outputs motor PWM, with local evaluation and replay tools. -->

ROS control code, debug tools and local evaluation scripts for a simulated drone in the RMUA 2026 contest. It follows a preset centerline route and outputs four motor PWM commands. Official feedback in May 2026: it reached about 34 points along the course (probably checkpoints, not a score), then swayed and crashed.

[Repository](https://github.com/Changxichengxian/ARBATOS--ROSDRONE) · Python · 2026 · license: not stated · last change 2026-05-28

## What you need

- ROS (version not stated in the README)
- Docker, with a controller image tagged `basic_dev:latest`
- Windows with WSL and PowerShell for the documented commands; setup scripts cover Ubuntu/WSL
- Official RMUA 2026 simulator: RoboMaster/IntelligentUAVChampionshipSimulator, branch `RMUA2026-01`
- Simulator topics for GPS, IMU and LiDAR under `/airsim_node/drone_1/`

## Build and run

1. Prepare Ubuntu/WSL with the scripts in `scripts/` and read the deployment notes in `docs/`.
2. Check that the controller image exists: `docker image ls basic_dev`. The README does not give the image build command.
3. From the repository root in WSL, run a 180 s evaluation with seed 123: `tools/rmua_offline/record_eval_wsl.sh 123 180 "$(pwd)/offline_runs"`. It starts the simulator and controller, records a bag and evaluates it.
4. To set the baseline route explicitly, append `_navigation_mode:=centerline _splines_path:=/basic_dev/src/basic_dev/config/GeneratedCenterline.txt _spline_stop_index:=0`.
5. In the new folder under `offline_runs/`, check `result.json` (checkpoints, crash or stuck state), `controller.log` and `simulator.log`.
6. Replay the latest run on Windows: `powershell -ExecutionPolicy Bypass -File tools\rmua_offline\start_viewer.ps1`. Add `-RunDir offline_runs\<run>` for a specific run.
7. Before submitting, confirm the log shows `nav=centerline`, `pwm_v=24.0`, `stale_hold=0.35s` and the loaded `GeneratedCenterline.txt`.
8. After `docker save`, run `tar -xOf <image.tar> manifest.json` and check that `RepoTags` contains only `basic_dev:latest`.

## Where things are

| Path | What is there |
|---|---|
| `src/basic_dev/src/basic_dev.cpp` | ROS entry point: parameters, mission planning, state/IMU/LiDAR callbacks, PWM publishing |
| `src/basic_dev/include/basic_dev.hpp` | Default controller parameters; start here for tuning |
| `src/basic_dev/src/pwm_controller.cpp` | Position/velocity control to four motor PWM outputs |
| `src/basic_dev/src/spline_path.cpp` | Route file loader |
| `src/basic_dev/config/GeneratedCenterline.txt` | Default centerline route |
| `src/basic_dev/config/GeneratedCorridors.json` | Offline-generated corridor and route helper data |
| `tools/rmua_offline/record_eval_wsl.sh` | Main script for local simulation, recording and evaluation |
| `tools/rmua_offline/tauri_viewer/` | Windows desktop replay viewer, for local review only |
| [`docs/`](https://github.com/Changxichengxian/ARBATOS--ROSDRONE/tree/codex/architecture-refactor/docs) | Deployment and usage notes |
| [`scripts/`](https://github.com/Changxichengxian/ARBATOS--ROSDRONE/tree/codex/architecture-refactor/scripts) | Ubuntu/WSL environment setup scripts |
| [`RMUA2026_notes.md`](https://github.com/Changxichengxian/ARBATOS--ROSDRONE/blob/codex/architecture-refactor/RMUA2026_notes.md) | Project notes; contents not reviewed here |

## Good to know

- Official feedback around 2026-05-25: about 34 points reached, probably checkpoints; the README does not define them. The drone swayed more and more until it hit something. The authors plan to check speed, lateral control and attitude/PWM parameters next.
- L1 lookahead varies from 8 m to 30 m, using a blend of the last speed command and the estimated speed. It looks closer at low speed and farther at high speed.
- The default mode follows a stored route and does not track gates. To experiment with LiDAR gate tracking, pass `_navigation_mode:=centerline_then_lidar_gate _use_lidar_gate_tracking:=true`.
- Three ROS callback threads share one lock for state, IMU, goal, control and planning updates. LiDAR point cloud detection runs outside the lock so it does not block control.
- If state or IMU data goes stale, the last PWM is held for up to 0.35 s, then zero power is sent. If the drone suddenly drops on a slower server, look for stale-data and `sending zero PWM` messages in the log.
- Submitted code must not use `/airsim_node/drone_1/debug/pose_gt` or `/airsim_node/drone_1/pose`, directly or indirectly. Before submitting, check with `rg "debug/pose_gt|drone_1/pose" src/basic_dev`.
- Allowed inputs listed in the README: initial pose, end goal, GPS, IMU, LiDAR, front left and right cameras, and the wind speed sensor. The default controller uses GPS and IMU; LiDAR gate tracking is off.
- The README covers simulation only, with no real flight controller, motors or airframe. Its full WSL example contains the author's own Windows desktop path, so change it to your checkout location.
- No license is stated. Docker images, ROS bags and offline run records are not in Git, and the README does not say how to build the image.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
