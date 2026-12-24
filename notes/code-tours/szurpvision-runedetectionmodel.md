# Code tour: RuneDetectionModel: 5-keypoint power rune detector in OpenVINO C++, RobotPilots 2026

<!-- source: https://github.com/SZURPVision/RuneDetectionModel -->
<!-- section: vision/energy-rune -->
<!-- about: Single-file C++17 OpenVINO tool that runs a YOLOv8n-pose model to find power rune blades with 5 keypoints in images or video and reports latency. -->

Single-file C++17 command-line tool that runs a YOLOv8n-pose power rune model on images or video with OpenVINO, on Ubuntu with an Intel CPU or iGPU. It draws detections and reports timing. It is a test and benchmark tool, not an auto-aim program: the visible code has no camera driver, PnP or serial link.

[Repository](https://github.com/SZURPVision/RuneDetectionModel) · RobotPilots (Shenzhen University) · 2026 · license: MIT · commit `37bfb12` of 2026-08-15 · [README notes](../repos/szurpvision-runedetectionmodel.md)

## How it runs

1. Start-up: `infer/fivepoints_infer.cpp` takes a model path, an input path, an optional output path and options such as `--device`, `--conf` and `--benchmark`. The argument parsing is in the part of the source that was cut.
2. Model load: the `FivePointsDetector` constructor in `infer/fivepoints_infer.cpp` reads the ONNX or OpenVINO XML model, takes input height and width from it, and throws if the input is not 4-dimensional.
3. Input conversion: in the same constructor, `PrePostProcessor` builds BGR to RGB, u8 to f32 and division by 255 into the model. It then compiles with the `LATENCY` hint and detects the `[N,C,A]` or `[N,A,C]` output layout.
4. Warm-up: in image mode, `infer/fivepoints_infer.cpp` calls `detector.warmup()` on the first image. The README gives 10 iterations as the default. The video warm-up code was not visible.
5. Preprocess: `preprocess_letterbox()` in `infer/fivepoints_infer.cpp` scales the frame to the model input and pads with gray 114 if the aspect ratio differs. A 1440x1080 frame fits 640x480 with no padding.
6. Inference: `infer()` in `infer/fivepoints_infer.cpp` wraps the image memory in an `ov::Tensor`, runs one synchronous request, and times preprocess, inference and postprocess separately.
7. Decode: `postprocess()` in `infer/fivepoints_infer.cpp` picks the best class per anchor, maps 5 keypoints back to source pixels, and keeps candidates with class confidence of at least 0.8 and at least 3 keypoints at 0.8 or more.
8. Duplicate removal: `nms()` in `infer/fivepoints_infer.cpp` sorts by `quality` (class confidence times mean valid keypoint confidence) and drops any detection whose center is under 30 px from a better one.
9. Output: `infer/fivepoints_infer.cpp` draws and saves results if saving is on, then calls `print_summary()` and `save_reports()`. Total time includes drawing and saving, so use `--benchmark` to measure latency (README: P50, P90, P99).

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/SZURPVision/RuneDetectionModel/blob/37bfb127a87fcaf6f3d6bdc601e82786c83fa1d2/README.md) | Chinese guide: class list, keypoint definition, labeling rules, timing table, OpenVINO install, build commands and options |
| [`infer/fivepoints_infer.cpp`](https://github.com/SZURPVision/RuneDetectionModel/blob/37bfb127a87fcaf6f3d6bdc601e82786c83fa1d2/infer/fivepoints_infer.cpp) | All of the program code: detector class, timing statistics, drawing, reports and the main program |
| infer/fivepoints_infer.cpp: FivePointsDetector | Model loading, `preprocess_letterbox()`, `infer()`, `postprocess()`, `nms()`, `draw()`; read this class first |
| infer/fivepoints_infer.cpp: Detection | Result struct: `class_id`, `confidence`, `quality`, `center`, `keypoints`, `kpt_confs` |
| infer/fivepoints_infer.cpp: PerformanceStats | Per-frame `TimingRecord` list with mean, standard deviation, minimum, maximum and percentile helpers |
| [`CMakeLists.txt`](https://github.com/SZURPVision/RuneDetectionModel/blob/37bfb127a87fcaf6f3d6bdc601e82786c83fa1d2/CMakeLists.txt) | Build file; per the README it produces `build/fivepoints_infer`. Its contents were not visible for this tour |
| [`model/model-0624.onnx`](https://github.com/SZURPVision/RuneDetectionModel/blob/37bfb127a87fcaf6f3d6bdc601e82786c83fa1d2/model/model-0624.onnx) | Trained model named in the README commands. It was not in the file listing used for this tour, so check that it is in your clone |
| [`video/test_video.avi`](https://github.com/SZURPVision/RuneDetectionModel/blob/37bfb127a87fcaf6f3d6bdc601e82786c83fa1d2/video/test_video.avi) | Sample input video used in the README commands |
| [`video/test_video_result.avi`](https://github.com/SZURPVision/RuneDetectionModel/blob/37bfb127a87fcaf6f3d6bdc601e82786c83fa1d2/video/test_video_result.avi) | By its name, the annotated result for the sample video |
| [`LICENSE`](https://github.com/SZURPVision/RuneDetectionModel/blob/37bfb127a87fcaf6f3d6bdc601e82786c83fa1d2/LICENSE) | License file; the project is indexed as MIT |

## To run it on your robot

- Device: pass `--device GPU`, `--device CPU` or `--device GPU.0`. The constructor default in `infer/fivepoints_infer.cpp` is `AUTO`. The README lists Ubuntu 20.04 or 22.04, OpenVINO 2024.0 or later and OpenCV 4.5.0 or later.
- Camera shape: the model input is 640x480 (4:3). Other aspect ratios still run, but `preprocess_letterbox()` adds gray bars and the rune covers fewer model pixels.
- NMS distance: `DEFAULT_NMS_DIST_THRESHOLD` (30 px) is measured in source image pixels, not model pixels. Retune `--nms-dist` for a different camera resolution, lens or shooting distance.
- Confidence: `DEFAULT_CONF_THRESHOLD` and `DEFAULT_KPT_CONF_THRESHOLD` are both 0.8. Check them on your own footage and adjust with `--conf` and `--kconf`.
- Live use: replace the file and video loops in `infer/fivepoints_infer.cpp` with your camera source and call `FivePointsDetector::infer()` on each BGR frame.
- Aiming: add your own camera calibration, rune dimensions, PnP, rotation prediction and trajectory code; none appears in the visible source. Match your PnP points to the keypoint order, which the README shows only in its class pictures.
- Your own model: `postprocess()` expects class scores first, then x, y, confidence per keypoint. A model with 4 box channels in front needs both the class index and the `base` offset shifted by 4. `--nc` and `--nk` override the counts.

## Worth reusing

- `FivePointsDetector`: a compact OpenVINO keypoint detector to lift into an auto-aim program. Needs OpenCV, OpenVINO and a model with the same output layout.
- `PrePostProcessor` setup in the constructor: moves color conversion and scaling into the compiled model. Needs only OpenVINO.
- `preprocess_letterbox()` with the inverse mapping in `postprocess()`: resize, pad and map points back to source pixels. Needs OpenCV.
- `PerformanceStats` and `TimingRecord`: mean, standard deviation and percentile timing for any per-frame pipeline. Standard C++ only.
- Labeling rules in `README.md`: 4 target points on the dark-to-bright edge, the fifth at the center of the R mark, and rules for rejecting occluded samples.

## Watch out

- The output has 18 channels: 3 classes plus 5 keypoints times 3 values, with no box channels. A model exported with 4 box channels would be decoded wrongly by `postprocess()`.
- The team says raw keypoints jitter too much for PnP at about 7 m, so its robot refines them with classical sub-pixel edge fitting. That refinement code is not in this repo.
- The training images are not in the repo and no training script appears in the file listing, so retraining needs your own labeled data.
- Class 2 (large rune, activated) is weaker: the README says its data was not extended and frames may be missed during large rune sequences. The zero-miss claim covers only classes 0 and 1.
- `postprocess()` discards a whole detection if any keypoint maps to a negative x or y, even a low-confidence one. Blades cut off at the left or top edge can be lost this way, while right and bottom overruns are clamped.
- `nms()` ignores class: when two detections have centers under 30 px apart, only the higher-quality one is kept, even if their classes differ.
- The reported 8.5 ms on an Intel NUC13 iGPU covers preprocess, inference and postprocess only. It leaves out camera capture, sub-pixel refinement and PnP.
- `infer()` passes `preprocessed_img.data` to OpenVINO with no stride. A cropped `cv::Mat` view already at model size skips the resize copy and would be read wrongly, so clone it first.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
