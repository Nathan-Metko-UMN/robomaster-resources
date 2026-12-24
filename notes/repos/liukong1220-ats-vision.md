# ats_vision: auto-aim and simulator workspace, Artisans (Anhui Inst. of Info. Technology)

<!-- source: https://github.com/liukong1220/ats_vision -->
<!-- section: vision/auto-aim -->
<!-- about: Scripts, docs and pinned versions that tie the Artisans team's C++ auto-aim repo to a Rust/Bevy RoboMaster simulator; the link between the two is not finished. -->

Umbrella repository of scripts, docs and version manifests that imports two separate repos: a C++17/OpenVINO auto-aim and power rune stack (sp_vision25) and a Rust/Bevy RoboMaster simulator. The simulator is not yet connected to the vision code, so closed-loop simulation does not work yet.

[Repository](https://github.com/liukong1220/ats_vision) · Shell · Artisans (Anhui Institute of Information Technology) · license: No license for the workspace; simulator is AGPL-3.0 · last change 2026-09-08

## What you need

- Ubuntu (version not stated in the README text)
- git, cmake, build-essential, python3-vcstool
- Rust stable and Cargo (rustup), plus Bevy's Linux graphics and windowing dependencies
- OpenVINO 2024.6.0
- OpenCV, Eigen3
- fmt, spdlog, yaml-cpp, nlohmann-json
- GitHub SSH key (the simulator is imported over an SSH URL)

## Build and run

1. Install base tools: `sudo apt install -y git cmake build-essential python3-vcstool`. Install Rust with rustup and the vision libraries separately.
2. Clone: `git clone git@github.com:liukong1220/ats_vision.git`, then `cd ats_vision`.
3. Import both component repos with `./scripts/bootstrap.sh`, or use `./scripts/bootstrap.sh --locked` for the exact recorded commits.
4. Check the setup: `./scripts/doctor.sh all` and `./scripts/repo-status.sh --check-clean`.
5. Build with `./scripts/build.sh all` (or `simulator` / `vision`). For a release simulator: `ATS_SIM_PROFILE=release ATS_BUILD_JOBS=4 ./scripts/build.sh simulator`.
6. Test with `./scripts/test.sh all` (or `simulator` / `vision`).
7. Start the simulator with `./scripts/run.sh simulator`, or replay the recorded video `sp_vision25/assets/demo/demo.avi` with `./scripts/run.sh vision-demo`.
8. Real robot, only with an independent emergency stop: `ATS_ALLOW_HARDWARE=1 ./scripts/run.sh vision-run standard_mpc sp_vision25/configs/standard3.yaml`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/liukong1220/ats_vision/blob/main/README.md) | Overview, commands, simulator data flow and current limits |
| [`dependencies.repos`](https://github.com/liukong1220/ats_vision/blob/main/dependencies.repos) | vcstool manifest that follows the active branches of both component repos |
| [`dependencies.lock.repos`](https://github.com/liukong1220/ats_vision/blob/main/dependencies.lock.repos) | vcstool manifest pinned to exact commits |
| `scripts/bootstrap.sh` | Imports the two component repos |
| `scripts/build.sh` | Builds the simulator, the vision code or both into the root build/ folder |
| `scripts/run.sh` | Starts the simulator, the video demo or the hardware mode, which is locked by default |
| `scripts/export-lock.sh` | Updates the pinned versions after component repos are verified and pushed |
| `docs/simulation-integration-roadmap.md` | Shared memory contract, adapter steps, acceptance checks and known gaps |
| `docs/repository-architecture.md` | Responsibilities and version ownership of the three repos |
| `docs/real-robot-safety.md` | Checklist for moving from static checks to a real robot |
| `docs/git-and-claude-workflow.md` | Branch strategy, optional Claude prompts and review templates |

## Good to know

- This repo holds no algorithm code. Auto-aim is in `liukong1220/sp_vision25` (branch `de`), whose docs cover MPC, calibration and parameters. The simulator is in `liukong1220/bevy_robomaster_simulator` (branch `master`), a fork.
- The main gap is the C++ adapter in sp_vision25 that would read simulator images and poses and send gimbal commands back. The simulator side of the shared memory link already exists upstream.
- The adapter must settle RGB/BGR order, SystemTime versus `steady_clock`, pose layout and coordinate frames, radians versus degrees, pitch zero, expired commands and stop behavior.
- The simulator link needs no ROS 2. It uses triple-buffered shared memory: 1440x1080 RGB8 images, frame number and timestamp, poses, camera intrinsics, chassis and IMU data, and ground truth. Header magic is `0x54414C05`, version 2.
- The listed vision scope covers armor plate and power rune detection, PnP, a 13-dimensional rigid-body state estimate, trajectory prediction and solving, fire decisions and MPC gimbal control.
- Hardware mode can drive the camera, serial port, gimbal and shooter, so `scripts/run.sh` refuses it unless `ATS_ALLOW_HARDWARE=1` is set. The team asks for a physical stop path independent of the main algorithm.
- In the simulator, F5 toggles external auto-aim commands. Suggested test order: static checks, component tests, IPC loopback, perception comparison, closed loop with firing disabled, virtual firing, limited-energy hardware-in-the-loop, real robot.
- No license is stated for this repo. The README says the simulator is AGPL-3.0 and that each component repo follows its own `LICENSE`. The two team images are reserved for the team's own repos.
- The README gives no accuracy, latency or frame rate results and does not name the camera, computer or main controller. It warns that simulated shots do not replace tests of the real camera, latency, calibration and actuators.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
