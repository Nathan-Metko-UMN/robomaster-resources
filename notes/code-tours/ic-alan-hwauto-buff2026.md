# Code tour: HWauto_buff2026: power rune auto-aim library, Zhejiang University Hello World, RM2026

<!-- source: https://github.com/IC-Alan/HWauto_buff2026 -->
<!-- section: vision/energy-rune -->
<!-- about: C++20 power rune auto-aim library from Zhejiang University (RM2026): TensorRT keypoint detection, IPPE PnP, Kalman and RANSAC sine tracking, and hit point prediction, without ROS 2. -->

C++20 library that detects power rune blades with TensorRT, solves their pose, tracks rotation and predicts a future hit point. It runs on an onboard computer with an NVIDIA GPU, without ROS 2. The vision chain is complete and has a video demo. Camera driver, frame transforms, trajectory solving, gimbal output and fire control are not included.

[Repository](https://github.com/IC-Alan/HWauto_buff2026) · Hello World (Zhejiang University) · 2026 · license: MIT · commit `b499247` of 2026-08-09 · [README notes](../repos/ic-alan-hwauto-buff2026.md)

## How it runs

1. Start-up, `examples/example.cpp`: reads three YAML files from `BUFF_ALGO_CONFIG_DIR`, takes optional video, output, engine and confidence arguments, then builds detector, selector, PnP solver, tracker and predictor. Everything runs in one loop.
2. Inference, `src/detector/buff_detector.cpp`: `detect_with_keypoints()` takes a `CV_8UC3` BGR frame, letterboxes it to 640x384, scales to 0..1, swaps to RGB, copies to the GPU, runs `enqueueV3` and waits for the result.
3. Decoding, `src/detector/detector_common.cpp`: `decode_detections()` reads 5040 rows of 26 floats (box, 4 class scores, 9 keypoints), filters by confidence, applies per-class NMS and averages keypoint pairs 0-7 into top, left, bottom, right points.
4. Selection, `src/selector/buff_selector.cpp`: `select_buffs()` keeps blades of the configured color that are `INACTIVATE`, runs IPPE PnP on each and appends the one closest to the optical axis to `dst`.
5. Pose, `src/locate/buff_pnp_solver.cpp`: `solve_pnp()` gets two IPPE solutions and converts them to x forward, y left, z up. The first frame, or the first after a miss, picks the lower reprojection error; later frames pick the one nearest the last pose.
6. Observation, `src/tracker/buff_tracker.cpp`: the `Buff` constructor places the R center 0.7 m from the blade using the PnP rotation, then computes `roll` with `atan2`. The caller hands it to `BuffTracker::push()`.
7. State machine, `src/tracker/tracker_status.cpp`: `BuffTracker::update(timestamp)` moves between `LOST`, `CONVERGING`, `TRACKING` and `TEMP_LOST`. Its callbacks initialize, predict or update the observer for the current mode.
8. Small rune, `src/tracker/buff_tracker.cpp`: `SmallBuffObserver` runs a constant-velocity `KF<1>` on roll. Near vertical blade positions, or on jumps above 45.8 deg, it overwrites the angle and keeps the speed.
9. Big rune, `src/tracker/ransac_filter.cpp`: `BigBuffObserver` turns roll differences into speeds, and `RansacSineFitter` fits `A*sin(omega*t+phi)+C` every accepted frame. The fit is used once it has 100 inliers. Measured roll is not filtered.
10. Output, `src/predictor/buff_predictor.cpp`: `predict_position(dt)` adds the state age to `dt`, integrates constant or sine speed, and returns a point on a 0.7 m circle around the R center. The example passes 0.1 s and discards the result.

## Read in this order

| File | What is there |
|---|---|
| [`examples/example.cpp`](https://github.com/IC-Alan/HWauto_buff2026/blob/b499247e8dea4d10baee6825518287430d6e8f96/examples/example.cpp) | Full call order on a video file. Start here; also holds the placeholder camera matrix. |
| [`include/buff_algo/common/types.hpp`](https://github.com/IC-Alan/HWauto_buff2026/blob/b499247e8dea4d10baee6825518287430d6e8f96/include/buff_algo/common/types.hpp) | `BuffDetection`, `Pose3f`, `BuffState`, color and mode enums, rune dimensions, PnP object points. |
| [`config/detector/detector.yaml`](https://github.com/IC-Alan/HWauto_buff2026/blob/b499247e8dea4d10baee6825518287430d6e8f96/config/detector/detector.yaml) | Engine path, confidence and NMS thresholds, small or big rune mode, target color. |
| [`config/tracker/tracker.yaml`](https://github.com/IC-Alan/HWauto_buff2026/blob/b499247e8dea4d10baee6825518287430d6e8f96/config/tracker/tracker.yaml) | Kalman noise, RANSAC limits, jump angle, state machine frame counts. |
| [`src/detector/buff_detector.cpp`](https://github.com/IC-Alan/HWauto_buff2026/blob/b499247e8dea4d10baee6825518287430d6e8f96/src/detector/buff_detector.cpp) | TensorRT engine loading, CUDA buffers, preprocessing and inference. |
| [`src/detector/detector_common.cpp`](https://github.com/IC-Alan/HWauto_buff2026/blob/b499247e8dea4d10baee6825518287430d6e8f96/src/detector/detector_common.cpp) | Letterbox, output decoding, keypoint restoration, NMS. No CUDA code. |
| [`src/selector/buff_selector.cpp`](https://github.com/IC-Alan/HWauto_buff2026/blob/b499247e8dea4d10baee6825518287430d6e8f96/src/selector/buff_selector.cpp) | Color and activation filter, then choice of the blade nearest the image axis. |
| [`src/locate/buff_pnp_solver.cpp`](https://github.com/IC-Alan/HWauto_buff2026/blob/b499247e8dea4d10baee6825518287430d6e8f96/src/locate/buff_pnp_solver.cpp) | IPPE PnP, camera axis conversion, choice between the two mirror solutions. |
| [`src/tracker/buff_tracker.cpp`](https://github.com/IC-Alan/HWauto_buff2026/blob/b499247e8dea4d10baee6825518287430d6e8f96/src/tracker/buff_tracker.cpp) | `Buff` observation, `SmallBuffObserver`, `BigBuffObserver`, `BuffTracker`. The core of the library. |
| [`src/tracker/tracker_status.cpp`](https://github.com/IC-Alan/HWauto_buff2026/blob/b499247e8dea4d10baee6825518287430d6e8f96/src/tracker/tracker_status.cpp) | Tracking state machine with change and remain callbacks. |
| [`src/tracker/ransac_filter.cpp`](https://github.com/IC-Alan/HWauto_buff2026/blob/b499247e8dea4d10baee6825518287430d6e8f96/src/tracker/ransac_filter.cpp) | RANSAC sine fit of big rune speed. |
| [`src/tracker/kalman_filter.cpp`](https://github.com/IC-Alan/HWauto_buff2026/blob/b499247e8dea4d10baee6825518287430d6e8f96/src/tracker/kalman_filter.cpp) | Constant-velocity Kalman filter template, built for 1, 2 and 3 measured dimensions. |
| [`include/buff_algo/common/ema_filter.hpp`](https://github.com/IC-Alan/HWauto_buff2026/blob/b499247e8dea4d10baee6825518287430d6e8f96/include/buff_algo/common/ema_filter.hpp) | Moving average used to smooth the R center. |
| [`src/predictor/buff_predictor.cpp`](https://github.com/IC-Alan/HWauto_buff2026/blob/b499247e8dea4d10baee6825518287430d6e8f96/src/predictor/buff_predictor.cpp) | Extrapolates roll and returns the future hit point. |
| [`config/predictor/predictor.yaml`](https://github.com/IC-Alan/HWauto_buff2026/blob/b499247e8dea4d10baee6825518287430d6e8f96/config/predictor/predictor.yaml) | Empty node. `BuffPredictor` ignores it. |
| [`CMakeLists.txt`](https://github.com/IC-Alan/HWauto_buff2026/blob/b499247e8dea4d10baee6825518287430d6e8f96/CMakeLists.txt) | Builds the `buff_algorithm` target and the example. Its content was not shown for this tour. |

## To run it on your robot

- Camera: replace `kCameraMatrix` (800 px focal length, 1280x768 image) and zero `kDistortion` in `examples/example.cpp`. Call `set_camera_matrix()` on both `BuffSelector` and `BuffPnPSolver`, using double-precision matrices as the example does.
- Frames: transform each `Pose3f` from the camera frame to one that does not turn with the gimbal before building `Buff`. The library leaves this out; `examples/example.cpp` skips it, so gimbal motion would look like rune motion.
- Model: convert `buff.onnx` to `buff.engine` with `trtexec` (README command), then set `buff_model_name` in `config/detector/detector.yaml`. The file list seen here did not show the ONNX file or test video, so check that you have them.
- Own network: input must be [1,3,384,640] and output [1,5040,26], float32. Class order, keypoint order and sizes are fixed in `src/detector/buff_detector.cpp`, `src/detector/detector_common.cpp` and `include/buff_algo/detector/buff_detector.hpp`.
- Match data: `buff_mode` (1 small, 2 big) and `buff_color` (0 blue, 1 red) are read once from `config/detector/detector.yaml`. On a robot, drive them at run time with `BuffTracker::set_mode()` and `BuffSelector::update_color()`.
- Timing: pass capture time in seconds to `BuffTracker::update()`. `BuffPredictor::set_state()` takes that time and a base time and adds the gap, so `dt` for `predict_position()` must hold only later delay plus projectile flight time, which you compute.
- Tuning: `config/tracker/tracker.yaml` counts in frames (20 lost, 300 converging, 100 inliers), so retune for your frame rate. Kalman process noise is added per step and not scaled by time.
- Rune geometry: `BUFF_RADIUS` (0.7 m) and `BUFF_WIDTH` (0.114 m, half the panel size) in `include/buff_algo/common/types.hpp`. Speed limits for the big rune are under `ransac` in `config/tracker/tracker.yaml`.

## Worth reusing

- `RansacSineFitter` (`src/tracker/ransac_filter.cpp`): sine speed fit with bounded frequency and amplitude. Needs only Eigen and the C++ standard library.
- `BuffPnPSolver` (`src/locate/buff_pnp_solver.cpp`): planar four-point PnP with mirror solution choice by continuity. Needs OpenCV, Eigen and `types.hpp`.
- `letterbox_image()` and `decode_detections()` (`src/detector/detector_common.cpp`): work with any inference backend giving the same output layout. Need OpenCV and Eigen.
- `TrackerStatus` (`src/tracker/tracker_status.cpp`): four-state tracking logic with callbacks. Needs OpenCV for config loading and termcolor for printing.
- `KF` (`src/tracker/kalman_filter.cpp`): small constant-velocity filter for 1 to 3 measured values. Needs Eigen and OpenCV `FileNode` config.
- `BuffDetector` (`src/detector/buff_detector.cpp`): compact example of loading and running a TensorRT engine. Needs CUDA, TensorRT and OpenCV.

## Watch out

- The README lists defaults `buff_mode` 1 and `buff_color` 1, but `detector.yaml` ships 2 (big rune) and 0 (blue). Comments and the name `robot_color` suggest your own color, but the code matches the detected color: pass the target color, as the README says.
- During `CONVERGING`, one frame without a valid target returns the tracker to `LOST`, and the next detection resets the observer and erases all RANSAC samples. A big rune fit before the 300-frame fallback therefore needs 100 inliers from an unbroken run.
- `best_result_` in `ransac_filter.cpp` changes only when a new fit has more inliers. Old fits are never rescored as samples leave the window. A sample gap above 5 s clears data and moves `t0_` but keeps the old phase.
- In `TEMP_LOST`, big rune roll is advanced but `get_state()` computes `phi` at the last measurement time, so roll and phase disagree. The first missed frame is also not predicted, for both runes.
- `Buff` always sets `yaw` to 0, so the yaw filter carries no information. `predict_position()` holds x constant and rotates in the y-z plane, which is wrong when the rune does not face along the x axis of your frame.
- `detect_with_keypoints()` allocates 5040x26 floats but copies the engine's full output size with no check. An engine with a larger output writes past the buffer. Only the input size is checked.
- Check `status()` before firing: `get_state()` still returns old values when `LOST`. After more than 300 converging frames the big rune enters `TRACKING` without a fit, and prediction then uses the last raw speed.
- Unused settings in `tracker.yaml`: `ekf_roll` is never read; `temp_lost_return_frames`, `err_queue_size` and `approximate_framerate` are read but not used. The small rune leaves `CONVERGING` after one more valid frame, whatever its limit of 20.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
