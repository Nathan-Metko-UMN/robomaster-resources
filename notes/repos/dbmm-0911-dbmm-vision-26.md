# IMCA Vision: standalone auto-aim with YOLO11n-pose and gimbal MPC (team not stated)

<!-- source: https://github.com/dbmm-0911/dbmm_vision_26 -->
<!-- section: vision/auto-aim -->
<!-- about: C++20 auto-aim for MindVision cameras with YOLO11n-pose armor detection, PnP, tracking and gimbal MPC over serial, using TensorRT RTX or OpenVINO. -->

C++20 auto-aim program for a real gimbal. It reads a MindVision camera, detects armor plates, solves PnP, tracks the target robot, computes trajectory and sends MPC angle commands over serial. Robot type and team are not stated. The README gives no accuracy or hit-rate results.

[Repository](https://github.com/dbmm-0911/dbmm_vision_26) · C++ · license: not stated · last change 2026-12-22

## What you need

- MindVision industrial camera and MindVision SDK
- Embedded controller that sends gimbal attitude over serial, accepts angle commands and closes the angle loop
- CMake 3.18+ and a C++20 compiler
- OpenCV with core, imgproc, imgcodecs, highgui, dnn, calib3d
- Eigen 3.4, PangoCairo, a thread library
- GPU backend: CUDA Toolkit and TensorRT RTX SDK (example path uses 1.7.1.116)
- CPU backend: OpenVINO

## Build and run

1. Configure for GPU: `cmake -S . -B build -DMVSDK_ROOT=/path/to/MindVisionSDK -DCMAKE_BUILD_TYPE=Release -DIMCA_WITH_TENSORRT_RTX=ON -DTENSORRT_RTX_ROOT=<sdk dir>`. Add `-DCUDAToolkit_ROOT=/usr/local/cuda` if CUDA is not found.
2. For OpenVINO, add `-DIMCA_WITH_OPENVINO=ON -DOpenVINO_DIR=<dir with OpenVINOConfig.cmake>`. For CPU only, also set `-DIMCA_WITH_TENSORRT_RTX=OFF`.
3. Build: `cmake --build build --target imca_vision tensorrt_inference_test -j6`. For OpenVINO, build `openvino_inference_test` instead of the TensorRT test.
4. Edit `yaml/imca_vision.yaml`: `detector.backend` is `cuda` (default) or `openvino`; match input width and height to the model; set camera extrinsics and serial port (default `/dev/ttyUSB0`).
5. Time inference without hardware: `./build/tensorrt_inference_test yaml/imca_vision.yaml` (or `openvino_inference_test`).
6. Run regression tests: `cmake -S . -B build -DBUILD_TESTING=ON`, `cmake --build build -j6`, then `ctest --test-dir build --output-on-failure`.
7. For a first hardware run, set `gimbal.enabled: 0` so the program only receives feedback. By default it sends angle commands to the gimbal.
8. Start: `./build/imca_vision yaml/imca_vision.yaml`. Add `--headless` to run without a window; stop that mode with SIGINT or SIGTERM.

## Where things are

| Path | What is there |
|---|---|
| `yaml/imca_vision.yaml` | Main settings: camera input, detector, light bars, PnP, extrinsics, tracker, association, gimbal MPC |
| [`observation/`](https://github.com/dbmm-0911/dbmm_vision_26/tree/main/observation) | Inference, light bar refinement, PnP and 3D observation code |
| `observation/observation_pipeline.cpp` | Turns detections into 3D observations for each frame; entry point is `ObservationPipeline::process` |
| `observation/armor_pose_detector.cpp` | Armor plate inference with TensorRT RTX and OpenVINO; decoding is in `armor_pose_decode.cpp` |
| `observation/pnp_solver.cpp` | Distortion projection, PnP pose solving and quality checks |
| [`src/`](https://github.com/dbmm-0911/dbmm_vision_26/tree/main/src) | Tracker updates and control scheduling |
| `io/README.md` | Serial protocol, buffering and matching of attitude to image time |
| [`io/`](https://github.com/dbmm-0911/dbmm_vision_26/tree/main/io) | Serial code; also builds separately as receive and send tools |
| `camera/README.md` | Camera SDK and device notes |
| [`models/`](https://github.com/dbmm-0911/dbmm_vision_26/tree/main/models) | Default location of the armor detection models |
| [`tests/`](https://github.com/dbmm-0911/dbmm_vision_26/tree/main/tests) | Test code |
| [`CMakeLists.txt`](https://github.com/dbmm-0911/dbmm_vision_26/blob/main/CMakeLists.txt) | Build options and targets |

## Good to know

- The default MPC is kinematic: it runs every 1 ms and predicts 40 steps of 10 ms. Only angle commands are sent over serial.
- Yaw is limited to +/-90 degrees and pitch to +/-40 degrees around a fixed serial zero. The 475 deg/s speed limit and the acceleration limits are planning constraints; measure what your gimbal can really do.
- The base attitude is assumed fixed, and IMU zero must match the mechanical center. If the base rotates independently, you must add base attitude or joint feedback.
- The default GPU model is a 960 x 960 TensorRT engine, `armor_yolo11n_pose_960_fp16_rtx.engine`. OpenVINO options are a 960 FP16 ONNX model and 640 FP32 or INT8 IR models; keep each XML and BIN file together.
- The inference test uses random images: 5 warm-up frames, then 50 timed frames. It does not measure detection accuracy, and the README lists no timing results.
- With `BUILD_TESTING` on, `control_scheduler_test` runs two 5 s synthetic scenarios, `smooth` and `step`, and can write timing to CSV without hardware.
- Environment variables tune the runtime: `EKF_CONTROL_CPU` pins the control thread, `EKF_CONTROL_FIFO_PRIORITY` requests real-time priority, `EKF_TIMING_CSV` logs stage timing, `EKF_RECORD_DIR` records frames.
- The README does not cover the operating system, tested computer, camera model, model training or data, calibration steps, or a fire command.
- No license is stated. The repository was created 2026-12-15 and last changed 2026-12-22, has 0 stars, and its GitHub description is `Learning_RoboMaster_vision`.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
