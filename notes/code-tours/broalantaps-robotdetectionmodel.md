# Code tour: RobotDetectionModel: OpenVINO armor plate keypoint detector, RobotPilots (Shenzhen), 2024

<!-- source: https://github.com/broalantaps/RobotDetectionModel -->
<!-- section: vision/armor-detection -->
<!-- about: C++ OpenVINO wrapper from RobotPilots (Shenzhen University) that finds armor plate corners, color and number with a modified YOLOv5 on an Intel NUC. -->

A C++ class, `OpenvinoInfer`, that runs a modified YOLOv5 (MobileNetV3 backbone) through OpenVINO and returns armor plate corners, color and number. The README targets an Intel NUC12WSKi7 onboard computer with GPU inference. It is an inference wrapper only: no main program, build file, camera code or pose solving is shown.

[Repository](https://github.com/broalantaps/RobotDetectionModel) · RobotPilots (Shenzhen University) · 2024 · license: No commercial use without permission (stated in post) · commit `babaebd` of 2026-06-02 · [README notes](../repos/broalantaps-robotdetectionmodel.md)

## How it runs

1. Start-up: the caller builds `OpenvinoInfer(model_path_xml, model_path_bin, device)`. It reads the model with `core.read_model`. Defined in `OpenvinoInfer.cpp`.
2. Preprocessing is built into the model with `PrePostProcessor`: input is u8 NHWC BGR, converted to f32 RGB, divided by 255, fed to an NCHW model. `core.compile_model` then compiles it for `device`. File: `OpenvinoInfer.cpp`.
3. Per frame, the caller runs `infer(Mat img, int detect_color)`. It clears the old results, wraps `img.data` in a tensor without resizing, creates a new infer request and runs it synchronously. File: `OpenvinoInfer.cpp`.
4. Each output row has 22 values: 0-7 corner x,y pairs, 8 confidence, 9-12 color, 13-21 number. Rows whose `sigmoid` confidence is under 0.65 are skipped. File: `OpenvinoInfer.cpp`; layout explained in `README.md`.
5. `cv::minMaxLoc` picks the best color and number. Gray (2) and purple (3) are always dropped, then the red or blue plates that do not match `detect_color`. File: `OpenvinoInfer.cpp`.
6. Each remaining row fills an `Object` with `landmarks`, `label`, `color`, `prob`, `length`, `width`, `ratio` and an upright bounding `rect` around the four corners. Struct in `OpenvinoInfer.h`, filled in `OpenvinoInfer.cpp`.
7. `cv::dnn::NMSBoxes` removes overlapping boxes (score threshold 0.65, overlap threshold 0.45). Survivors go into the public vector `tmp_objects`, which the caller reads. File: `OpenvinoInfer.cpp`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/broalantaps/RobotDetectionModel/blob/babaebd6c8b3aeceda0ca924772b2d70d51801b4/README.md) | Chinese notes: test hardware, output layout, class order, camera advice, and install commands for the Intel GPU driver and OpenVINO 2024. |
| OpenvinoInfer.h: struct Object | One detection. `landmarks[8]` holds four x,y corners, counterclockwise from top left. `color` is 0 red, 1 blue. |
| OpenvinoInfer.h: class OpenvinoInfer | Public members, including `objects` (before overlap removal) and `tmp_objects` (final result). The 640 x 640 size constants only take effect in the grayscale path. |
| `OpenvinoInfer.cpp: constructor` | The path for the color armor model: loads the .xml and .bin files, sets up preprocessing and compiles for the chosen device. |
| OpenvinoInfer.cpp: infer(Mat, int) | The main function: inference, confidence and color filters, corner unpacking, bounding boxes and overlap removal. |
| OpenvinoInfer.h: OpenvinoInfer(model_path, device) and infer(Mat, float*) | A separate grayscale path. It resizes the image and copies only the first 9 output floats, so it does not decode the armor output. Its input shape {1, 1, 640, 640} does not fit its NHWC label. |
| `OpenvinoInfer.h: helpers` | `sigmoid` is used by the main path. `cal_iou` and `meaning` (a running average) are not called in the shown code. |

## To run it on your robot

- Model files: no weights appear in the file list shown. Get them separately and pass their paths to the constructor in `OpenvinoInfer.cpp`, which expects an .xml and a .bin path. The index lists ONNX models, so check the format first.
- Image size: resize or pad frames to the model's own input size (640 x 640 by the header constants), 3-channel BGR, before `infer(Mat, int)`. This path takes its size from the model file, so changing `IMAGE_HEIGHT` and `IMAGE_WIDTH` has no effect on it.
- Coordinates: corners come out in network input pixels. Undo your own resize or padding before using them with camera calibration. `OpenvinoInfer.cpp` does not do this.
- Thresholds: `conf_threshold` (0.65) and `nms_threshold` (0.45) are local variables in `infer` in `OpenvinoInfer.cpp`. The README advises a higher confidence on the sentry to avoid false detections.
- Class map: number indexes 0-8 are sentry, 1, 2, 3, 4, 5, outpost, base, base large armor. Map them to your own IDs. A model with other classes needs new `colRange` limits in `OpenvinoInfer.cpp`.
- Device: pass the OpenVINO device name to the constructor. The README uses the NUC's Intel GPU and gives driver packages plus `openvino-2024.0.0` for Ubuntu 20 and 22.
- Camera: the README advises low exposure and high gain on a Hikvision camera, with the aperture turned slightly down from fully open. Your own camera driver must supply the frames.
- Build: write your own build file and link OpenCV (including its `dnn` module) and the OpenVINO runtime. None is in the file list shown.

## Worth reusing

- The two-path constructor in `OpenvinoInfer.cpp`: a short example of putting BGR to RGB conversion and scaling inside an OpenVINO model. Needs only OpenVINO.
- The decode loop in `infer(Mat, int)`: turns 22-value rows into corners, color and number. Needs OpenCV and a model with the same output layout.
- The corner reordering in `OpenvinoInfer.cpp`: model order is counterclockwise from top left, `points` is clockwise from top left. `points` is local, so copy the code to use it for pose solving.
- The README install commands for the Intel GPU driver and OpenVINO 2024 on Ubuntu 20 or 22. They pin driver release 23.09.25812.14.

## Watch out

- Read `tmp_objects`, not `objects`. `objects` still contains the overlapping duplicates.
- `infer(Mat, int)` never checks image size, channels or memory layout. A frame smaller than the model input can make it read past the end of the image buffer.
- `detect_color` comments mislead. By the header's color codes, 0 keeps red and 1 keeps blue, but the comments beside those checks say the opposite. Test with both colors.
- `length` and `width` look wrong: x and y differences go into separate one-value `Point2f` objects that are subtracted, which gives |dx - dy|, not the edge length. Recompute `ratio` from `landmarks` before using it.
- Overlap removal ranks boxes by the raw number score, not `prob`, and applies the 0.65 threshold to it without a sigmoid. A plate can pass the confidence check and still be dropped here.
- The default constructor leaves the raw pointer `ppp` unset, and the destructor deletes it. Copying an object would also delete it twice. Build one object with a model path and do not copy it.
- The README says false detections usually last one frame and suggests locking on only after three frames in a row. That filter is not in this code. The 100 FPS figure is inference only, on a NUC12WSKi7 with 2 x 16 GB of 3200 MHz memory.
- No training code or dataset is in the file list shown, so you cannot retrain from this repository. No license file is listed; the library index records no commercial use without permission.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
