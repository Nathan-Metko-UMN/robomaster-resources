# HWauto_buff2026: power rune auto-aim library, Hello World (Zhejiang University), RM2026

<!-- source: https://github.com/IC-Alan/HWauto_buff2026 -->
<!-- section: vision/energy-rune -->
<!-- about: C++20 power rune auto-aim library without ROS2 from Zhejiang University's Hello World team (RM2026), with TensorRT keypoint detection, PnP, tracking, prediction, an ONNX model and a test video. -->

C++20 library that detects the power rune in camera images, solves its pose, tracks its rotation and predicts a future hit point. Extracted from the Hello World team's 2026 auto-aim code, without ROS2. It stops at a predicted position: gimbal frame transforms are left to the user.

[Repository](https://github.com/IC-Alan/HWauto_buff2026) · C++ · Hello World (Zhejiang University) · 2026 · license: MIT · last change 2026-08-09 · **[Code tour](../code-tours/ic-alan-hwauto-buff2026.md)**

## What you need

- C++20 compiler and CMake
- NVIDIA GPU with CUDA (version not stated); FP16 support if the model is converted with `--fp16`
- TensorRT, including the `trtexec` tool (version not stated)
- Eigen3
- OpenCV (YAML parameter files and PnP)

## Build and run

1. Convert the model on the target GPU computer: `/usr/src/tensorrt/bin/trtexec --onnx=buff.onnx --saveEngine=buff.engine --fp16 --verbose`
2. Build: `mkdir build && cd build`, then `cmake .. -DCMAKE_BUILD_TYPE=Release` and `make -j$(nproc)`
3. If CMake does not find the libraries, pass `-DTENSORRT_ROOT=...` and `-DCUDA_TOOLKIT_ROOT_DIR=...`
4. In `config/detector/detector.yaml` set `buff_mode` (1 small rune, 2 large rune) and `buff_color` (1 when the blue team shoots the red rune, 0 when the red team shoots the blue rune)
5. From the repository root run `./build/buff_algo_example`. It reads `buff.mp4` and `buff.engine` from the current directory and writes `buff_detected.mp4`. Press `q` or `Esc` to quit
6. To integrate, include the folder with `add_subdirectory` and link the `buff_algorithm` target

## Where things are

| Path | What is there |
|---|---|
| `examples/example.cpp` | Full chain on a video: detect, select, PnP, track, predict; also shows keypoint-only detection |
| `config/detector/detector.yaml` | Model path, confidence and NMS thresholds, rune type, target color |
| `config/tracker/tracker.yaml` | Tracker and RANSAC parameters |
| `config/predictor/predictor.yaml` | Predictor parameters |
| `src/tracker/ransac_filter.cpp` | RANSAC fit of the large rune's sine speed |
| `include/buff_algo/detector/` | TensorRT inference, NMS, keypoint decoding |
| `include/buff_algo/locate/` | BuffPnPSolver, pose from four coplanar points |
| `include/buff_algo/selector/` | BuffSelector, choice of target blade |
| `include/buff_algo/tracker/` | Kalman filters, RANSAC fit, state machine, BuffTracker |
| `include/buff_algo/predictor/` | BuffPredictor, position extrapolation |
| [`buff.onnx`](https://github.com/IC-Alan/HWauto_buff2026/blob/main/buff.onnx) | Trained detection model, to be converted to `buff.engine` |
| [`buff.mp4`](https://github.com/IC-Alan/HWauto_buff2026/blob/main/buff.mp4) | Input video for the example; `buff_detected.mp4` is the example's output name |

## Good to know

- Detector: 4 classes (blue/red, inactive/active) and 9 keypoints. Points 0 to 7 outline the hit plate; midpoints of neighboring pairs give the 4 PnP points. Point 8 is the R center and is not used in PnP.
- Target choice: only inactive blades of the color to shoot are kept, then the one with the smallest angle to the camera axis. IPPE gives two mirrored poses: the first frame takes the lower reprojection error, later frames the pose closest to the previous one.
- Small rune: fixed rotation speed, with separate one-dimensional Kalman filters for roll and yaw. Filter values are forced near the roll singularity at +/-90 degrees.
- Large rune: fits v(t) = A*sin(wt+p) + C with 200 RANSAC iterations, w from 1.884 to 2.0 rad/s, A from 0.78 to 1.045 rad/s, inlier threshold 0.5 rad/s. The fit is accepted at 100 inliers; about 300 points are kept. A Kalman filter tracks yaw.
- The model cannot tell small from large runes, so `buff_mode` must be set in the config. The tracker states are LOST, CONVERGING, TRACKING and TEMP_LOST.
- If the gimbal or chassis turns, transform camera-frame poses into a relatively static frame, such as the chassis yaw frame, before the tracker. Otherwise it cannot separate target motion from gimbal motion. The library does not include this step.
- The library's index entry reports hits around ring 6 at regionals and an unsolved step-response lag. The README itself gives no accuracy, frame rate or latency figures.
- Not described in the README: training data or training code, tested GPU and library versions, camera calibration steps, and gimbal or firing control.
- MIT license. It bundles termcolor (BSD 3-Clause). The README links a `THIRD_PARTY_NOTICES.md` that is missing from the file list. It cites Tongji SuperPower's `sp_vision_25` as a reference.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
