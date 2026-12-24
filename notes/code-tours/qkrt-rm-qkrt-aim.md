# Code tour: qkrt-aim: Python armor detection and target position sender for Jetson (QKRT, 2026)

<!-- source: https://github.com/qkrt-rm/qkrt-aim -->
<!-- section: vision/auto-aim -->
<!-- about: Python starter auto-aim for Jetson: detects armor plates with the HUST model, picks the most central one and sends its 3D position over serial. -->

A single-loop Python program for an NVIDIA Jetson onboard computer. It finds armor plates with the HUST ONNX model, picks one, estimates its 3D position and sends it over serial. It is a minimal starter: no tracking, motion prediction, trajectory or fire decision.

[Repository](https://github.com/qkrt-rm/qkrt-aim) · Queen's Knights Robotics Team (Queen's University) · 2026 · license: AGPL-3.0 per GitHub; README says GPL-3.0 · commit `967a36f` of 2026-07-01

## How it runs

1. Start-up, `src/main.py`: module-level code creates `HUSTDetector`, `Camera(OV9782_CONFIG)`, `TargetPositionEstimator`, `TargetSelector` with one `CenterTargetRule`, and `Serial("/dev/ttyTHS1", 115200)`. `main()` then loops forever.
2. Model load, `src/detector/Detector.py`: ONNX Runtime tries TensorRT (FP16, 1 GB workspace, cached engine), then CUDA, then CPU. `HUSTDetector` runs one blank image as warm-up.
3. Capture, `src/camera/Camera.py`: `getFrame()` grabs and decodes one frame. The requested format is MJPG, 1280x800 at 100 fps.
4. Preprocess, `src/detector/HUSTDetector.py`: `formatInput()` pads the frame to a square with black, resizes it to 416x416 and converts it to a float32 NCHW array. Pixel values are not rescaled.
5. Decode, `src/detector/HUSTDetector.py`: `getTargetsFromOutput()` keeps rows with confidence above 0.85 and reads 4 corners, 8 color scores and 8 tag scores using grid strides 8, 16 and 32. Corners are then scaled back to the original frame.
6. Merge, `src/detector/Target.py`: `mergeListOfTargets()` is meant to join overlapping detections with the same tag and keep the one with the higher confidence.
7. Select, `src/rules/TargetSelector.py`: `getBestTarget()` sums the rule scores and takes the lowest. `CenterTargetRule` scores the normalized distance from the image center.
8. Position, `src/pose_estimator/TargetPositionEstimator.py`: `fixAspectRatio()` resets the box width from its height, then `cv2.solvePnP` gives a position in meters. Axes are converted to x forward, y left, z up, relative to the camera.
9. Send, `src/communication/Message.py` and `Serial.py`: `RobotPositionMessage` (ID 0x01) packs x, y, z as little-endian floats plus a `color_id` byte in a 0xA5 frame with CRC8 and CRC16, 22 bytes in total. Nothing is sent without a target.
10. Debug, `src/main.py`: with `DEBUG = True` the loop prints the frame rate and all targets, and draws boxes with `putTextOnImage()`. The `cv2.imshow` window is commented out.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/qkrt-rm/qkrt-aim/blob/967a36fc139c9fabf248eea3c99569ffa4f430f4/README.md) | Purpose, recommended hardware and the versions used for the benchmark |
| [`docs/Installation.md`](https://github.com/qkrt-rm/qkrt-aim/blob/967a36fc139c9fabf248eea3c99569ffa4f430f4/docs/Installation.md) | Setup guide named by the README; its text was not available for this tour |
| [`src/main.py`](https://github.com/qkrt-rm/qkrt-aim/blob/967a36fc139c9fabf248eea3c99569ffa4f430f4/src/main.py) | Entry point: object setup, main loop, `DEBUG` switch, serial port and file paths |
| [`src/camera/Camera.py`](https://github.com/qkrt-rm/qkrt-aim/blob/967a36fc139c9fabf248eea3c99569ffa4f430f4/src/camera/Camera.py) | `CameraConfig`, the `OV9782_CONFIG` settings and the `Camera` wrapper around `cv2.VideoCapture` |
| [`src/detector/Detector.py`](https://github.com/qkrt-rm/qkrt-aim/blob/967a36fc139c9fabf248eea3c99569ffa4f430f4/src/detector/Detector.py) | Abstract `Detector`: loads the ONNX model and sets the TensorRT, CUDA and CPU order |
| [`src/detector/HUSTDetector.py`](https://github.com/qkrt-rm/qkrt-aim/blob/967a36fc139c9fabf248eea3c99569ffa4f430f4/src/detector/HUSTDetector.py) | Preprocessing and output decoding for the HUST model, confidence threshold, color and tag names |
| [`src/detector/Target.py`](https://github.com/qkrt-rm/qkrt-aim/blob/967a36fc139c9fabf248eea3c99569ffa4f430f4/src/detector/Target.py) | `Target` class (corners, color, tag, confidence) and the merging of overlapping detections |
| [`src/util/Geometry.py`](https://github.com/qkrt-rm/qkrt-aim/blob/967a36fc139c9fabf248eea3c99569ffa4f430f4/src/util/Geometry.py) | `Point2D`, `Point3D`, `Rectangle`, and the conversion from OpenCV axes to forward/left/up |
| [`src/rules/`](https://github.com/qkrt-rm/qkrt-aim/tree/967a36fc139c9fabf248eea3c99569ffa4f430f4/src/rules) | `SelectionRule` base class, the example `CenterTargetRule`, and `TargetSelector` |
| [`src/pose_estimator/TargetPositionEstimator.py`](https://github.com/qkrt-rm/qkrt-aim/blob/967a36fc139c9fabf248eea3c99569ffa4f430f4/src/pose_estimator/TargetPositionEstimator.py) | Armor plate size, calibration loading and the `solvePnP` call |
| [`src/example_camera_calibration.json`](https://github.com/qkrt-rm/qkrt-aim/blob/967a36fc139c9fabf248eea3c99569ffa4f430f4/src/example_camera_calibration.json) | Example camera matrix and distortion values loaded by `main.py`; contents not shown for this tour |
| [`src/communication/Message.py`](https://github.com/qkrt-rm/qkrt-aim/blob/967a36fc139c9fabf248eea3c99569ffa4f430f4/src/communication/Message.py) | Serial frame layout, `DJIMessage` base class and `RobotPositionMessage` |
| [`src/communication/CRC.py`](https://github.com/qkrt-rm/qkrt-aim/blob/967a36fc139c9fabf248eea3c99569ffa4f430f4/src/communication/CRC.py) | CRC8 and CRC16 tables and functions, copied from taproot according to the file |
| [`docs/Communication.md`](https://github.com/qkrt-rm/qkrt-aim/blob/967a36fc139c9fabf248eea3c99569ffa4f430f4/docs/Communication.md) | Communication notes, going by the file name; text not available for this tour |
| [`docs/Tuning.md`](https://github.com/qkrt-rm/qkrt-aim/blob/967a36fc139c9fabf248eea3c99569ffa4f430f4/docs/Tuning.md) | Tuning notes, going by the file name; text not available for this tour |
| [`profiler.py`](https://github.com/qkrt-rm/qkrt-aim/blob/967a36fc139c9fabf248eea3c99569ffa4f430f4/profiler.py) | Runs `main.py` under `kernprof` and writes a timestamped timing report |

## To run it on your robot

- Calibration: replace `src/example_camera_calibration.json` with values for your own camera and lens. The loader needs 9 numbers in `camera_matrix.data` and 5 in `distortion_coefficients.data`.
- Camera: edit `OV9782_CONFIG` in `src/camera/Camera.py` (size, 100 fps, exposure 20, saturation 100, white balance). The device index defaults to 0; pass `port` to `Camera` to change it.
- Serial: set the port and baud rate in `src/main.py`, now `/dev/ttyTHS1` at 115200. `src/communication/Serial.py` sets no parity and 1 stop bit.
- Embedded controller: write a receiver for message ID 0x01 with a 13-byte payload (`<fffB`). It must handle the camera-to-gimbal offset, aiming angles, projectile drop and firing, because none of these are in this repository.
- Model: put the file at `src/detector/models/HUST_model.onnx`. A different model needs new decoding in `src/detector/HUSTDetector.py`: input name `images`, size 416, column layout, `color_to_word` and `tag_to_word`.
- Armor plate size: `PLATE_WIDTH_M` = 0.135 and `PLATE_HEIGHT_M` = 0.055 (light bar height) in `TargetPositionEstimator.py` apply to every target. Add a second size for plates of other dimensions.
- Target choice: add `SelectionRule` subclasses in `src/rules/` for enemy color, tag or distance, and pass them to `TargetSelector` in `src/main.py`.

## Worth reusing

- `src/detector/HUSTDetector.py` with `Detector.py` and `Target.py`: Python decoder for the HUST armor model. Needs ONNX Runtime, OpenCV, NumPy, the model file and `src/util`, which imports `detector` back.
- `src/communication/`: builds 0xA5 frames with CRC8 and CRC16; subclass `DJIMessage` for new messages. Needs NumPy and pyserial. Copy `Point3D` in, because importing `util` also loads OpenCV and ONNX Runtime.
- `src/rules/TargetSelector.py` and `SelectionRule.py`: small additive scoring system where the lowest score wins. `Target` from `detector` is imported only for type hints.
- `configureProviders()` in `src/detector/Detector.py`: ready TensorRT, CUDA and CPU settings for ONNX Runtime, including the engine cache.
- `CameraConfig` in `src/camera/Camera.py`: keeps OpenCV camera settings in one dataclass. Needs OpenCV; the file also imports `line_profiler`.

## Watch out

- There is no friend-or-foe check. The most central armor plate wins, whatever its color. Only `color_id` is sent, as the raw class 0 to 7; the names in `color_to_word` use that value divided by 2.
- `HUST_model.onnx` is not in the listed file tree. All paths in `src/main.py` are relative, so run the program from `src/`.
- Overlap check: `Rectangle.intersects()` assumes y grows upward, but image y grows downward. If the corners are ordered as named, it always returns false and duplicate detections are never merged. Test this first.
- `fixAspectRatio()` uses top y minus bottom y. With corners as named, this is negative and puts the right corners left of the left ones. It also changes the target in place, so debug output shows the altered box.
- The sent position is the plate's bottom-left corner, not its center, because `object_points` in `TargetPositionEstimator.py` starts there.
- Missing checks: `main()` ignores the `solvePnP` success flag, and `getFrame()` does not check for a failed read. No message reports a lost target, so the embedded controller needs its own timeout.
- `DEBUG = True` is the default, and the code says it slows the main loop and must be off in deployment. The loop has no exit, so `camera.release()` is never reached.
- License and origin: the README says GPL-3.0, but most file headers say AGPL-3.0 or later and credit the University of Washington's HuskyBot CV. `HUSTDetector.py` has no header and is based on HUST code.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
