# Code tour: LabelLoad: Linux image labeling app with YOLOv8 pre-labeling (T-DT, 2026)

<!-- source: https://github.com/T-DT-Algorithm-2026/label-load -->
<!-- section: vision/datasets -->
<!-- about: Flutter app for Linux that labels images in YOLO format with boxes, keypoints and polygons, and pre-labels them with YOLOv8 ONNX models on CPU or CUDA. -->

Flutter desktop app for Ubuntu 22.04+ that draws YOLO-format labels and pre-labels images with YOLOv8 ONNX models on CPU or CUDA. Version 1.0.6, with CI, tests and DEB packaging. The Dart source was not shown for this tour, so Dart notes rest on file names and the README.

[Repository](https://github.com/T-DT-Algorithm-2026/label-load) · TDT (Northeastern University, China) · 2026 · license: MIT · commit `d8c133b` of 2026-02-04

## How it runs

1. `linux/runner/main.cc` sets `NO_AT_BRIDGE=1`, clears `GTK_MODULES`, silences Atk warnings, then starts the GTK application from `my_application_new()`.
2. `linux/runner/my_application.cc` opens a 1280 x 720 window (minimum 800 x 600), hosts the Flutter view, and sends mouse buttons 8 and 9 to Dart as `back` and `forward` on the `side_buttons` channel.
3. `lib/main.dart` is the Dart entry point (not shown). By file name, `lib/pages/project_list_page.dart` lists projects and `lib/pages/home_page.dart` is the labeling screen.
4. The README says a project holds an image folder, a label folder for .txt files, and named, colored classes. `lib/models/project.dart` and `lib/models/project_config.dart` appear to hold this (not shown).
5. `lib/widgets/canvas/image_canvas.dart` and its helpers handle drawing and editing (not shown). README keys: `W` switches label/edit mode, `C` changes class, `A`/`D` change image and auto-save if enabled.
6. Pressing `R` runs AI on the current image. By file name, `lib/services/inference/project_inference_controller.dart` and `inference_engine.dart` lead to the plugin in `onnx_inference/lib/onnx_inference.dart` (not shown).
7. `onnx_load_model()` in `onnx_inference/src/onnx_inference.cpp` creates the ONNX Runtime session with 4 threads, tries CUDA device 0 if asked, falls back to CPU, and reads input size from the model.
8. `onnx_detect()` or `onnx_detect_batch()`, declared in `onnx_inference/src/onnx_inference.h`, takes RGBA pixels, a confidence threshold, an NMS threshold, `model_type` and `num_keypoints`. Its body was cut from the source shown.
9. `onnx_nms()` in `onnx_inference/src/onnx_inference_utils.cpp` sorts boxes by confidence and drops same-class boxes whose IoU is above the threshold.
10. Results are `Detection` structs with normalized center, size and keypoints. By file name, `lib/services/inference/inference_label_mapper.dart` maps them to labels and `lib/services/labels/label_file_repository.dart` stores them.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/T-DT-Algorithm-2026/label-load/blob/d8c133b65157d530a627ed3f6bedac9ea81f64f3/README.md) | Features, label formats, default keys, install and build commands, in English |
| [`run.sh`](https://github.com/T-DT-Algorithm-2026/label-load/blob/d8c133b65157d530a627ed3f6bedac9ea81f64f3/run.sh) | Developer script; CI calls it with `format`, `analyze`, `test`, `release` and `deb` |
| [`pubspec.yaml`](https://github.com/T-DT-Algorithm-2026/label-load/blob/d8c133b65157d530a627ed3f6bedac9ea81f64f3/pubspec.yaml) | App version 1.0.6+1, Dart SDK ^3.6.2, packages, local path to `onnx_inference` |
| [`lib/main.dart`](https://github.com/T-DT-Algorithm-2026/label-load/blob/d8c133b65157d530a627ed3f6bedac9ea81f64f3/lib/main.dart) | Dart entry point (not shown) |
| [`lib/models/`](https://github.com/T-DT-Algorithm-2026/label-load/tree/d8c133b65157d530a627ed3f6bedac9ea81f64f3/lib/models) | Label, class definition, project, AI and app configuration models |
| [`lib/providers/`](https://github.com/T-DT-Algorithm-2026/label-load/tree/d8c133b65157d530a627ed3f6bedac9ea81f64f3/lib/providers) | State for project, canvas, key bindings, settings and theme |
| [`lib/pages/`](https://github.com/T-DT-Algorithm-2026/label-load/tree/d8c133b65157d530a627ed3f6bedac9ea81f64f3/lib/pages) | Project list, project settings and labeling pages |
| [`lib/widgets/canvas/`](https://github.com/T-DT-Algorithm-2026/label-load/tree/d8c133b65157d530a627ed3f6bedac9ea81f64f3/lib/widgets/canvas) | Image canvas: hit testing, dragging, resizing, zoom and label painting |
| [`lib/services/inference/`](https://github.com/T-DT-Algorithm-2026/label-load/tree/d8c133b65157d530a627ed3f6bedac9ea81f64f3/lib/services/inference) | Dart side of single-image and batch inference, plus post-processing and label mapping |
| [`lib/services/labels/`](https://github.com/T-DT-Algorithm-2026/label-load/tree/d8c133b65157d530a627ed3f6bedac9ea81f64f3/lib/services/labels) | Label file I/O, class definition I/O, undo history, label type conversion |
| [`lib/services/gadgets/`](https://github.com/T-DT-Algorithm-2026/label-load/tree/d8c133b65157d530a627ed3f6bedac9ea81f64f3/lib/services/gadgets) | Batch tools; their dialogs are in `lib/widgets/dialogs/gadgets/` |
| [`onnx_inference/src/onnx_inference.h`](https://github.com/T-DT-Algorithm-2026/label-load/blob/d8c133b65157d530a627ed3f6bedac9ea81f64f3/onnx_inference/src/onnx_inference.h) | C API: `Detection`, `ModelType`, `OnnxErrorCode`, load, detect and free functions |
| [`onnx_inference/src/onnx_inference.cpp`](https://github.com/T-DT-Algorithm-2026/label-load/blob/d8c133b65157d530a627ed3f6bedac9ea81f64f3/onnx_inference/src/onnx_inference.cpp) | ONNX Runtime sessions, CUDA setup, GPU queries, error handling; a stub build when the runtime is missing |
| [`onnx_inference/src/onnx_inference_utils.cpp`](https://github.com/T-DT-Algorithm-2026/label-load/blob/d8c133b65157d530a627ed3f6bedac9ea81f64f3/onnx_inference/src/onnx_inference_utils.cpp) | `onnx_iou()` and `onnx_nms()`, with no runtime calls |
| [`linux/runner/`](https://github.com/T-DT-Algorithm-2026/label-load/tree/d8c133b65157d530a627ed3f6bedac9ea81f64f3/linux/runner) | GTK window and mouse side-button forwarding |
| packaging/ and .github/workflows/ | Docker and DEB build scripts; CI tests and tagged releases for CPU and GPU |

## To run it on your robot

- This is a desktop tool, so there is no robot wiring or tuning. To use it for your own targets, export your YOLOv8 detection or pose model to .onnx and select it in the project settings.
- Classes: add your label categories in the project. If the model's class IDs differ from yours, check `lib/services/inference/inference_label_mapper.dart` (not shown) or remap files with the Convert Labels tool.
- Keypoints: `num_keypoints` is an argument of `onnx_detect()`. The README describes 17 COCO points, so a custom pose model, such as armor plate corners, must have its own count set.
- Input size: `onnx_load_model()` in `onnx_inference/src/onnx_inference.cpp` reads height and width from an NCHW model. If they are missing or dynamic, it uses 640 x 640.
- GPU: `cuda_options.device_id = 0` in `onnx_inference/src/onnx_inference.cpp` selects the first card. Edit it there, in `onnx_get_gpu_info()` and in any other CUDA check to use another card.
- CPU load: `SetIntraOpNumThreads` is fixed at 4 in `onnx_inference/src/onnx_inference.cpp`. Change it to suit your PC.
- Other systems: only a `linux/` runner is listed, and `onnx_inference/pubspec.yaml` declares only Linux. Windows or macOS needs a new runner and plugin build.
- Versions: CI pins Flutter 3.27.4 and ONNX Runtime 1.23.0 in `.github/workflows/ci.yml` and `release.yml`. Match these for local builds.

## Worth reusing

- `onnx_inference/src/onnx_inference_utils.cpp`: `onnx_iou()` and per-class `onnx_nms()`. Needs only the C++ standard library and the `Detection` struct from `onnx_inference.h`.
- `onnx_inference/src/`: C API for YOLOv8 and YOLOv8-Pose that other C++ programs could call. Depends on ONNX Runtime, and on CUDA for GPU use.
- `onnx_inference/` as a whole: a Flutter FFI plugin for Linux. Depends on Flutter, the `ffi` package and ONNX Runtime.
- `onnx_inference/tests/`: small assert-based C++ tests for IoU, NMS and the no-runtime stub. CI runs the native tests with only cmake and g++ installed.
- `handle_side_button_event()` in `linux/runner/my_application.cc`: passes mouse side buttons to Flutter. Depends on GTK 3 and a Flutter method channel.
- `.github/workflows/release.yml`: builds and publishes CPU and GPU DEB packages on a version tag. Depends on `run.sh` and `packaging/`.

## Watch out

- The README says `cd label-load/label_load`, but the file tree has no `label_load` folder. Run the commands from the repository root.
- If CUDA setup fails, `onnx_load_model()` prints a message and continues on CPU. It returns a valid handle but leaves an error code set, so check the handle, not just the code.
- Without ONNX Runtime at build time (`ONNX_RUNTIME_NOT_FOUND`), the plugin still compiles, but every load and detect call fails with `ONNX_ERROR_RUNTIME_NOT_FOUND`.
- `ModelType` has only detection and pose. Polygon labels can be drawn by hand, but the native API has no segmentation model type to pre-label them.
- Bug in `onnx_load_model()`: if `CastTypeInfoToTensorInfo` fails, the code releases `input_type_info`, then keeps using an unset `tensor_info` and releases the first one again.
- `onnx_inference.h` warns that one `ModelHandle` is not guaranteed thread-safe. Keep each model on a single thread.
- The README asks for CUDA 11.x and cuDNN 8.x, while the release workflow packages ONNX Runtime GPU 1.23.0. Check that they match before setting up a GPU PC. CI tests use only the CPU runtime.
- Native code comments and many error messages are in Chinese, so `onnx_get_last_error()` can return Chinese, English or mixed text. The license is MIT; see `THIRD_PARTY_NOTICES.md` for bundled parts.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
