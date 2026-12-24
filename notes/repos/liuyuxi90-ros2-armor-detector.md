# ros2-armor-detector: ROS2 Humble armor plate detector with LeNet digit recognition

<!-- source: https://github.com/liuyuxi90/ros2-armor-detector -->
<!-- section: vision/armor-detection -->
<!-- about: C++ ROS2 Humble node that detects armor plates with OpenCV, reads digits with a LeNet on CPU, and outputs 3D position at about 90 fps. -->

A single C++ ROS2 node that finds armor plates in a video or Hikrobot camera stream, reads the digit with a LeNet model, and computes the plate's 3D position. It covers detection only, with no tracking or gimbal control described. Published by GitHub user liuyuxi90; team and robot type are not stated.

[Repository](https://github.com/liuyuxi90/ros2-armor-detector) · C++ · license: not stated · last change 2025-10-12

## What you need

- Ubuntu 22.04
- ROS2 Humble
- OpenCV 4.x
- LibTorch, CPU build (build commands expect it in `~/libtorch`)
- PyTorch, CPU build
- Hikrobot industrial camera with the MVS SDK installed
- RViz2 for viewing results

## Build and run

1. Clone into the workspace: `cd ~/ros2_ws/src`, then `git clone https://github.com/liuyuxi90/ros2-armor-detector.git`.
2. Set up the shell: `source /opt/ros/humble/setup.bash`, `export CMAKE_PREFIX_PATH=~/libtorch:$CMAKE_PREFIX_PATH`, `export OpenCV_DIR=/usr/lib/x86_64-linux-gnu/cmake/opencv4`.
3. Build from `~/ros2_ws` with `colcon build`, then run `source install/setup.bash`.
4. Start with a video file: `ros2 launch armor_detector detector.launch.py data_source:=video`.
5. Or start with the camera: `ros2 launch armor_detector detector.launch.py data_source:=camera`.
6. In a new sourced terminal, run `rviz2` to see the boxes, digits and 3D markers.
7. In another sourced terminal, run `ros2 topic echo /fps` to read the frame rate.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/liuyuxi90/ros2-armor-detector/blob/main/README.md) | Feature list, requirements, build and launch commands (Chinese) |
| [`src/`](https://github.com/liuyuxi90/ros2-armor-detector/tree/main/src) | Source folder; by its name and the README, where the `armor_detector` ROS2 node should be |
| [`armor_project/`](https://github.com/liuyuxi90/ros2-armor-detector/tree/main/armor_project) | Model training part for the digit classifier; the dataset is not included |

## Good to know

- Pipeline: OpenCV color filtering and contour analysis find the plate, `solvePnP` gives X, Y, Z in the camera frame, and LeNet classifies the digit.
- The network also rejects false detections: a candidate classified as `9neg` is not drawn.
- LeNet is trained in PyTorch, exported to TorchScript (`.pt`), and run inside the C++ node through LibTorch.
- The author reports about 90 fps with CPU inference and names GPU inference as the next step. The test computer, image resolution and detection accuracy are not given.
- Results are published as `Image` and `MarkerArray` messages for RViz2. The README describes no tracking, motion prediction, trajectory compensation or serial link to an embedded controller.
- The training dataset was left out because of its size, so retraining needs your own labeled digit images.
- `solvePnP` relies on the author's measured camera matrix and distortion values. Calibrate your own camera and replace them; the README does not say where they are set.
- The README does not say how to set the video file path or the model path, or whether the MVS SDK is needed for video-only use.
- No license is stated. The repository was created and last changed on 2025-10-12.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
