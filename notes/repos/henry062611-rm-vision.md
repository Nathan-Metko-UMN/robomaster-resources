# RM_Vision: armor plate detection and aiming in C++17 with ONNX Runtime (team not stated)

<!-- source: https://github.com/Henry062611/RM_Vision -->
<!-- section: vision/auto-aim -->
<!-- about: C++17 armor plate detector and aiming program using YOLO on ONNX Runtime, light-bar matching and PnP; needs your own model, calibration and gimbal link. -->

Auto-aim vision program that finds armor plates in camera frames, solves their 3D position and outputs gimbal yaw and pitch. Author is GitHub user Henry062611; no team or robot type is named. It has not been calibrated for a real robot, and the link to the gimbal controller is left to you.

[Repository](https://github.com/Henry062611/RM_Vision) · C++ · license: not stated · last change 2026-08-06

## What you need

- Windows with Visual Studio 2022, or Ubuntu with Ninja
- CMake and a C++17 compiler
- OpenCV (`libopencv-dev` on Ubuntu)
- ONNX Runtime; the Windows preset expects 1.28.0
- Your own YOLO armor model exported to ONNX (YOLOv8 output layout)
- Python with Ultralytics, only for exporting a `.pt` model
- A camera; no model is specified

## Build and run

1. Export your trained `best.pt` with `python scripts/export_onnx.py`, in a Python environment that has Ultralytics.
2. Set `detector.model_path` in `config/vision.yaml`, or pass the model path as the third program argument.
3. Windows: change the preset OpenCV and ONNX Runtime paths to yours, then run `cmake --preset windows-vs2022` and `cmake --build --preset windows-debug`.
4. Windows: add the OpenCV and ONNX Runtime DLL folders to `PATH`, then run `.\out\build\windows-vs2022\Debug\rm_vision_app.exe 0 config\vision.yaml`.
5. Ubuntu: run `sudo apt install libopencv-dev cmake ninja-build`, then `cmake --preset ubuntu-ninja -DONNXRUNTIME_ROOT=/opt/onnxruntime` and `cmake --build --preset ubuntu-release`.
6. Ubuntu: start it with `./out/build/ubuntu-ninja/rm_vision_app 0 config/vision.yaml /path/to/best.onnx`.
7. Run the tests with `ctest --preset windows-test --output-on-failure` or `ctest --preset ubuntu-test --output-on-failure`.
8. To build without neural inference: `cmake -S . -B out/minimal -DRMV_ENABLE_ONNXRUNTIME=OFF`, then `cmake --build out/minimal`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Henry062611/RM_Vision/blob/master/README.md) | Module overview, build steps for both systems and calibration checklist, in Chinese |
| `config/vision.yaml` | Model path, camera intrinsics and extrinsics, and detection settings |
| `src/armor/onnx_detector.cpp` | YOLO output decoding; edit this for a different export format |
| `scripts/export_onnx.py` | Converts a `.pt` model to ONNX |
| [`CMakePresets.json`](https://github.com/Henry062611/RM_Vision/blob/master/CMakePresets.json) | Windows and Ubuntu presets for configure, build and test |
| [`src/`](https://github.com/Henry062611/RM_Vision/tree/master/src) | C++ source code |
| [`include/`](https://github.com/Henry062611/RM_Vision/tree/master/include) | Folder for C++ headers, judging by its name |
| [`apps/`](https://github.com/Henry062611/RM_Vision/tree/master/apps) | Application folder, judging by its name; the built program is `rm_vision_app` |
| [`tests/`](https://github.com/Henry062611/RM_Vision/tree/master/tests) | Test folder; tests are run through `ctest` |

## Good to know

- Detection: YOLO selects a region, then color difference, light-bar filtering, pairing and geometric scoring find the plate inside it. If the network is unavailable, it falls back to classical vision.
- Pose: `solvePnP` with the IPPE method uses the real small or large plate size and four corner pixels. It returns the 3D pose in the camera frame and the reprojection error.
- Aiming: target speed is estimated from consecutive pose results. Flight time, delay lead and gravity drop are then solved iteratively. The README describes no spinning-target model or Kalman filter.
- Conventions: lengths are in meters. Camera axes are x right, y down, z forward. Output yaw is positive to the right and pitch is positive upward.
- Camera intrinsics and extrinsics in the config are placeholders. First calibrate the camera, measure camera-to-barrel offset, plate sizes, muzzle speed and delay, then tune `enemy_color`, `light_threshold`, YOLO confidence and NMS threshold on real video.
- The gimbal link is left to you: connect `FrameResult::aim.yaw_deg` and `pitch_deg` to your controller, and add angle limits, a state machine and lost-target protection.
- The default model path points to the author's `E:` drive and the README mentions no model download. The decoder expects YOLOv8 output shaped `[1, 4+classes, anchors]`.
- No accuracy, frame rate or hit-rate results are given. The repository shows 0 stars, and its creation and last change are one day apart (2026-08-05 to 2026-08-06).
- No license is stated, so ask the author about reuse terms. Set `RMV_HEADLESS=1` to run a basic inference check without a display.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
