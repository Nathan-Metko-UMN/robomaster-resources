# TUP dart launcher vision code, Shenyang Aerospace University, season 2026

<!-- source: https://github.com/tup-robomaster/tup_dart_2026 -->
<!-- section: vision/dart-drone-vision -->
<!-- about: OpenCV target detection for TUP's 2026 dart launcher using a Daheng camera, with the SDK, config files, sample images and three detection test programs. -->

C/C++ program that takes images from a Daheng industrial camera and detects the dart target with OpenCV, for the dart launcher of team TUP. It includes a main program and three detection test programs. The GitHub description also mentions control code, but the README explains only vision.

[Repository](https://github.com/tup-robomaster/tup_dart_2026) · C · TUP (Shenyang Aerospace University) · 2026 · license: not stated · last change 2026-04-10

## What you need

- Daheng camera (model not stated); SDK bundled in `3rdparty/DaHengAPI`
- Ubuntu (version not stated)
- CMake 3.10 or newer, pkg-config, build-essential
- OpenCV (version not stated)
- yaml-cpp
- fmt, spdlog and glog
- ncurses
- pthread

## Build and run

1. Install dependencies: `sudo apt install -y build-essential cmake pkg-config libopencv-dev libyaml-cpp-dev libfmt-dev libspdlog-dev libgoogle-glog-dev libncurses-dev`
2. If you use your own OpenCV or Daheng SDK, correct the paths in `CMakeLists.txt`.
3. Build: `mkdir -p build && cd build`, then `cmake ..` and `make -j$(nproc)`. The executables are written to `build`.
4. Try detection on still images first: run `./aim_test_v2` from `build`. Default inputs are the `assets/test{x}.jpg` images; other images can be loaded through command-line arguments.
5. Review the runtime and algorithm settings in `config/`.
6. Run the main program from `build`: `./main`. It captures images from the camera.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/tup-robomaster/tup_dart_2026/blob/main/README.md) | Dependencies, build steps, test program notes (Chinese) |
| `src/main.cpp` | Entry point: image capture, task queue and consumer processing |
| `src/algorithm/algorithm.cpp` | Target detection and drawing of results |
| `src/camera/DaHeng.cpp` | Daheng camera interface |
| `src/globals.hpp` | Global data structures and shared variables |
| `src/logger/logger.cpp` | Logging setup and output wrapper |
| [`tests/`](https://github.com/tup-robomaster/tup_dart_2026/tree/main/tests) | Detection test programs |
| [`config/`](https://github.com/tup-robomaster/tup_dart_2026/tree/main/config) | Runtime and algorithm parameter files |
| [`assets/`](https://github.com/tup-robomaster/tup_dart_2026/tree/main/assets) | Sample images |
| `3rdparty/DaHengAPI/` | Bundled Daheng camera SDK |
| [`__tup_dart_2025/`](https://github.com/tup-robomaster/tup_dart_2026/tree/main/__tup_dart_2025) | Folder named after the 2025 dart project; the README does not describe it |
| [`CMakeLists.txt`](https://github.com/tup-robomaster/tup_dart_2026/blob/main/CMakeLists.txt) | Build file, including OpenCV and Daheng SDK paths |

## Good to know

- The authors report that `aim_test_v2`, a simple target detector with log output, worked best of the three tests. They give no accuracy, frame rate or range figures.
- `aim_test_v3` limits the search to white regions, then scores green ring shapes. The method used in `aim_test_v1` is not described.
- The README does not say which of the three test methods, if any, the main program uses.
- The authors warn that OpenCV `cv::imshow()` calls must all be in one thread; splitting them across two threads does not work.
- The code is based on the team's 2025 dart code.
- The README does not explain the config parameters, camera model, lens, exposure or calibration.
- The README does not describe launcher motors, aiming control, or communication with an embedded controller, so expect to read the source for these.
- No license is stated, so reuse terms are unknown. Ask the authors before reusing the code.
- The repository was created on 2026-03-08 and last changed on 2026-04-10.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
