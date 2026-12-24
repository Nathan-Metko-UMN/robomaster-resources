# Code tour: irmv_detection: GPU armor plate detection node for ROS 2, Illini RoboMaster, 2024

<!-- source: https://github.com/illini-robomaster/irmv_detection -->
<!-- section: vision/armor-detection -->
<!-- about: ROS 2 node in C++ that detects armor plates with YOLO on TensorRT, solves PnP and publishes 3D poses, using zero-copy camera buffers on NVIDIA Jetson. -->

ROS 2 Humble component for an NVIDIA Jetson (JetPack 6) or PC GPU. It runs a YOLO model in TensorRT, finds the armor plate light bars, solves PnP and publishes 3D poses. Unfinished: the node opens a hard-coded video file, and the large-plate PnP path is never used.

[Repository](https://github.com/illini-robomaster/irmv_detection) · Illini RoboMaster (University of Illinois Urbana-Champaign) · 2024 · license: MIT · commit `e487fde` of 2024-01-20

## How it runs

1. Start-up: `src/irm_detector.cpp` registers `irmv_detection::IrmDetector` as a ROS 2 component. The constructor creates node `irmv_detector` and calls `declare_parameters()`.
2. `src/irm_detector.cpp` creates three `YoloEngine` objects. Each loads the `.engine` file, allocates a unified-memory image buffer, records preprocessing and inference in a CUDA graph, and warms up with 50 runs (`src/yolo_engine.cpp`).
3. `src/irm_detector.cpp` loads `config/camera_info.yaml`, builds `PnPSolver`, creates the `/detector/armors` publisher, then starts `VirtualCamera` with the three engine buffers at 200 fps.
4. Producer: `VirtualCamera::stream_thread()` in `src/camera.cpp`, or `MVCamera::trigger_callback()` in `src/mv_camera.cpp`, writes a frame straight into an engine buffer, timestamps it and calls `producer_commit()`.
5. Consumer: `receive_thread()` in the same camera file waits in `get_consumer_buffer()` (`include/irmv_detection/triple_buffer.hpp`), takes the newest frame and calls `IrmDetector::message_callback()`.
6. `YoloEngine::detect()` in `src/yolo_engine.cpp` launches the graph: rotate 180 degrees in place, resize to 640x640, scale to 0-1, HWC to CHW, inference. `parse_output()` scales boxes back to source pixels.
7. `extract_armors()` in `src/irm_detector.cpp` clamps each box to the image, builds an `Armor` from two light bars, and checks center distance divided by mean light length. The middle of this function was not visible.
8. `PnPSolver::solvePnP()` in `src/pnp_solver.cpp` matches the four light bar end points to the small plate model with `cv::SOLVEPNP_IPPE`. It returns the rotation `rvec` and the position `tvec`, which is in meters.
9. `message_callback()` in `src/irm_detector.cpp` publishes `auto_aim_interfaces::msg::Armors` on `/detector/armors`, frame `camera_optical_frame`. Options add latency topics, `/image/*` debug images and `/detector/marker`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/illini-robomaster/irmv_detection/blob/e487fde0fe7c63c98db81284a5f31dbfeb71fa34/README.md) | Requirements, benchmark table, reasons for unified memory and triple buffering, GPU clock commands |
| [`include/irmv_detection/irm_detector.hpp`](https://github.com/illini-robomaster/irmv_detection/blob/e487fde0fe7c63c98db81284a5f31dbfeb71fa34/include/irmv_detection/irm_detector.hpp) | `IrmDetector` class: parameters, publishers, three engines, camera |
| [`src/irm_detector.cpp`](https://github.com/illini-robomaster/irmv_detection/blob/e487fde0fe7c63c98db81284a5f31dbfeb71fa34/src/irm_detector.cpp) | Main logic: start-up, parameter defaults, `message_callback()`, `extract_armors()`, debug output |
| [`include/irmv_detection/armor.hpp`](https://github.com/illini-robomaster/irmv_detection/blob/e487fde0fe7c63c98db81284a5f31dbfeb71fa34/include/irmv_detection/armor.hpp) | `ArmorClass`, `ArmorSize`, `Light` (ratio and tilt test), `Armor` (left/right light sorting) |
| [`include/irmv_detection/yolo_engine.hpp`](https://github.com/illini-robomaster/irmv_detection/blob/e487fde0fe7c63c98db81284a5f31dbfeb71fa34/include/irmv_detection/yolo_engine.hpp) | `YoloEngine` interface, `bbox` struct, GPU buffers |
| [`src/yolo_engine.cpp`](https://github.com/illini-robomaster/irmv_detection/blob/e487fde0fe7c63c98db81284a5f31dbfeb71fa34/src/yolo_engine.cpp) | TensorRT engine loading, NPP preprocessing, CUDA graph, output parsing, box drawing |
| [`include/irmv_detection/triple_buffer.hpp`](https://github.com/illini-robomaster/irmv_detection/blob/e487fde0fe7c63c98db81284a5f31dbfeb71fa34/include/irmv_detection/triple_buffer.hpp) | `TripleBuffer` template using C++20 atomic waiting |
| [`include/irmv_detection/camera.hpp`](https://github.com/illini-robomaster/irmv_detection/blob/e487fde0fe7c63c98db81284a5f31dbfeb71fa34/include/irmv_detection/camera.hpp) | `Camera::Config`, `StampedImage`, `VirtualCamera`, `MVCamera` |
| [`src/camera.cpp`](https://github.com/illini-robomaster/irmv_detection/blob/e487fde0fe7c63c98db81284a5f31dbfeb71fa34/src/camera.cpp) | `VirtualCamera`: loops a video file at a set frame rate |
| [`src/mv_camera.cpp`](https://github.com/illini-robomaster/irmv_detection/blob/e487fde0fe7c63c98db81284a5f31dbfeb71fa34/src/mv_camera.cpp) | `MVCamera`: MindVision camera driver, hardware trigger, SDK callback |
| [`include/irmv_detection/pnp_solver.hpp`](https://github.com/illini-robomaster/irmv_detection/blob/e487fde0fe7c63c98db81284a5f31dbfeb71fa34/include/irmv_detection/pnp_solver.hpp) | Plate sizes: small 135 x 55 mm, large 225 x 55 mm |
| [`src/pnp_solver.cpp`](https://github.com/illini-robomaster/irmv_detection/blob/e487fde0fe7c63c98db81284a5f31dbfeb71fa34/src/pnp_solver.cpp) | Plate corner models, `solvePnP()`, `calculateDistanceToCenter()` |
| [`config/camera_info.yaml`](https://github.com/illini-robomaster/irmv_detection/blob/e487fde0fe7c63c98db81284a5f31dbfeb71fa34/config/camera_info.yaml) | Camera matrix and 5 distortion values for a 640x480 image |
| [`test/`](https://github.com/illini-robomaster/irmv_detection/tree/e487fde0fe7c63c98db81284a5f31dbfeb71fa34/test) | `yolo_test.cpp` (demo and benchmark), `camera_test.cpp` (both cameras), `triple_buffer_test.cpp` |
| [`mvsdk/include/`](https://github.com/illini-robomaster/irmv_detection/tree/e487fde0fe7c63c98db81284a5f31dbfeb71fa34/mvsdk/include) | MindVision camera SDK headers, with many comments in Chinese; error codes are in `CameraStatus.h` |

## To run it on your robot

- Camera source, `src/irm_detector.cpp`: replace the `VirtualCamera` block and its `/mnt/d/.../video_28.mp4` path with the commented-out `MVCamera` lines, or write a new `Camera` subclass for another brand.
- Camera settings, `src/irm_detector.cpp`: `camera_config` sets only size and buffers. Add `exposure_time` and `analog_gain`, which `MVCamera` sends to the camera. `test/camera_test.cpp` uses an exposure of 5000.
- Trigger, `src/mv_camera.cpp`: `CameraSetTriggerMode(h_camera_, 2)` selects hardware trigger. Wire a trigger signal, or use 0 for continuous capture.
- Calibration, `config/camera_info.yaml`: recalibrate at the size you run. The parameter `image_input_size` defaults to 1280x1024 and must equal the real frame size. The parameter `camera_info_url` can point to another file.
- Mounting, `preprocess()` in `src/yolo_engine.cpp`: every frame is rotated 180 degrees with `nppiMirror_8u_C3IR_Ctx`. Remove it if your camera is upright. Calibrate for the same orientation.
- Model, `src/irm_detector.cpp` and `src/yolo_engine.cpp`: build `models/yolov7.engine` with `trtexec`. It needs input `images` at 640x640 and outputs `num_dets`, `det_boxes`, `det_scores`, `det_classes`.
- Classes, `include/irmv_detection/armor.hpp`: the order of `ArmorClass` (`B1` to `B5`, `BO`, `BS`, `R1` to `R5`, `RO`, `RS`) must match your model's class numbers.
- Tuning parameters, `src/irm_detector.cpp`: `binary_threshold` 150, `light.min_ratio` 0.1, `light.max_ratio` 0.4, `light.max_angle` 40 degrees, small plate distance 0.8 to 3.2, large plate 3.2 to 5.5 light lengths.

## Worth reusing

- `include/irmv_detection/triple_buffer.hpp`: small header-only newest-frame buffer between two threads. Needs only C++20. Read the race note in the watch list first.
- `src/yolo_engine.cpp` with its header: TensorRT wrapper with GPU preprocessing in a CUDA graph. Needs TensorRT, CUDA, NPP, OpenCV, `armor.hpp`, `magic_enum.hpp` and `trt_logger.hpp`.
- `VirtualCamera` in `src/camera.cpp`: replays a video as a live camera for bench tests. Needs OpenCV, fmt, `triple_buffer.hpp`, three image buffers, and `CameraDefine.h`, which `camera.hpp` includes.
- `MVCamera` in `src/mv_camera.cpp`: MindVision driver that writes RGB8 frames into caller-supplied buffers. Needs the MindVision SDK, OpenCV and `triple_buffer.hpp`.
- `Light` and `Armor` in `include/irmv_detection/armor.hpp`: light bar geometry and shape test. Needs only OpenCV and C++20.
- `yolo_engine_benchmark` in `test/yolo_test.cpp`: times 30 runs of 10 frames after a 100-frame warm-up. Needs gtest, a built engine file and a 1280x1024 test image.

## Watch out

- `solvePnP()` in `src/pnp_solver.cpp` sets `small_armor = true`, so large plates are solved with the 135 mm model and get a wrong distance.
- `message_callback()` fills only the pose and `distance_to_image_center` in each armor message. The detected class and plate size are not sent, so a tracker cannot tell robots apart.
- `calculateDistanceToCenter()` in `src/pnp_solver.cpp` reads a `CV_64F` matrix with `at<float>`, so the image center, and the published `distance_to_image_center`, are wrong.
- `enemy_color` is declared, but no visible code uses it to drop friendly plates. Part of `extract_armors()` was not visible, so check there before relying on it.
- The visible file list (25 of 29 files) shows no `models` folder, `rm_test.jpg` or launch file. A missing `.engine` file ends the process with `exit(0)`, which looks like success. The `auto_aim_interfaces` package is also needed.
- Color order differs: `MVCamera` outputs RGB8, but `VirtualCamera` passes OpenCV video frames with no BGR to RGB conversion. Red and blue classes may be confused on video.
- `MVCamera` registers its SDK callback before creating `triple_buffer_`. A trigger arriving in that gap would use a null pointer. Start triggers late or reorder `src/mv_camera.cpp`.
- In `triple_buffer.hpp`, `get_consumer_buffer()` clears `consumer_ready_` after the swap. A frame committed between the two is not signaled until the next commit.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
