# Awakening: C++23 vision stack, Chongshi team, Wuhan Univ. of Sci. and Tech., 2026

<!-- source: https://github.com/WUST-RM/awakening -->
<!-- section: vision/auto-aim -->
<!-- about: C++23 vision code for auto-aim, power rune, sentry decisions and radar station, with OpenVINO or TensorRT inference and browser debugging. -->

Vision code from the Chongshi team covering auto-aim, power rune, sentry decisions, radar station detection and a hero video link encoder/decoder. It runs on an onboard computer with an industrial camera. The README says it is still under development.

[Repository](https://github.com/WUST-RM/awakening) · C++ · ChongShi (Wuhan University of Science and Technology) · 2026 · license: MIT · last change 2026-07-21 · **[Code tour](../code-tours/wust-rm-awakening.md)**

## What you need

- Onboard computer: Intel NUC 1240P or NVIDIA Orin NX 8G (the two with reported timings)
- Industrial camera with HikSDK, MvSDK or DaHengSDK; timings used a Hik CS016-10UC
- Linux with apt (distribution version not stated)
- C++23 compiler (clang is in the apt list), CMake, Ninja
- Inference: OpenVINO 2024.0.0+, or TensorRT 10.6.0.26 with CUDA 12.6
- OpenCV, Ceres, Eigen3, TBB, Boost
- fmt, spdlog, yaml-cpp, nlohmann-json
- Python 3 for the web debugging page
- ROS2, optional, for communication and visualization

## Build and run

1. Install the apt packages: `sudo apt install -y clang cmake ninja-build libopencv-dev libfmt-dev libceres-dev libeigen3-dev nlohmann-json3-dev libyaml-cpp-dev libspdlog-dev libtbb-dev libboost-all-dev`
2. Install OpenVINO or TensorRT with CUDA, plus the SDK for your camera brand. These are not in the apt list.
3. Clone with submodules: `git clone --recurse-submodules https://github.com/WUST-RM/awakening.git`, then `cd awakening`
4. Review the runtime settings in `config/` for your robot. The README does not describe the individual files.
5. Build: `sudo ./run.sh build`. Use `sudo ./run.sh rebuild` to delete the build folder and start clean.
6. Build and start the README's example, the standard auto-aim program: `sudo ./run.sh run standard omni true`
7. Start the browser view with `python3 web.py`. It works over SSH and one network cable, with no desktop needed.
8. Use `sudo ./run.sh race <program> [args]` to start an existing binary without building, or `sudo ./run.sh debug <program> [args]` to build and run under gdb.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/WUST-RM/awakening/blob/main/README.md) | Setup, architecture diagram, code layout and links to related team projects |
| [`run.sh`](https://github.com/WUST-RM/awakening/blob/main/run.sh) | Script for build, rebuild, run, race and debug |
| [`config/`](https://github.com/WUST-RM/awakening/tree/main/config) | Runtime configuration |
| `src/runtime/` | Program entry points, including standard, sentry, radar detection and calibration, and test tools |
| `src/tasks/auto_aim/` | Armor plate detection, tracking and control |
| `src/tasks/auto_buff/` | Power rune detection, tracking and control |
| `src/tasks/sentry_brain/` | Sentry decision logic |
| `src/tasks/radar_detect/` | Radar station detection, localization, tracking and map matching; protocol code is in src/tasks/radar_io/ |
| `src/tasks/eyes_of_blind/` | Video link encoding and decoding |
| `src/utils/` | Camera and serial drivers, neural network inference wrapper, CUDA preprocessing, scheduler |
| `docs/algorithm/` | Notes on whole-robot state estimation, trajectory optimization, detection and concurrent inference |
| [`model/`](https://github.com/WUST-RM/awakening/tree/main/model) | Neural network files, including opt-1208-001.onnx used for the timings |

## Good to know

- Reported auto-aim time per frame, from image capture to finished state estimate: 2-6 ms on Orin NX 8G and 6-8 ms on NUC 1240P. Both reach 250 Hz, which is the camera's frame rate limit.
- The README gives no hit rate, detection accuracy, range or match results.
- Algorithm modules are separate from the program entry points, so a team can keep only the tasks it needs.
- The browser view does not support the radar station pipeline yet.
- Open TODO items: a projection model that accounts for which armor plate features are visible, neural network detection of single light bars, and delay estimation to align IMU and image times.
- The README does not explain the `omni true` arguments, camera calibration, the serial protocol to the embedded controller, or how to adapt the config. Expect to read the source for these.
- The OpenVINO and TensorRT install links lead to external flowus.cn pages, not to files in the repository.
- The README credits other teams for models: the armor detector opt-1208-001.onnx from TUP (Shenyang Aerospace University) and number_classifier.onnx from Reborn (University of Science and Technology Beijing).
- The repository is under the MIT license. Its predecessor is WUST-RM/wust_vision. Last listed change: 2026-07-21.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
