# Code tour: TRTInferX: TensorRT inference engine for YOLOv11 detection (HORIZON, season 2026)

<!-- source: https://github.com/BreCaspian/TRTInferX -->
<!-- section: vision/deployment -->
<!-- about: C++/CUDA library that runs YOLOv11 detection through TensorRT in FP16 or INT8, with export scripts and an image, video and camera example. -->

C++17/CUDA library that runs a YOLOv11 detection engine file on an NVIDIA GPU, with an example program for images, video and cameras. The README tests it on Ubuntu 22.04 with an RTX 3060 Laptop GPU. It covers detection only: the file tree has no radar localization, tracking, laser or robot communication code.

[Repository](https://github.com/BreCaspian/TRTInferX) · Horizon (North China University of Science and Technology) · 2026 · license: AGPL-3.0 · commit `5bf5f46` of 2026-11-08

## How it runs

1. Export: `TRTInferX/scripts/export_onnx.py` loads a `.pt` with Ultralytics and writes ONNX. The README's default is `nms=True` for FP16 and `nms=False` for INT8.
2. INT8 calibration: `TRTInferX/scripts/gen_calib_bin.py` letterboxes images (pad value 114), converts to RGB, scales to 0-1, and saves one float32 NCHW batch as `calib.bin`. Per the README, `trtexec` then calibrates.
3. Start-up: `main()` in `TRTInferX/examples/yolo11/main.cpp` parses flags, creates `TRTInferV1::TRTInfer` on GPU 0, sets thresholds and raw decode options, then calls `initModule()`.
4. Engine load: `initModule()` in `TRTInferX/src/Inference.cpp` deserializes the file, creates one execution context per stream, and finds tensors by name: input `images`, outputs `num_dets`/`boxes`/`scores`/`classes` or `output0`.
5. Batch size: for a static engine, `initModule()` uses the engine's own size, and the README says to pass that same batch at run time. For a dynamic engine, it caps `max_batch` at the engine profile's maximum.
6. Internal NMS: `initNmsEngine()` in `TRTInferX/src/Inference.cpp` builds a second TensorRT engine around the `EfficientNMS_TRT` plugin. The README says raw-output engines use internal NMS.
7. Input: your code fills `ImageInput` and calls `Api::infer()` or `Api::inferWithInfo()` in `TRTInferX/src/Api.cpp`, which checks format and stride. The example skips `Api` and passes `cv::Mat` frames to `doInference()`.
8. GPU work: `preprocess_kernel_img()`, `decode_boxes_scores_gpu()` and `restore_boxes_gpu()` are declared in `TRTInferX/include/preprocess.h` and `postprocess.h`. Their `.cu` code and the body of `doInference()` were not visible for this tour.
9. Output: `Api::inferWithInfo()` in `TRTInferX/src/Api.cpp` returns one `Result` per image: `Det` boxes (`x1`, `y1`, `x2`, `y2`, `score`, `cls`) in original image pixels, plus scale and padding in `PreprocInfo`.
10. Display: `TRTInferX/examples/yolo11/main.cpp` draws boxes, then shows or saves the result. Video and camera modes also draw FPS and timing, and print minimum and maximum FPS at the end.

## Read in this order

| File | What is there |
|---|---|
| [`README_EN.md`](https://github.com/BreCaspian/TRTInferX/blob/5bf5f4696fa25cf6fe0334adc7d680389eefc90b/README_EN.md) | English README at the repository root (contents not checked for this tour) |
| [`TRTInferX/include/api.h`](https://github.com/BreCaspian/TRTInferX/blob/5bf5f4696fa25cf6fe0334adc7d680389eefc90b/TRTInferX/include/api.h) | Public interface: `EngineConfig`, `ImageInput`, `InferOptions`, `Det`, `Result` and class `Api` |
| [`TRTInferX/src/Api.cpp`](https://github.com/BreCaspian/TRTInferX/blob/5bf5f4696fa25cf6fe0334adc7d680389eefc90b/TRTInferX/src/Api.cpp) | Implements `load`, `infer`, `inferWithInfo`, `warmup` and the input checks |
| [`TRTInferX/examples/yolo11/main.cpp`](https://github.com/BreCaspian/TRTInferX/blob/5bf5f4696fa25cf6fe0334adc7d680389eefc90b/TRTInferX/examples/yolo11/main.cpp) | Command-line example for image, video and camera; shows every flag and its default |
| [`TRTInferX/include/Inference.h`](https://github.com/BreCaspian/TRTInferX/blob/5bf5f4696fa25cf6fe0334adc7d680389eefc90b/TRTInferX/include/Inference.h) | Core class `TRTInfer`, `RawImageInput`, `DetectObject`, and the per-stream buffers in `StreamContext` |
| [`TRTInferX/src/Inference.cpp`](https://github.com/BreCaspian/TRTInferX/blob/5bf5f4696fa25cf6fe0334adc7d680389eefc90b/TRTInferX/src/Inference.cpp) | Core code: engine loading, internal NMS engine, inference, and `createEngine()` for building from ONNX |
| [`TRTInferX/include/preprocess.h`](https://github.com/BreCaspian/TRTInferX/blob/5bf5f4696fa25cf6fe0334adc7d680389eefc90b/TRTInferX/include/preprocess.h) | Declares the GPU resize and normalize function |
| [`TRTInferX/include/postprocess.h`](https://github.com/BreCaspian/TRTInferX/blob/5bf5f4696fa25cf6fe0334adc7d680389eefc90b/TRTInferX/include/postprocess.h) | Declares GPU raw decoding and box restoration; documents the two raw layouts |
| [`TRTInferX/kernel/`](https://github.com/BreCaspian/TRTInferX/tree/5bf5f4696fa25cf6fe0334adc7d680389eefc90b/TRTInferX/kernel) | CUDA kernels `preprocess.cu` and `postprocess.cu` |
| [`TRTInferX/include/public.h`](https://github.com/BreCaspian/TRTInferX/blob/5bf5f4696fa25cf6fe0334adc7d680389eefc90b/TRTInferX/include/public.h) | Shared includes, limits and the `CHECK` macro, which may need a fix before building |
| [`TRTInferX/include/macros.h`](https://github.com/BreCaspian/TRTInferX/blob/5bf5f4696fa25cf6fe0334adc7d680389eefc90b/TRTInferX/include/macros.h) | `trt_destroy()`, which handles TensorRT objects with or without a `destroy()` method |
| [`TRTInferX/scripts/`](https://github.com/BreCaspian/TRTInferX/tree/5bf5f4696fa25cf6fe0334adc7d680389eefc90b/TRTInferX/scripts) | ONNX export, INT8 calibration data, and shell scripts for FP16 and INT8 engine export |
| [`TRTInferX/CMakeLists.txt`](https://github.com/BreCaspian/TRTInferX/blob/5bf5f4696fa25cf6fe0334adc7d680389eefc90b/TRTInferX/CMakeLists.txt) | Main build file; the README lists the TensorRT, CUDA and GPU architecture options |
| [`docs/PerformanceReport.md`](https://github.com/BreCaspian/TRTInferX/blob/5bf5f4696fa25cf6fe0334adc7d680389eefc90b/docs/PerformanceReport.md) | Performance report; raw records are in `docs/performance.txt` and `docs/log.txt` |
| [`models/`](https://github.com/BreCaspian/TRTInferX/tree/5bf5f4696fa25cf6fe0334adc7d680389eefc90b/models) | `initial/` for `.pt` weights and `exports/` for ONNX, engine and calibration files |
| [`test/`](https://github.com/BreCaspian/TRTInferX/tree/5bf5f4696fa25cf6fe0334adc7d680389eefc90b/test) | Folders for test images, videos and output; the README says the test data is in the GitHub Release |

## To run it on your robot

- GPU build: pass `TRT_INCLUDE_DIR`, `TRT_LIB_DIR`, `CUDA_TOOLKIT_ROOT_DIR` and `CMAKE_CUDA_ARCHITECTURES` to CMake. The README lists 86 for RTX 3060 to 3090, 87 for Jetson Orin and 89 for RTX 4080/4090.
- Versions: the README asks for TensorRT 10.0 or newer, CUDA 11.8 or newer and OpenCV 4.5 or newer. Build and runtime TensorRT versions must match, so plan to export the engine again on the target computer.
- Model: put your own `.pt` in `models/initial/` and run `TRTInferX/scripts/export_all.sh`. For INT8, use calibration images from your own camera and regenerate `calib.bin` if `--imgsz` or `--int8-batch` changes.
- Class count: set `EngineConfig::num_classes` in your code, or `--classes` in the example. Both default to 1.
- Tensor names: the input must be called `images`, set by `INPUT_BLOB_NAME` in `TRTInferX/include/Inference.h`. Output names are fixed in `initModule()` in `TRTInferX/src/Inference.cpp`.
- Raw output format: match `InferOptions::apply_sigmoid` and `box_fmt` (0 = cxcywh, 1 = xyxy) in `TRTInferX/include/api.h` to your model. The defaults are no extra sigmoid and cxcywh.
- Input size: `target_w` and `target_h` default to 640 in `EngineConfig`. Set them to the engine's input size, because `warmup()` also uses them.
- Camera: the example opens a camera through OpenCV with `--camera-id`. For an industrial camera, fill `ImageInput` from its driver as BGR, HWC, uint8 with a correct `stride_bytes`.

## Worth reusing

- `TRTInferX/include/api.h` and `TRTInferX/src/Api.cpp`: a small detection interface for your own node. Needs the core class, CUDA, TensorRT and OpenCV.
- `initNmsEngine()` in `TRTInferX/src/Inference.cpp`: builds a standalone GPU NMS engine in code. Needs TensorRT and its plugin library.
- `TRTInferX/scripts/gen_calib_bin.py`: makes a letterboxed float32 calibration batch. Needs only OpenCV for Python and NumPy.
- `TRTInferX/scripts/export_onnx.py`: command-line wrapper for YOLO export to ONNX. Needs the `ultralytics` package.
- `trt_destroy()` in `TRTInferX/include/macros.h`: frees TensorRT objects across API versions. Needs C++17.

## Watch out

- The active `CHECK` macro in `TRTInferX/include/public.h` lacks line-continuation backslashes, so it can break the build. A comment there says to swap in the commented-out version below it.
- `Api.cpp` never reads `InferOptions::iou`, `max_det` or `stream_override`, `EngineConfig::out_mode`, or the ROI fields of `ImageInput`. Setting them through `Api` has no effect.
- `api.h` lists RGB, GRAY, CHW, FP16 and FP32, but `Api::inferWithInfo()` accepts only BGR, HWC, uint8. Other formats print an error and return an empty result.
- The README's run command passes `--raw-sigmoid` and `--raw-xyxy`, but code comments say Ultralytics ONNX output usually already has sigmoid applied. For raw engines, check scores and boxes without these flags first.
- `~TRTInfer()` is empty and `Api` never calls `unInitModule()`. Destroying an `Api` object or calling `load()` again does not go through the cleanup function.
- `initModule()` checks main engine and context creation only with `assert`, which `NDEBUG` builds remove. In `Api`, a GPU image without `cuda_stream` only prints a warning, so you must synchronize it.
- Default thresholds differ: the example uses 0.08 for `--conf` and `--nms-score`, while `api.h` uses 0.25. The NMS thresholds are fixed when the internal NMS engine is built.
- The license is AGPL-3.0; read its terms before combining this with your own code. `public.h` always includes `NvOnnxParser.h`, although the README calls the parser necessary only for building engines.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
