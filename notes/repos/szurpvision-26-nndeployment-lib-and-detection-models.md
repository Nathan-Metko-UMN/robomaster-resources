# NNdeployment: neural network deployment library and models, RobotPilots, RM2026

<!-- source: https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models -->
<!-- section: vision/deployment -->
<!-- about: C++20 library with armor plate and power rune keypoint models, run through OpenVINO or TensorRT, with test videos and an offline demo. -->

C++20 library from RobotPilots (Shenzhen University) that runs armor plate, radar station and power rune keypoint models through OpenVINO or TensorRT. Ships two armor models, one rune model, test videos and demos. It covers detection only: no camera driver, serial link, prediction, trajectory solving or robot control.

[Repository](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models) · C++ · RobotPilots (Shenzhen University) · 2026 · license: MIT · last change 2026-08-31 · **[Code tour](../code-tours/szurpvision-26-nndeployment-lib-and-detection-models.md)**

## What you need

- Linux x86_64, verified on Ubuntu 22.04
- C++20 compiler and CMake 3.22 or later
- OpenCV with core, imgproc, dnn, videoio (`libopencv-dev` is enough)
- OpenVINO C++ Runtime, 2025.4.1 in the install guide (default backend)
- Intel GPU with OpenCL / Level Zero drivers for the default configs, or a CPU after a config change
- `benchmark_app` on `PATH` for the speed test
- Optional: NVIDIA GPU, CUDA Toolkit and matching TensorRT
- No camera, serial link or robot needed for the demos

## Build and run

1. Install OpenCV with `sudo apt install -y libopencv-dev`, then add the Intel APT source and run `sudo apt install -y openvino-2025.4.1`.
2. Configure: `cmake -S . -B build -DNNDEPLOYMENT_ENABLE_TENSORRT=OFF -DCMAKE_BUILD_TYPE=Release`
3. Build: `cmake --build build -j`. Libraries go to `build/lib`, programs to `build/bin`.
4. Without a supported Intel GPU, set `device` to `CPU` in each node of `src/app_plugin/detector/config/detect.json`.
5. Check the build: `ctest --test-dir build --output-on-failure -R '^detector_smoke$'`. This test uses its own CPU config.
6. Run `./build/bin/main` for the V5 armor, V8 armor and rune demos. Annotated videos are written to `build/results/main/`.
7. Run `./build/bin/main_test_speed` for timing: 2000 inferences per model, then 20 s of `benchmark_app`. Results append to `build/bin/network_mpt.log`.
8. For TensorRT, build in `build-trt` with `-DNNDEPLOYMENT_ENABLE_TENSORRT=ON`, then pass your own `.trt` engine path, `sync` and `tensorrt` through the public interface.

## Where things are

| Path | What is there |
|---|---|
| `src/core/algorithm/NNdeployment/README.md` | Interface notes; start here if you only need the library |
| `src/core/algorithm/NNdeployment/interface/` | Public classes and result structures |
| `src/core/algorithm/NNdeployment/src/inference/` | OpenVINO and TensorRT backends |
| `src/core/algorithm/NNdeployment/src/postprocess/network_postprocess.cpp` | Decoding rules for each model output layout |
| `src/core/algorithm/NNdeployment/src/preprocess/` | Image scaling and padding |
| `src/app_plugin/detector/` | Minimal integration example that pairs async results with their frames |
| `src/app_plugin/detector/config/detect.json` | Model path, device, inference mode and score threshold |
| `src/app_plugin/detector/examples/main.cpp` | Offline demo of all three models |
| `src/app_plugin/detector/tests/` | Smoke test, its CPU config and the speed test |
| `resource/videos/` | 10 s result videos for armor and rune |

## Good to know

- Two top-level folders have Chinese names: one holds the models (subfolders `onnx`, `openvino`), the other 8 test videos. V8 armor and rune come as ONNX and OpenVINO FP16, V5 armor as OpenVINO only. No radar station model is listed, only decoding support.
- Armor results give 4 corners in image pixels, class, color, plate size and score. Rune results give 5 points: four corners plus the R mark. Pass `my_color` 0 if you are red, 1 if blue, 2 to keep both colors.
- Intel NUC13 iGPU, end to end: V5 armor 5.56 ms (180 FPS, async), V8 armor 6.56 ms (152 FPS, async), rune 7.94 ms (126 FPS, sync).
- On six videos (12,779 frames) showing only engineer plates, V8 made 19,225 detections with 7 wrong classes; V5 made 18,281 with none. This does not test the other classes.
- V8 is better at image edges, single light bars, outposts and white plates, but classifies slightly worse and runs slower. It no longer recognizes infantry 5 or purple.
- V5 was trained in 2025 without the ore exchange station, so it may report your own station as armor. It is also weak on white and purple plates.
- `async` returns results 1 frame late, `async4` 3 frames late. The example detectors pair each result with its frame using a delay you pass in (0 for `sync`, 1, 3). If you change `infer_mode`, change that number too.
- `auto` picks the decoder from the output tensor shape and throws an error on unknown shapes. A custom model must match a supported layout or needs a new decoder.
- Code and docs are MIT. The README says the included models, videos and images may also be redistributed. TensorRT replaces OpenVINO at build time, and no `.trt` engine is listed. The README does not provide training code or the dataset.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
