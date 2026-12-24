# dart_vision: dart guide-light vision in C++20 without ROS, Aurora (Jiangsu University)

<!-- source: https://github.com/Aurora-UJS/dart_vision -->
<!-- section: vision/dart-drone-vision -->
<!-- about: C++20 dart guide-light vision without ROS: green-light detection, Kalman tracking, PnP and 1 kHz serial output for x86 and 32-bit ARM, with video replay and a calibration tool. -->

Single-process C++20 program that finds the green dart guide light in a camera image, tracks it, estimates its 3D position and sends the result over serial at 1 kHz. Written by Aurora (Jiangsu University) for the RoboMaster dart system. Has replay, calibration and deployment tools; no field results are given.

[Repository](https://github.com/Aurora-UJS/dart_vision) · C++ · AURORA (Jiangsu University) · license: Apache-2.0 · last change 2026-08-15

## What you need

- x86 computer for debugging or deployment, or a 32-bit ARM board (RV1106 or Raspberry Pi Zero 2W class)
- UVC camera, or a video file for replay without hardware
- Serial link to the embedded controller
- OpenCV 4.x including the video module
- Eigen3
- CMake 3.16 or newer and a C++20 compiler
- asio 1.30.2 and toml++ 3.4.0 (bundled in `3rdparty/`)
- For RV1106: arm-rockchip830-linux-uclibcgnueabihf toolchain and a prebuilt armhf OpenCV
- systemd on the target board for the autostart script

## Build and run

1. Install OpenCV 4.x, Eigen3 and CMake, then run `./scripts/run.sh` to build for x86 with debug windows and run the tests.
2. Try it without hardware: `./build/dart_vision_app config_replay.toml true`. It loops a synthetic clip; `true` opens debug windows. With no display, set `[app] enable_mjpeg=true` and open http://localhost:8080.
3. To replay your own recording, set `path` in `config_replay.toml` to an .avi or .mp4 file. With `loop=false` the program exits when the video ends.
4. Calibrate the camera with a chessboard: `./build/dart_calibrate --source 0 --grid 9x6 --cell 25`. Press SPACE for 20 or more frames, then C. Paste the output into `config.toml`.
5. Set the camera, detection, tracking, PnP and serial parameters in `config.toml`, then run `./build/dart_vision_app config.toml false`.
6. For RV1106, export `RV1106_TOOLCHAIN` and `OpenCV_DIR` (`RV1106_SYSROOT` is optional), then run `./scripts/run.sh arm`. Output goes to `build-arm/`.
7. Copy to the board with `./scripts/scp.sh pico@192.168.1.33 /home/pico`, using your own user and address.
8. On the board, run `cd /home/pico && sudo ./setup_service.sh install` to start the program at boot and restart it after failures.

## Where things are

| Path | What is there |
|---|---|
| [`config.toml`](https://github.com/Aurora-UJS/dart_vision/blob/master/config.toml) | All parameters for live use: detection, tracking, PnP, serial, recording |
| [`config_replay.toml`](https://github.com/Aurora-UJS/dart_vision/blob/master/config_replay.toml) | Configuration for video replay without hardware |
| `src/app/` | Entry point and setup of the three threads |
| `src/dart_vision/` | Core library: common, camera, detector, tracker, solver, comm, record |
| `docs/architecture.md` | Design decisions, module structure and pipeline diagram |
| `docs/protocol.md` | Serial frame definition, CRC16 and integration notes for embedded control |
| `docs/calibration.md` | Camera calibration, PnP dimensions, field tuning steps and common mistakes |
| `docs/pulsescope.md` | Use of PulseScope, a separate local tool, for plots, video and live tuning |
| [`test/`](https://github.com/Aurora-UJS/dart_vision/tree/master/test) | Unit tests run through ctest, plus the sample video `test/data/smoke.avi` |
| [`scripts/`](https://github.com/Aurora-UJS/dart_vision/tree/master/scripts) | `run.sh` (build and test), `scp.sh` (copy to board), `setup_service.sh` (systemd) |
| [`cmake/`](https://github.com/Aurora-UJS/dart_vision/tree/master/cmake) | `toolchain-armv7.cmake` for RV1106 cross-compiling |
| [`3rdparty/`](https://github.com/Aurora-UJS/dart_vision/tree/master/3rdparty) | Bundled header-only asio and toml++ |

## Good to know

- Capture, processing and 1 kHz output run in three threads. Bounded queues drop old frames so the output uses recent data. Video recording is asynchronous; embedded control can start and stop it by serial command.
- Detection combines an HSV green mask with a 2G-R-B mask and Otsu thresholding, filters by radius, roundness, fill and aspect ratio, then fits a circle. A ring contrast check rejects reflections.
- Tracking uses a four-state machine, a constant-velocity 3D Kalman filter and an adaptive Kalman filter for horizontal angle, with prediction to the send time.
- PnP can use a circle of known radius (ITERATIVE) or square corner points (IPPE). Set the real target size for your setup.
- Serial frames use 0xA5/0x5A markers and the common RoboMaster CRC16. Your embedded control code must implement the format in `docs/protocol.md`.
- The README says single-camera PnP has limited range accuracy at long distance and suggests adding Livox lidar fusion as in rmvision_dart. Only one green light is supported.
- Only UVC cameras and video files are listed as working sources. Hikrobot and other industrial cameras need a new backend.
- The README gives no measured accuracy, frame rate, latency or match results. The included test clip is synthetic, and no operating system version or season is stated.
- Apache-2.0 license. The README calls the code a rewrite that draws on rmvision_dart, wust_dart_vision, wust_dart_rack and the WMJ team's RM2025 dart technical report. The comparison report it cites is not in the repository.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
