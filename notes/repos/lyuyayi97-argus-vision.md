# Argus Vision: ROS 2 armor plate detector and distance bench for the RDK X5

<!-- source: https://github.com/Lyuyayi97/argus-vision -->
<!-- section: vision/armor-detection -->
<!-- about: ROS 2 C++ armor plate detector for the RDK X5 with a Hikvision camera, a four-keypoint ONNX model on the CPU, and PnP distance; model file not included. -->

C++17 ROS 2 nodes that read a Hikvision camera, find armor plates with a four-keypoint ONNX model, and compute distance by PnP. The GitHub description says it is for sentry vision; the README describes a bench setup. No tracking, aiming or gimbal control is described. Team not stated.

[Repository](https://github.com/Lyuyayi97/argus-vision) · C++ · license: not stated · last change 2026-12-13

## What you need

- RDK X5 board
- ROS 2 Humble
- Hikvision camera with the Linux AArch64 MVS SDK, assumed at /opt/MVS
- OpenCV development package
- yaml-cpp development package
- ONNX Runtime (version not stated)
- Infantry V8 FP32 armor model in ONNX format, from SZURPVision
- Camera calibration YAML made at 1280x1024

## Build and run

1. Put the repository in a ROS 2 workspace as `src/robomaster_bench`, then load ROS 2 Humble on the board.
2. Build: `colcon build --packages-select robomaster_bench --cmake-args -DCMAKE_BUILD_TYPE=Release -DMVS_ROOT=/opt/MVS`, then `source install/setup.bash`.
3. If the SDK is laid out differently, set `MVS_INCLUDE_DIR` and `MVS_LIBRARY`. Without the SDK, only the detector node is built.
4. Get the model file and place it at `models/armor_infantry_v8_fp32.onnx` in the package source folder, the path used in the README commands.
5. Test without a camera: `bash run_armor.sh --view-video`. This needs a sample video; the README uses `samples/sample_armor.mp4`.
6. Close any MVS client, then start the camera: `ros2 run robomaster_bench mvs_camera_cpp --ros-args -p calibration:=/absolute/path/camera.yaml`. Leave out `calibration` for the first calibration.
7. Calibrate your own camera. `qt_preview.py` can preview the image and export the calibration YAML.
8. Run camera, detector, distance and live window together: `bash run_armor.sh ~/robomaster_cpp_ws/camera.yaml`. Optional variables go in front, e.g. `EXPOSURE_US=3000 THREADS=6`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Lyuyayi97/argus-vision/blob/main/README.md) | Build steps, model format, topics, parameters and the 2026-12-04 changes (Chinese) |
| [`armor_detector.cpp`](https://github.com/Lyuyayi97/argus-vision/blob/main/armor_detector.cpp) | Detector node: ONNX inference, PnP distance, live window |
| [`mvs_camera.cpp`](https://github.com/Lyuyayi97/argus-vision/blob/main/mvs_camera.cpp) | C++ Hikvision camera node |
| [`mvs_camera.py`](https://github.com/Lyuyayi97/argus-vision/blob/main/mvs_camera.py) | Python file for the MVS camera, by its name; not described in the README |
| [`run_armor.sh`](https://github.com/Lyuyayi97/argus-vision/blob/main/run_armor.sh) | Starts camera, detector, distance and window, or the sample video view |
| [`qt_preview.py`](https://github.com/Lyuyayi97/argus-vision/blob/main/qt_preview.py) | Camera preview and calibration YAML export |
| [`run_calibration.sh`](https://github.com/Lyuyayi97/argus-vision/blob/main/run_calibration.sh) | Calibration script, by its name; not described in the README |
| [`diag_distance.py`](https://github.com/Lyuyayi97/argus-vision/blob/main/diag_distance.py) | Distance diagnosis script, by its name; not described in the README |
| [`CMakeLists.txt`](https://github.com/Lyuyayi97/argus-vision/blob/main/CMakeLists.txt) | Build file; skips the camera node if the MVS SDK is not found |

## Good to know

- Inference uses ONNX Runtime on the CPU, by default with the core count minus 2 threads. The backend for the board's AI accelerator (BPU) is not written yet.
- The README refers to a model and a sample video, but neither is in the file list. It links to SZURPVision/26_NNDeployment_Lib_and_Detection_Models for the model description.
- Model input is [1,3,480,640] and output is [1,21,6300]: 4 colors, 9 armor classes and 4 keypoints. The upstream V5 model uses another tensor format and is rejected by a format check.
- Plate size is chosen by class: small 0.134 x 0.054 m, large 0.14 x 0.125 m. `large_armor_classes` defaults to [1, 8] (hero, large base). Add 3/4/5 for balancing infantry with large plates.
- Check the large plate size before trusting distances: its 0.14 m width is almost the same as the small plate's 0.134 m. `light_spacing_m` and `light_length_m` override both values.
- PnP needs a matching calibration. If it is missing, the four points fail the geometry check, or the error exceeds `max_reprojection_px`, only the 2D result is published.
- Plates seen nearly face-on can give two valid poses. The node picks the one with lower reprojection error; the README says to verify this against known bench angles.
- `/armor/detections`: JSON with box, class, points, distance. `/armor/raw_poses`: poses. `/armor/debug_image`: overlay, only if subscribed. Setting `bench_axis` and `bench_zero_normal` adds a plate angle (`bench_raw_rad`, `bench_filtered_rad`) for a single plate.
- The README gives no measured frame rate or distance error; it only says the FP32 model ran on samples on the X5. No license is stated, so ask the author about reuse.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
