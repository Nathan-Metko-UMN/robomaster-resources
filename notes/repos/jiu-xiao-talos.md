# Talos: C++ auto-aim platform for the onboard computer, 2026, team not stated

<!-- source: https://github.com/Jiu-xiao/talos -->
<!-- section: vision/auto-aim -->
<!-- about: C++ auto-aim platform with a five-stage pipeline from sensor input to firing decision, TOML configuration and Foxglove views, listed as verified on PC, Jetson Orin NX, AX650N and Mac. -->

Auto-aim software for a RoboMaster robot's onboard computer. It covers sensor input, target detection, state estimation, aim planning and the firing decision. The README names no team or specific robot type and says the project is still being iterated on.

[Repository](https://github.com/Jiu-xiao/talos) · C++ · 2026 · license: MIT per README badge; no LICENSE file seen in the repo · last change 2026-05-30

## What you need

- Computer, listed as verified: x86_64 PC, NVIDIA Jetson Orin NX, Axera AX650N, or Mac
- Compiler: LLVM clang-21 with libstdc++13 (Apple Clang with libc++ on Mac)
- CMake 3.14 or newer
- oneTBB 2021.9 or newer
- Eigen 3.4 or newer and Ceres 2.x
- OpenCV 4.x
- FFmpeg 8.x, for video link encoding and decoding
- ONNX Runtime 1.26 or newer for inference
- TensorRT, optional inference backend

## Build and run

1. Install the compiler and libraries listed under needs. The README gives versions but no install commands.
2. Run `bash build.sh` from the repository root. This is the only command in the README's quick start.
3. Edit `at_vision.toml`, the entry configuration that the program loads at startup.
4. Set shared vision values in `config/vision_base.toml` and algorithm values in `config/vision/<name>.toml`.
5. Describe your robot's hardware in `config/robot/<name>.toml`. More specific files override the base values.
6. Use Foxglove to view images, detections, target state, planning output and runtime debug data. Connection steps are not given.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Jiu-xiao/talos/blob/master/README.md) | Architecture, platform table, dependency versions and configuration layout (Chinese) |
| [`build.sh`](https://github.com/Jiu-xiao/talos/blob/master/build.sh) | Build script used by the quick start |
| [`CMakeLists.txt`](https://github.com/Jiu-xiao/talos/blob/master/CMakeLists.txt) | Top-level CMake build definition |
| [`at_vision.toml`](https://github.com/Jiu-xiao/talos/blob/master/at_vision.toml) | Entry configuration file |
| [`config/`](https://github.com/Jiu-xiao/talos/tree/master/config) | Base vision settings, per-algorithm settings in vision/, per-robot hardware settings in robot/ |
| [`calibration.toml`](https://github.com/Jiu-xiao/talos/blob/master/calibration.toml) | Calibration settings, judging by the name; not described in the README |
| [`src/`](https://github.com/Jiu-xiao/talos/tree/master/src) | Main source folder; its internal layout is not described |
| [`models/`](https://github.com/Jiu-xiao/talos/tree/master/models) | Model folder, judging by the name; contents not listed |
| [`docs/`](https://github.com/Jiu-xiao/talos/tree/master/docs) | Documentation folder; contents not described |
| [`benchmark/`](https://github.com/Jiu-xiao/talos/tree/master/benchmark) | Benchmark folder, judging by the name; the README gives no results |

## Good to know

- The pipeline has five stages: Sensor, Perception, Estimation, Planning and Weapon. Weapon makes the firing decision and sends the control output.
- Each System declares the resources it reads and writes. The scheduler derives execution order from those declarations and runs a System when its data updates. The scheduling model is inspired by the Bevy engine.
- Android under Termux is listed as experimental. The other four platforms are marked verified, but the README does not say what was tested.
- The README does not state supported cameras, the protocol to the embedded controller, or how to start the program after building. Check `src/`, `config/` and `docs/` for these.
- No frame rate, latency, detection accuracy or hit rate is given.
- The README has a license badge pointing to a LICENSE file, but no such file is in the top-level list and GitHub states no license. Ask the authors about terms before reusing code.
- It can work with the Daedalus simulator, a separate repository: https://github.com/Blackjack200/bevy_robomaster_simulator. Setup steps for the pairing are not given.
- To move it to another robot, start with a new `config/robot/<name>.toml` and check `calibration.toml`. The README has no porting guide.
- The README credits earlier open-source auto-aim projects, including sp_vision_25 (Tongji), rm_vision and FYT2024_vision, which are useful for comparison.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
