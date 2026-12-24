# RMCV2026: C++17 auto-aim program with web debug page (team not stated, 2026 season)

<!-- source: https://github.com/Misaka21/RMCV -->
<!-- section: vision/auto-aim -->
<!-- about: C++17 auto-aim program without ROS, with classical and optional YOLO detectors, Hikvision camera driver, live parameter tuning and a web debug page. -->

Vision and auto-aim program for RoboMaster robots that runs on an onboard Linux computer without ROS. It covers camera capture, target detection, coordinate transforms, serial link and match recording. The README names no team or robot type and does not say how complete it is.

[Repository](https://github.com/Misaka21/RMCV) · C++ · 2026 · license: MIT · last change 2026-05-12

## What you need

- Ubuntu or Debian computer (version not stated)
- Hikvision industrial camera (model not stated) and the HIK MVS SDK from Hikvision's website
- Serial link to the embedded controller
- C++17 compiler and CMake
- OpenCV, fmt and Eigen3 (`libopencv-dev`, `libfmt-dev`, `libeigen3-dev`)
- toml++ headers copied to `/usr/local/include/`
- pybind11 (`pybind11-dev`)

## Build and run

1. Install packages: `sudo apt install cmake libopencv-dev libfmt-dev libeigen3-dev pybind11-dev`.
2. Clone `https://github.com/marzer/tomlplusplus.git` and copy its `include/toml++` folder to `/usr/local/include/`. Install the HIK MVS SDK separately.
3. Put your camera matrix, distortion coefficients, and IMU and camera mounting rotations in `config/camera.yaml`.
4. Set camera and barrel offsets in meters under `[Transformer]` in `config/aimer.toml`. Check `config/hardware.toml` for hardware settings.
5. Build: `mkdir build && cd build`, then `cmake -DCMAKE_BUILD_TYPE=Release ..` and `make -j$(nproc)`.
6. Check the parts with `./test_camera`, `./test_serial`, `./test_param` and `./test_transformer`.
7. Start with `./RMCV2026`. Add `--web` for the debug page at `http://localhost:5000`, or `--match` for match mode, which forces recording.
8. For start at boot, run `sudo ./scripts/install_service.sh` from the repository root, then control it with `systemctl` as service `rmcv`. Follow logs with `journalctl -u rmcv -f`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Misaka21/RMCV/blob/master/README.md) | Setup, run modes, service commands, and short code examples (Chinese) |
| [`main.cpp`](https://github.com/Misaka21/RMCV/blob/master/main.cpp) | Main source file at the repository root |
| `aimer/auto_aim/detector/` | Classical detector in `detector_rv/` and optional YOLO detector in `detector_yolo/` |
| `aimer/common/transformer/` | Coordinate transforms between world, IMU, gimbal, camera and barrel frames, with its own README |
| `hardware/hik_cam/` | Hikvision camera driver |
| `hardware/serial/` | Serial communication |
| [`config/`](https://github.com/Misaka21/RMCV/tree/master/config) | `camera.yaml` (calibration), `aimer.toml` (live tuning), `hardware.toml` (hardware settings) |
| [`umt/`](https://github.com/Misaka21/RMCV/tree/master/umt) | Messaging between threads: publish-subscribe channels and shared named objects |
| [`plugin/`](https://github.com/Misaka21/RMCV/tree/master/plugin) | Logging in `debug/` and parameter loading in `param/` |
| [`scripts/`](https://github.com/Misaka21/RMCV/tree/master/scripts) | Includes `install_service.sh` and `cleanup.sh`, which stops all RMCV processes |
| [`test/`](https://github.com/Misaka21/RMCV/tree/master/test) | Test programs |
| [`simulator/`](https://github.com/Misaka21/RMCV/tree/master/simulator) | Listed in the repository but not described in the README |

## Good to know

- Parameters are split in two: `camera.yaml` is read once at startup, while `aimer.toml` is reloaded while the program runs, so aiming values can be tuned without a restart.
- World, gimbal and barrel frames use X forward, Y left, Z up. The camera frame uses X right, Y down, Z forward. The world origin is the gimbal position at power-on.
- For another robot, replace the calibration and offsets. The README example shows identity rotations, zero camera offsets and a 0.055 m barrel Y offset.
- The README does not document the serial packet format, so matching your embedded controller means reading `hardware/serial/`.
- The README gives no detection rate, latency, frame rate or hit rate, and does not name a tested computer or camera model.
- The README does not explain how to enable the YOLO detector, which model it uses, or whether weights are included.
- The README covers detection and transforms but does not describe target tracking, trajectory compensation or firing logic. Check the source under `aimer/` for these.
- Stop the boot service before debugging by hand: `sudo systemctl disable --now rmcv`. Turn it back on with `sudo systemctl enable --now rmcv`.
- The README says MIT License, but there is no license file at the top level and GitHub shows none. Code comments are in Chinese by project rule; log output is in English.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
