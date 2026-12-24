# vision_assessment_2026: auto-aim starter code for a vision group recruit test (2026)

<!-- source: https://github.com/Justin186/vision_assessment_2026 -->
<!-- section: vision/tutorials -->
<!-- about: C++ starter code without ROS for a 2026 vision recruit test: YOLOv5 armor plate detector, model and test video supplied; trainees write PnP and an optional aimer. -->

C++ exercise from an unnamed team's vision group for its second-round recruit test. It supplies a YOLOv5 armor plate detector class, a model, a test video and camera parameters. Trainees write the main loop and the PnP solver; aiming with prediction is optional. It is deliberately incomplete and is not a finished auto-aim.

[Repository](https://github.com/Justin186/vision_assessment_2026) · C++ · 2026 · license: not stated · last change 2026-04-16

## What you need

- Ubuntu (dual boot recommended, version not stated)
- OpenVINO (the README links the 2026.1.0 APT install page)
- g++, CMake, git
- OpenCV (`libopencv-dev`)
- Eigen3 (`libeigen3-dev`)
- fmt and spdlog (`libfmt-dev`, `libspdlog-dev`)
- yaml-cpp (`libyaml-cpp-dev`)

## Build and run

1. Install OpenVINO on Ubuntu through APT, using the link in the README.
2. Install the rest: `sudo apt install -y git g++ cmake libopencv-dev libfmt-dev libeigen3-dev libspdlog-dev libyaml-cpp-dev`
3. Fill in the TODO parts of `src/main.cpp`: load the test video from `assets/`, run the YOLOv5 class on each frame, draw the detected armor plates and show them with `imshow`.
4. Complete `src/solver.cpp`: read `camera_matrix` and `distort_coeffs` from `configs/infantry.yaml`, pick 3D points by `ArmorType` (large or small plate), call `cv::solvePnP`, then show x, y, z on the video.
5. Configure with `cmake -B build`, then build with ``make -C build/ -j`nproc` ``.
6. Optional: add your own `Aimer` class that takes timestamps and 3D positions and outputs gimbal yaw and pitch, with an EKF or a first- or second-order derivative predictor.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Justin186/vision_assessment_2026/blob/main/README.md) | Task description, dependencies and build commands (Chinese) |
| `src/main.cpp` | Entry point with TODO parts for video reading, detection and display |
| `include/yolov5.hpp` | YOLOv5 wrapper class; read its function signatures first |
| `include/solver.hpp` | Interface of the PnP solver |
| `src/solver.cpp` | PnP solver functions the trainee must complete |
| `configs/infantry.yaml` | Camera matrix, distortion coefficients, and camera-to-gimbal rotation and translation |
| [`assets/`](https://github.com/Justin186/vision_assessment_2026/tree/main/assets) | Infantry test video and model files, including `0526.xml` |
| [`CMakeLists.txt`](https://github.com/Justin186/vision_assessment_2026/blob/main/CMakeLists.txt) | Build configuration |
| [`tools/`](https://github.com/Justin186/vision_assessment_2026/tree/main/tools) | Listed at top level; the README does not describe its contents |

## Good to know

- The README says this year's vision design drops both classical vision and ROS 2 in favor of plain C++ with neural network detection, for performance and stable observations.
- The YOLOv5 wrapper is described as running stably in the team's previous-generation project. No accuracy, frame rate or latency figures are given.
- The README names the test video both `assets/infantry.mp4` and `infantry.avi`. Check the real file name before writing the video loading code.
- The gimbal frame is X forward, Y left, Z up. `R_camera2gimbal` and `t_camera2gimbal` in `configs/infantry.yaml` convert camera coordinates to it.
- There is no preset file for the aimer. If prediction is too hard, the task accepts yaw and pitch computed from the target's current position.
- The README gives no command for starting the built program and does not name the executable; look in `CMakeLists.txt`.
- The README describes no live camera input and no link to the embedded controller. The described work runs on a recorded video.
- To use another camera or robot, replace the camera matrix, distortion coefficients and camera-to-gimbal transform in `configs/infantry.yaml`.
- No license is stated, so ask the author about reuse. The repository was created and last changed on 2026-04-16, and the team is not named.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
