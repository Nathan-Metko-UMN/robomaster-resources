# EX_MiracleVision: C++20 armor detection vision system, Beijing Forestry University, 2027

<!-- source: https://github.com/prototype956/rm_vision_2027 -->
<!-- section: vision/auto-aim -->
<!-- about: Beijing Forestry University's 2027 C++20 vision code, mid-redesign: YOLO armor plate detection on OpenVINO or TensorRT with MindVision camera, calibration and simulator support. -->

Robot vision program from Beijing Forestry University that finds armor plates with a YOLO model on an Intel or NVIDIA GPU, using a MindVision camera or a simulator. It is mid-redesign: the README says there is no serial link, PnP, target selection or prediction. No specific robot type is named.

[Repository](https://github.com/prototype956/rm_vision_2027) · C++ · Forestry Wolves (Beijing Forestry University) · 2027 · license: Apache-2.0 · last change 2026-11-01

## What you need

- Linux, Ubuntu 22.04 recommended
- GCC 11 or compatible C++20 compiler; CMake 3.18+
- Intel GPU with OpenVINO Runtime 2024.0+, or NVIDIA GPU with TensorRT 10+ C++ SDK (ONNX parser included) and matching CUDA Toolkit
- MindVision camera for real hardware; SDK is in `3rdparty/mindvision`
- OpenCV, fmt, spdlog, yaml-cpp, Eigen 3.4
- Boost.System 1.74+, nlohmann/json 3.10+, Ceres 2.0+ for the full vision program
- Foxglove SDK in `3rdparty/foxglove` (headers match 0.16.6; library must match the CPU architecture)
- Python 3 and PyYAML for the calibration menu
- Model file `0526.onnx`, obtained separately

## Build and run

1. Install the packages: `sudo apt install -y build-essential cmake libopencv-dev libfmt-dev libspdlog-dev libyaml-cpp-dev libeigen3-dev libboost-system-dev nlohmann-json3-dev libceres-dev`
2. Get the `0526.onnx` weights by hand; source, pinned commit and placement are in `src/modules/armor_detector/models/README.md`.
3. Intel configure: `source /opt/intel/openvino_2024.0.0/setupvars.sh`, then `cmake -S . -B build-openvino -DCMAKE_BUILD_TYPE=Release -DUSE_OPENVINO=ON -DUSE_TENSORRT=OFF`
4. NVIDIA configure: `cmake -S . -B build-tensorrt -DCMAKE_BUILD_TYPE=Release -DUSE_OPENVINO=OFF -DUSE_TENSORRT=ON -DUSE_MINDVISION_SDK=OFF`. Set `USE_MINDVISION_SDK=ON` to use a real camera.
5. Compile with `cmake --build build-openvino --parallel 4` or `cmake --build build-tensorrt --parallel 4`. If TensorRT is in a custom folder, add `-DTensorRT_ROOT=/path/to/sdk` when configuring.
6. Set `backend` in `src/config/modules/armor_detector.yaml` to `openvino`, `tensorrt` or `auto`. For a real camera, set `camera.backend` to `mindvision` in `src/config/app/main.yaml` (default is `talos`, the simulator).
7. Simulator: put `bevy_robomaster_simulator` beside this repo or set `SIMULATOR_ROOT`, then run `./scripts/run_simulation_vision.sh`. For Intel, prefix it with `VISION_BUILD_DIR="$PWD/build-openvino"`.
8. Real camera: run `./build-openvino/bin/mv-vision-main`. Calibrate with `./scripts/calibrate_camera.sh`; test the camera with `./build-openvino/bin/mv-camera-test`.

## Where things are

| Path | What is there |
|---|---|
| `src/app/` | Main program entry: camera input plus YOLO detection |
| `src/modules/armor_detector/` | Armor plate detector with OpenVINO and TensorRT backends; model instructions in `models/README.md` |
| `src/hal/camera/` | Camera interface and drivers |
| `src/config/` | YAML settings for the app, cameras, detector, error policy, tools and tests |
| `src/tool/` | Calibration, OpenCV debug window and Foxglove publishing |
| [`scripts/`](https://github.com/prototype956/rm_vision_2027/tree/main/scripts) | Simulator launcher, TensorRT path setup and calibration menu |
| [`test/`](https://github.com/prototype956/rm_vision_2027/tree/main/test) | Camera and detector acceptance programs, live and offline video |
| `docs/modules/ARMOR_DETECTOR.md` | Detector interface, model protocol, 2D coordinates and post-processing |
| `docs/modules/CONTROL_CORE.md` | Fire control core, external decision interface and behavior when referee data is invalid |
| `docs/modules/GIMBAL_CONTROL.md` | Gimbal PID and MPC modes, configuration and hot reload |
| `docs/modules/COORDINATE_SYSTEMS.md` | Axes, transform directions and simulator frame rules |
| `docs/runtime/ERROR_POLICY.md` | Error classes, degradation rules and exit codes |

## Good to know

- Not a complete auto-aim for a real robot: the README lists no serial or other communication, PnP, target selection, frame-to-frame lock, prediction or asynchronous inference. `src/hal/serial/` is described as empty.
- The README may be partly out of date: it also describes rule-based fire control, a synchronous control session and gimbal PID/MPC modes. Check the source to see what is actually implemented.
- The detector is Shenzhen University's RobotDetectionModel 0526. Weights are not in Git, and `0708.onnx` is neither supported nor tested.
- A GPU is required. The detector never falls back to CPU, is synchronous and is not thread-safe. `backend: auto` tries NVIDIA CUDA first, then an OpenVINO GPU, among the backends compiled in. On Intel, the user needs the `render` and `video` groups; do not use `sudo`.
- The sample NVIDIA build targets ARM64 (DGX Spark) and turns the MindVision SDK off. In such a build the camera code compiles but opening a MindVision camera fails.
- Short camera or simulator command faults are tolerated within set limits. Lasting faults stop control safely and end the process with a fixed exit code; there is no camera switching or automatic recovery.
- The simulator, Daedalus, is a separate project. The launch script pins it to CPUs 8-15 and vision to CPUs 0-7; change this with `SIMULATOR_CPUSET` and `VISION_CPUSET` on smaller machines.
- The README gives no measured speed or accuracy. It provides tools for per-frame timing, but accuracy against labeled data is not evaluated.
- Code is Apache-2.0. The model weights are not covered by that license, and the README says to confirm upstream rights before using or distributing them.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
