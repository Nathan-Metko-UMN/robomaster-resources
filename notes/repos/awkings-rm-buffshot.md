# rm_buffshot: YOLOv7 keypoint inference in OpenVINO, from XJTLU GMaster 2023 code

<!-- source: https://github.com/AwKings/rm_buffshot -->
<!-- section: vision/energy-rune -->
<!-- about: C++ OpenVINO demo of YOLOv7 keypoint detection for armor plates and the power rune, based on XJTLU GMaster's 2023 code, with solver files and test videos but no model weights. -->

C++ demo that runs trained YOLOv7 keypoint models in OpenVINO to find armor plates, power rune targets, or the vision marker board in a video. The README credits the XJTLU GMaster vision group (2023). It is inference only: no training code or model weights are in the file list.

[Repository](https://github.com/AwKings/rm_buffshot) · C++ · 2023 · license: not stated · last change 2024-01-26

## What you need

- Test CPU: Intel NUC, 11th gen 11350H, with integrated GPU
- 8 GB memory on the test machine
- Ubuntu 20.04.5, kernel 5.15.0
- OpenVINO 2022.3
- OpenCV 4.6.0
- gcc/g++ 9.4.0
- CMake 3.16.3
- Python 3.8.5 and ONNX (listed as "15")
- Your own model file, `.xml` or `.onnx`

## Build and run

1. Get a model that matches the mode you want. The `demo_weight` folder named in the README is not in the file list.
2. In `yolov7_kpt.h`, set `DETECT_MODE`: `0` for armor plate (4 keypoints), `1` for power rune (5 keypoints), `2` for vision marker board (box only).
3. In `yolov7_kpt.h`, point `MODEL_PATH` to the `.xml` or `.onnx` file for that mode.
4. Check `IMG_SIZE` (default `416`). If your model uses another input size, change the anchor values as well.
5. Set `DEVICE` (default `CPU`) and uncomment `VIDEOS` if you want the inference video displayed.
6. In `demo_kpt.cpp`, set `VIDEO_PATH` to the absolute path of a test video.
7. Build with the supplied `CMakeLists.txt`. The README gives no build commands.

## Where things are

| Path | What is there |
|---|---|
| [`demo_kpt.cpp`](https://github.com/AwKings/rm_buffshot/blob/master/demo_kpt.cpp) | Main demo program; the test video path is set here |
| [`yolov7_kpt.h`](https://github.com/AwKings/rm_buffshot/blob/master/yolov7_kpt.h) | Settings: mode, model path, device, image size, thresholds, class and keypoint counts |
| [`yolov7_kpt.cpp`](https://github.com/AwKings/rm_buffshot/blob/master/yolov7_kpt.cpp) | All inference code; `work` in class `yolo_kpt` is the main function |
| [`PnpSolver.cpp`](https://github.com/AwKings/rm_buffshot/blob/master/PnpSolver.cpp) | By its name, a PnP pose solver; not described in the README |
| [`Solver.cpp`](https://github.com/AwKings/rm_buffshot/blob/master/Solver.cpp) | Second solver source file; not described in the README |
| [`const.h`](https://github.com/AwKings/rm_buffshot/blob/master/const.h) | By its name, constants; not described in the README |
| [`Settings.xml`](https://github.com/AwKings/rm_buffshot/blob/master/Settings.xml) | Settings file; its purpose is not explained in the README |
| [`CMakeLists.txt`](https://github.com/AwKings/rm_buffshot/blob/master/CMakeLists.txt) | Build file |
| [`lbb_fan.mp4`](https://github.com/AwKings/rm_buffshot/blob/master/lbb_fan.mp4) | One of several test videos; others include `lbr_fan.mp4`, `dark_red_small.mp4` and `test.mp4` |

## Good to know

- The README describes a `demo_weight` folder with a model for the red, not yet activated 2023 power rune. It is missing from the file list, so the demo cannot run until you supply a model.
- Each result holds a class label, confidence, bounding box and keypoints. The README gives 8 keypoint values: top left, bottom left, bottom right, top right corners as x and y.
- Rune mode also outputs a target center: the midpoint of all four corners if found, otherwise of a detected diagonal pair, otherwise the center of the bounding box.
- Defaults: confidence threshold 0.7, NMS threshold 0.2, confidence retention 0.25, 3 anchors. The README advises against changing the anchor count because the inference structure must change with it.
- Versions older than those listed may not work. The README says OpenCV 4.2.2 lacks `cv::dnn::SoftNMS`; use `cv::dnn::NMS` there instead.
- The README does not mention the PnP and solver files, so camera calibration, pose output and any aiming logic must be checked in the source.
- No frame rate, accuracy or range figures are given, and no camera input, serial link or robot integration is described.
- No license is stated. The repository was created and last changed on 2024-01-26. The library index says the original GMaster repository has the training code.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
