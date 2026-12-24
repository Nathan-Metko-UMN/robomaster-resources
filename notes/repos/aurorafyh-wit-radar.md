# WIT Radar: camera-only laser aiming at drones | Nautilus, Wuhan Institute of Technology

<!-- source: https://github.com/AuroraFYH/wit_radar -->
<!-- section: vision/radar -->
<!-- about: C++ radar station code that aims a gimbal laser at a drone's laser detection module using a Hikrobot camera, TensorRT and cylinder PnP, without LiDAR; in development, needs recalibration. -->

C++ code for the radar station that finds the laser detection module on a drone with a monocular camera, computes its 3D position and aims a gimbal-mounted laser at it, without LiDAR. Written by the Nautilus team for season 2026. Still in development and tuned to the team's own hardware.

[Repository](https://github.com/AuroraFYH/wit_radar) · C++ · Nautilus (Wuhan Institute of Technology) · 2026 · license: MIT · last change 2026-09-07

## What you need

- Ubuntu 22.04
- C++17 compiler and CMake 3.16 or newer
- OpenCV (core, imgproc, calib3d, dnn, highgui, video)
- CUDA Runtime and TensorRT (versions not stated), so an NVIDIA GPU
- Hikrobot industrial camera with the Hikrobot MVS SDK
- Boost (Boost.Asio is used for the serial port)
- Gimbal carrying the aiming camera and laser, with an embedded controller that reports gimbal state over serial
- Optional second, short-focal-length camera for coarse drone finding

## Build and run

1. Get the model from `https://github.com/hyris188/RM-Radar-Vision-Framework`, where the README says it is hosted, and generate a TensorRT engine on your own machine. The default path is `model/best.engine`.
2. Edit `config/laser.json`: camera serial number, image size, intrinsics and distortion (`camera`), camera-to-gimbal transform (`handeye`), target dimensions (`pnp`).
3. In the same file set the laser mounting relative to the camera (`laser`), the engine path (`detector.engine`) and the serial port (`communication.serial`).
4. Build: `cmake -B build`, then `make -C build -j$(nproc)`.
5. Check the detection model on one image: `./build/test/test_laser_model <image_path>`.
6. Tune the red-light extraction with the visual test: `./build/test/test_traditional_center config/test.json`.
7. Run detection, positioning and aiming without sending gimbal commands: `./build/laser/laser_aim`.
8. After offline tests, hard stop checks and an on-site safety check, enable serial output: `./build/laser/laser_aim --send`.

## Where things are

| Path | What is there |
|---|---|
| `config/laser.json` | Main configuration: camera, calibration, target size, detection, tracking, serial and control parameters |
| `laser/laser_aim.cpp` | Main program: image capture, detection, PnP, transforms, tracking, aiming, optional serial output |
| `laser/laser_detector.cpp` | TensorRT engine loading, preprocessing, YOLO inference, NMS and region mapping |
| `laser/device_center_finder.cpp` | Red-light extraction: HSV threshold, morphology, connected regions, layer grouping, 2D center |
| `laser/cylinder_pose_solver.cpp` | 3D pose and center from red block corners on a two-ring cylinder model |
| `laser/world_target_tracker.cpp` | Target tracking: gating, initialization, prediction, update, coasting when the target is lost |
| `communication/robot_protocol.cpp` | Byte layout, encoding and decoding of gimbal state and control frames |
| `communication/aim_solver.cpp` | Absolute yaw and pitch from target position, gimbal attitude and laser mounting |
| `camera/hik_camera.cpp` | Hikrobot camera wrapper: opens a camera by serial number and returns OpenCV images |
| `test/calibrate_laser_boresight.cpp` | Tool that collects data and solves the laser axis calibration |
| `test/README.md` | Arguments and example commands for the offline tests |
| `laser/README.md` | Extra notes on laser detection, PnP dimensions and laser mounting parameters |

## Good to know

- Detection has two stages: a YOLO network finds the laser module region, then classical vision finds the red blocks and center. An optional ONNX keypoint network can be fused with the classical center (see `laser/KEYPOINT_CENTER_MODEL.md`).
- Tracking runs in world coordinates with a Kalman-style filter. Aiming accounts for the time the gimbal needs to reach the target angle, and a distance-based static correction is available.
- Camera intrinsics, hand-eye transform, laser mounting, target dimensions and HSV thresholds all belong to the team's own setup. Recalibrate or retune every one of them.
- Coarse drone finding is not described as part of the main program. The README says the coarse camera, drone detection model and gimbal coordination depend on each team's design.
- The README gives no accuracy, range, frame rate or latency results. It says prediction and tracking still need checking against real delay, gimbal performance and target motion.
- The README's hardware and computing platform sections are empty, so the camera model, lens, laser, gimbal and computer are unknown.
- The README cites `docs/` files for boresight calibration, serial protocol and motion timing, but the top-level listing has no `docs/` folder. Use the source code and `test/README.md` instead.
- There is no `model/` folder in the listing. The README says weights will be released once organized, yet also links to another repository for the model, so check there first.
- MIT license. The prediction logic draws on open-source auto-aim code; listed references include `TongjiSuperPower/sp_vision_25`, `WUST-RM/awakening` and `BreCaspian/LaserTracking-2026`.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
