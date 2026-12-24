# rm_vision: offline armor plate detection and 2D tracking in ROS 2 (training project)

<!-- source: https://github.com/causiniris/rm_vision -->
<!-- section: vision/armor-detection -->
<!-- about: ROS 2 Jazzy training project that compares OpenCV and YOLO armor plate detection on recorded video with 2D Kalman/SORT tracking, plus a pinhole/fisheye camera calibration tool. -->

A vision training assignment that runs OpenCV light-bar matching and a YOLO ONNX model side by side on recorded video, each with its own Kalman/SORT tracker, and writes a three-panel comparison video. Tracking is 2D only; the README leaves 3D PnP pose solving to future work. Author team is not stated.

[Repository](https://github.com/causiniris/rm_vision) · C++ · license: not stated · last change 2026-03-05

## What you need

- ROS 2 Jazzy
- OpenCV 4.x
- cv_bridge
- C++ toolchain with colcon
- Calibration tool only: a camera and a printed 9x6 checkerboard

## Build and run

1. Place the repository at `~/rm_vision`, the workspace root the README assumes.
2. Build from the workspace root: `colcon build --packages-select rm_perception`
3. Load the environment: `source install/setup.bash`
4. Start all 5 nodes: `ros2 launch rm_perception vision_bringup.launch.py`. The image source node starts 3 seconds late so the message queues can connect first.
5. When the run ends, open `perception_demo_perfect.avi` in the workspace root. It shows the original image, the OpenCV track and the YOLO track.
6. Optional, build the calibration tool without ROS 2: ``g++ src/rm_perception/tools/camera_calibration/live_calibrator.cpp -o live_calibrator `pkg-config --cflags --libs opencv4` ``
7. Run `./live_calibrator`, choose the pinhole or fisheye model, press `S` to capture a checkerboard view and `C` to compute. Results go to `src/rm_perception/config/camera_params.yaml`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/causiniris/rm_vision/blob/main/README.md) | Architecture, tuning strategy, notes on the failed EKF, build and run commands (Chinese) |
| `src/rm_perception/` | The ROS 2 package with the detection, tracking and visualization nodes |
| `src/rm_perception/tools/camera_calibration/live_calibrator.cpp` | Standalone live camera calibration tool, pinhole or fisheye |
| `src/rm_perception/config/camera_params.yaml` | Calibration output: camera matrix, distortion coefficients and model_type |
| [`videos/`](https://github.com/causiniris/rm_vision/tree/main/videos) | Video folder; contents not listed, probably the recorded test footage |

## Good to know

- Five nodes: image source, OpenCV detector, neural network detector, predictor and visualizer. Queues are 1000 messages deep to avoid dropped frames offline; that depth can add latency on a live robot.
- The author tried a hand-written EKF with a CTRV (constant turn rate and velocity) model for spinning robots. The filter diverged and track IDs multiplied.
- The author's explanation: seen level from the side, a spinning armor plate moves in the image like simple harmonic motion, so a 2D circular motion model does not fit. The project went back to a linear constant-velocity filter.
- YOLO track tuning: lower measurement noise R, tracks kept for 10 missed frames, confirmed after 2 frames.
- OpenCV track tuning: very high R, tracks kept for 5 frames, confirmed after 4 frames. The README says this detector is fast but gives false positives under changing ambient light.
- The README describes only recorded-video input. It covers no live camera node for the pipeline, serial link, gimbal control, trajectory calculation or firing logic.
- The README leaves 3D PnP as future work, yet says the calibration file is for a PnP node. Check the source before expecting one.
- No accuracy, frame rate or latency figures are given. The README also does not say which YOLO version is used, how it was trained, or where the ONNX file is.
- No license is stated, so reuse terms are unclear; ask the author before copying code. The repository was created 2026-02-25 and last changed 2026-03-05.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
