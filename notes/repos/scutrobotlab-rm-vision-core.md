# rm_vision_core: power rune multi-corner detector, South China Tiger (SCUT), 2025

<!-- source: https://github.com/scutrobotlab/rm_vision_core -->
<!-- section: vision/energy-rune -->
<!-- about: C++20 and OpenCV 4.7.0 power rune detector from South China Tiger (SCUT), 2025, that finds up to 37 corners, handles partly hidden blades, and solves pose with PnP. -->

C++20/OpenCV library from South China Tiger (SCUT) that detects the RoboMaster 2025 power rune, extracts up to 37 corners from targets and fan blades, and solves pose with PnP. It is a trimmed, open-source version of the team's SRVL vision library, with a video-file demo. No ROS.

[Repository](https://github.com/scutrobotlab/rm_vision_core) · C++ · SouthChinaTiger (South China University of Technology) · 2025 · license: not stated · last change 2025-08-30 · **[Code tour](../code-tours/scutrobotlab-rm-vision-core.md)**

## What you need

- Ubuntu 22.04 (recommended)
- g++ 11 or newer with C++20
- CMake 3.15 or newer
- OpenCV 4.7.0, built from source with opencv_contrib
- Ceres Solver 3.x
- Eigen3
- Team computer: Ryzen 7 5800H
- Team camera: Hikvision MV-CS016 with Hikvision 5 mm lens
- Team serial link: CH340 USB-to-serial module

## Build and run

1. Install tools: `sudo apt install -y build-essential cmake git pkg-config`
2. Install OpenCV dependencies: `sudo apt install -y libgtk-3-dev libavcodec-dev libavformat-dev libswscale-dev libtbb2 libtbb-dev libjpeg-dev libpng-dev libtiff-dev libdc1394-22-dev`
3. Build and install OpenCV from the `4.7.0` tags of `opencv` and `opencv_contrib`, with `OPENCV_EXTRA_MODULES_PATH` set to the contrib modules. Check with `pkg-config --modversion opencv4`.
4. Install Ceres dependencies: `sudo apt install -y libgoogle-glog-dev libgflags-dev libeigen3-dev libsuitesparse-dev`
5. Clone Ceres Solver from `https://ceres-solver.googlesource.com/ceres-solver`, check out a stable version (README uses `3.0.0`), then build and `sudo make install`.
6. For your own camera, put its intrinsics and distortion values in `common/camera/include/vc/camera/yml/CameraParam.yml`.
7. From the repository root: `mkdir -p build && cd build && cmake .. -DCMAKE_BUILD_TYPE=Release && make -j$(nproc)`
8. Run the demo on a recorded video, from the repository root: `cd bin && ./VisCore_rune_detect_demo_exe -i <video path>`

## Where things are

| Path | What is there |
|---|---|
| `examples/rune_detect_demo/` | Demo program: `main.cpp` entry point and demo logic |
| `modules/detector/rune_detector/src/` | Main detector: candidate search, matching, rune extraction, PnP data |
| `modules/detector/rune_detector/include/vc/detector/yml/RuneDetectorParam.yml` | Detector settings |
| `modules/feature/rune_fan/src/` | Fan blade corner extraction: `hump_*.cpp` files, plus active, inactive and incomplete blades |
| `modules/feature/rune_target/src/` | Corner extraction for active and inactive targets |
| `modules/feature/rune_center/` | Detection of the center R mark |
| `modules/feature/rune_group/src/` | PnP pose (`pnp_calc.cpp`), EKF filter and filter fusion |
| `modules/feature/rune_tracker/` | Rune tracking unit and its settings |
| `common/camera/include/vc/camera/yml/CameraParam.yml` | Default camera intrinsics and distortion |
| `common/core/` | Logging, YAML parameter manager, parameter plots and debug windows |
| `common/math/include/vc/math/` | Geometry helpers, pose nodes, 6D transforms |
| `common/modules/` | Base interfaces for detectors and feature nodes |

## Good to know

- Blade method: treat the pattern as five light bars, find each bar's center line, and intersect the lines to get six corners. Center lines stay nearly fixed when the thresholded shape grows or shrinks.
- Bars are found by turning the contour into a 4-connected chain code, converting it to filtered direction angles, and pairing segments 180 degrees apart. Near-straight points are merged first to cut computation.
- Stated accuracy: 1 to 3 px overall, and 1 to 2 px for blades in a 200 x 200 px ROI, versus 2 to 8 px for traditional methods. No frame rate or hit rate is given.
- A fully visible blade gives 6 corners. A partly hidden or blurred blade falls back to 3, so pose solving can continue.
- Known weakness: with only one target lit and no blade detected, the pose jitters clearly. It settles once a second target lights and blade corners are available.
- Thresholding runs on the full frame with a manually tuned exposure threshold, so lighting changes affect it strongly. The team planned to add a neural network later.
- The demo clips, unlike the on-robot test, ran without robot IMU attitude, so some pose logic was off. The team expects better results with IMU data on a robot.
- The README does not explain how to connect a live camera, IMU or serial link, and describes no aim prediction or firing control. Expect to write that integration.
- No license is stated, so reuse terms are unclear; ask the team. The README gives a Ceres `3.0.0` checkout but also allows another stable version, so confirm that the tag exists.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
