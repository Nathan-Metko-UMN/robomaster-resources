# gkd_vision_26: C++ auto-aim code for hero, infantry and sentry, GKD, 2026 RMUL

<!-- source: https://github.com/GKD-RM-Lab/gkd_vision_26 -->
<!-- section: vision/auto-aim -->
<!-- about: GKD's 2026 RMUL auto-aim code in C++17 for hero, infantry and sentry, based on Tongji University's framework, with OpenVINO, Hikrobot cameras and a Docker setup. -->

Vision and auto-aim code that team GKD of Southwest University wrote for its 2026 University League (RMUL) robots, adapted from Tongji University's open-source framework. The README gives run commands for hero and infantry only; for the sentry, the top level has a start script, `run_sentry.sh`.

[Repository](https://github.com/GKD-RM-Lab/gkd_vision_26) · C · GKD (Southwest University) · 2026 · license: MIT · last change 2026-12-15

## What you need

- Linux x86_64 computer; the development setup targets an Intel NUC
- Hikrobot industrial camera and its vendor SDK
- OpenVINO 2024.6
- CMake 3.16 or newer and a C++17 compiler
- OpenCV and Eigen3
- fmt, spdlog, yaml-cpp, nlohmann_json
- usb-1.0 library
- Optional: Docker with Compose, or VS Code Dev Containers

## Build and run

1. Install the listed libraries, the Hikrobot camera SDK and OpenVINO 2024.6. If OpenVINO is not under `/opt/intel`, set `OpenVINO_DIR` to its CMake folder.
2. Check that the model files are in `assets/`: `yolov5`, `yolov8`, `yolo11` and `yolo11_buff_int8` (each `.xml` and `.bin`), plus `tiny_resnet.onnx`.
3. Build natively: `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release`, then `cmake --build build -j`.
4. Or start the container: `docker compose build`, `docker compose up -d`, `docker compose exec sp-vision-dev bash`.
5. Inside the container: `cmake --preset dev-release`, then `cmake --build --preset dev-release -j`. Use `dev-debug` for a debug build.
6. Start the hero program: `./build/gkdhero configs/gkdhero.yaml`.
7. Start the infantry program: `./build/gkdinfantry configs/gkdinfantry.yaml`.
8. Start the infantry MPC version: `./build/gkdinfantry_MPC configs/gkdinfantry.yaml`.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/GKD-RM-Lab/gkd_vision_26/blob/main/readme.md) | Dependencies, build steps, container setup and run commands, in Chinese |
| [`configs/`](https://github.com/GKD-RM-Lab/gkd_vision_26/tree/main/configs) | YAML settings per robot, including `gkdhero.yaml` and `gkdinfantry.yaml` |
| [`src/`](https://github.com/GKD-RM-Lab/gkd_vision_26/tree/main/src) | Source folder; its contents are not described in the README |
| [`tasks/`](https://github.com/GKD-RM-Lab/gkd_vision_26/tree/main/tasks) | Not described in the README; by its name, probably the auto-aim modules |
| [`io/`](https://github.com/GKD-RM-Lab/gkd_vision_26/tree/main/io) | Hardware and communication code; `io/gkdcontrol` is the link to embedded control |
| [`assets/`](https://github.com/GKD-RM-Lab/gkd_vision_26/tree/main/assets) | Default location of the YOLO and `tiny_resnet` model files |
| [`calibration/`](https://github.com/GKD-RM-Lab/gkd_vision_26/tree/main/calibration) | By its name, calibration programs; not described in the README |
| [`tests/`](https://github.com/GKD-RM-Lab/gkd_vision_26/tree/main/tests) | By its name, test programs; not described in the README |
| [`CMakePresets.json`](https://github.com/GKD-RM-Lab/gkd_vision_26/blob/main/CMakePresets.json) | Shared `dev-debug` and `dev-release` build presets |
| [`Dockerfile.dev`](https://github.com/GKD-RM-Lab/gkd_vision_26/blob/main/Dockerfile.dev) | Development container image, started through `docker-compose.yml` |
| [`run_sentry.sh`](https://github.com/GKD-RM-Lab/gkd_vision_26/blob/main/run_sentry.sh) | Sentry start script; `run_hero.sh` and `run_infantry.sh` sit beside it |
| [`autostart.sh`](https://github.com/GKD-RM-Lab/gkd_vision_26/blob/main/autostart.sh) | By its name, starts the program automatically; not described in the README |

## Good to know

- Processing order: camera, YOLO detector, solver, tracker, aimer or planner, fire logic, then sending commands to embedded control.
- Enemy color is not read from the config file. Robot attitude and enemy color arrive at runtime from embedded control through `io/gkdcontrol`, so another team must match or replace that interface.
- The README does not document the message format between the onboard computer and embedded control.
- The README gives no sentry run command. Read `run_sentry.sh` to see how the sentry is started.
- No accuracy, latency or frame rate figures are given, and the README has no camera calibration or parameter tuning instructions.
- The authors advise testing cameras, serial ports and USB devices on the NUC or a native Linux host, not in a container on another system.
- macOS works for editing only. CAN, epoll and ROS2 code must be compiled on Linux or in the container. The `omniperception` module is enabled with `-DSP_VISION_BUILD_OMNIPERCEPTION=ON`.
- Debug variants of the programs usually have the same name with `_debug` added.
- MIT license. The code derives from Tongji University's framework, so compare it with that original before choosing a base.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
