# Talos: C++23 auto-aim software for the onboard computer (team not stated)

<!-- source: https://github.com/growing-wolf/nefu26_basd -->
<!-- section: vision/auto-aim -->
<!-- about: C++23 auto-aim software with a five-stage pipeline from sensor input to fire decision, verified on x86 PC, Jetson Orin NX, Axera AX650N and Mac. -->

Auto-aim program for a RoboMaster onboard computer. It covers sensor input, target detection, state estimation, aim planning and the fire decision, plus visualization, a simulator interface and video link parts. The README names no team, season or robot type (the repository name contains "nefu26") and says work is ongoing.

[Repository](https://github.com/growing-wolf/nefu26_basd) · C++ · license: MIT (README badge; no LICENSE file in repo) · last change 2026-11-13

## What you need

- Verified computers: x86_64 PC, NVIDIA Jetson Orin NX, Axera AX650N, Mac (aarch64 or x86_64)
- Compiler: LLVM clang-21 with libstdc++13; Apple Clang with libc++ on Mac
- CMake 3.14 or newer
- oneTBB 2021.9 or newer, Eigen3 3.4 or newer
- OpenCV 4.x
- Ceres 2.x
- FFmpeg 8.x for video link encoding and decoding
- ONNX Runtime 1.26 or newer for inference
- TensorRT (optional inference backend)

## Build and run

1. Install the listed dependencies and compiler; the README gives versions but no install commands.
2. Run `bash build.sh` from the repository root. This is the only command in the README.
3. Set the entry configuration in `at_vision.toml`, which selects the runtime, vision algorithm and robot hardware settings.
4. Adjust shared vision settings in `config/vision_base.toml` and algorithm settings in `config/vision/<name>.toml`.
5. Describe your robot's hardware in `config/robot/<name>.toml`.
6. Use Foxglove to view images, detections, target state, planning data and runtime debug data.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/growing-wolf/nefu26_basd/blob/main/README.md) | Architecture, platform table, dependency versions and configuration layout (Chinese) |
| [`at_vision.toml`](https://github.com/growing-wolf/nefu26_basd/blob/main/at_vision.toml) | Entry configuration file |
| [`config/`](https://github.com/growing-wolf/nefu26_basd/tree/main/config) | Base vision, per-algorithm and per-robot TOML files |
| [`build.sh`](https://github.com/growing-wolf/nefu26_basd/blob/main/build.sh) | Build script named in the quick start |
| [`CMakeLists.txt`](https://github.com/growing-wolf/nefu26_basd/blob/main/CMakeLists.txt) | Top-level CMake build definition |
| [`src/`](https://github.com/growing-wolf/nefu26_basd/tree/main/src) | Source folder; its contents are not described in the README |
| [`docs/`](https://github.com/growing-wolf/nefu26_basd/tree/main/docs) | Documentation folder; contents not described in the README |
| [`models/`](https://github.com/growing-wolf/nefu26_basd/tree/main/models) | Models folder; the README does not say which models it holds |
| [`calibration.toml`](https://github.com/growing-wolf/nefu26_basd/blob/main/calibration.toml) | Calibration file, judging by its name; not explained in the README |
| [`benchmark/`](https://github.com/growing-wolf/nefu26_basd/tree/main/benchmark) | Benchmark folder; no results are given in the README |

## Good to know

- Five stages: L1 Sensor, L2 Perception, L3 Estimation, L4 Planning, L5 Weapon (fire decision and control output).
- Each system declares which resources it reads and writes. The scheduler derives execution order from this and runs systems when their data updates. The model is inspired by the Bevy engine; oneTBB handles tasks and threads.
- Configuration files are merged by override: a more specific file replaces values from the base file. A new robot would need its own file under `config/robot/`.
- Android under Termux (aarch64) is listed as experimental only.
- It can work with the Daedalus simulator, a separate repository: https://github.com/Blackjack200/bevy_robomaster_simulator
- The README does not state supported cameras, the serial protocol to the embedded controller, the calibration procedure or the program's start command.
- No accuracy, latency or frame rate figures are given in the README.
- License is unclear: the README has a badge linking to a `LICENSE` file, but no such file is in the top-level list and GitHub states no license. Ask the author before reuse.
- The README credits sp_vision_25, rm_vision, FYT2024_vision, wust_vision and TUP-InfantryVision-2022 as open-source influences.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
