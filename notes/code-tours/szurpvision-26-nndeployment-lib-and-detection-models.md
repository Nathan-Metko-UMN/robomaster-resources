# Code tour: NNdeployment: YOLO armor and power rune detection library, RobotPilots, 2026

<!-- source: https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models -->
<!-- section: vision/deployment -->
<!-- about: C++20 library that runs YOLO v5/v8 armor plate and power rune keypoint models through OpenVINO or TensorRT, with models, an offline video demo and a speed test. -->

C++20 library that runs YOLO v5/v8 keypoint models on images and returns armor plate or power rune corners in original image pixels. It runs on an x86_64 Linux PC (Ubuntu 22.04 verified) with OpenVINO, or TensorRT as a build option. Offline demo, speed test and smoke test are included; there is no camera, serial or aiming code.

[Repository](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models) · RobotPilots (Shenzhen University) · 2026 · license: MIT · commit `ccb5dfe` of 2026-08-31 · [README notes](../repos/szurpvision-26-nndeployment-lib-and-detection-models.md)

## How it runs

1. `main()` in `src/app_plugin/detector/examples/main.cpp` takes the project root (argument 1) and config file (argument 2, default `detect.json`), then runs `armor_v5`, `armor_v8` and `rune_detect` one after another.
2. `loadModelConfigFromJson()` in `network_deployment_lib.cpp` reads `xml`, `infer_mode`, `deploy_way`, `postprocess_mode`, `device` and `score_threshold` for one key. `xml` is required. Other defaults: async, openvino, auto-detect, GPU, 0.5.
3. The `OpenVINOEngine` constructor in `network_deployment_openvino.cpp` loads the model, adds BGR to RGB conversion and division by 255, compiles it, and creates 1 (`sync`), 2 (`async`) or 4 (`async4`) requests.
4. For each video frame, `ArmorDetector::process()` or `RuneDetector::process()` in `NNDetector.cpp` stores a copy in a queue and calls `netProcess()` on the model.
5. `preProcessImage()` in `network_preprocess.cpp` resizes to the model input. If the aspect ratio differs it pads with gray 124. It saves `scale`, `pad_x` and `pad_y` in `m_infer_param`.
6. `infer()` picks the mode; the work is in `network_deployment_openvino.cpp`. `syncInfer()` returns this frame's result, `asyncInfer()` the result from 1 call earlier, `asyncInfer4()` from 3 calls earlier.
7. Armor: `V5InfantryPostProcessor` in `network_postprocess.cpp` reads 22 values per candidate, applies the score threshold, drops purple and own-color plates, maps corners back to the image and runs `NMSBoxes`.
8. Power rune: `RunePostProcessor` in `network_postprocess.cpp` needs at least 3 of 5 keypoints above 0.8 confidence, then removes duplicates by center distance in pixels with `centerDistanceNMS()`.
9. `NNDetector.cpp` returns the stored frame that matches the results, or `std::nullopt` during warm-up. `main.cpp` draws the points and writes three MP4 files to `build/results/main`.
10. Separate program `src/app_plugin/detector/tests/main_test_speed.cpp` runs 2000 inferences per model on one frame, then OpenVINO `benchmark_app` for 20 s. `network_performance.cpp` appends the report to `network_mpt.log` beside the executable.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models/blob/ccb5dfe09696edeea445ffb8f99adaa7c383ec3a/README.md) | Chinese guide: dependencies, OpenCV and OpenVINO install, build commands, demo, interface and config notes |
| [`src/core/algorithm/NNdeployment/interface/network_deployment_interface.hpp`](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models/blob/ccb5dfe09696edeea445ffb8f99adaa7c383ec3a/src/core/algorithm/NNdeployment/interface/network_deployment_interface.hpp) | Public API: `ArmorModel`, `RuneModel`, `JsonConfig`, `DebugConfig`, `NetArmorResult`, `NetRuneResult`. Start here |
| [`src/app_plugin/detector/config/detect.json`](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models/blob/ccb5dfe09696edeea445ffb8f99adaa7c383ec3a/src/app_plugin/detector/config/detect.json) | Model file, inference mode, device and threshold for each model key (contents not read for this tour) |
| [`src/app_plugin/detector/examples/main.cpp`](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models/blob/ccb5dfe09696edeea445ffb8f99adaa7c383ec3a/src/app_plugin/detector/examples/main.cpp) | Offline demo on test videos, with drawing code for corners and labels |
| [`src/app_plugin/detector/src/NNDetector.cpp`](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models/blob/ccb5dfe09696edeea445ffb8f99adaa7c383ec3a/src/app_plugin/detector/src/NNDetector.cpp) | Thin wrapper that pairs each result with the frame it came from |
| [`src/core/algorithm/NNdeployment/inc/network_deployment_lib.hpp`](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models/blob/ccb5dfe09696edeea445ffb8f99adaa7c383ec3a/src/core/algorithm/NNdeployment/inc/network_deployment_lib.hpp) | `YOLOModel`, `InferParam` and the enums for backend, inference mode and postprocess mode |
| [`src/core/algorithm/NNdeployment/src/network_deployment_lib.cpp`](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models/blob/ccb5dfe09696edeea445ffb8f99adaa7c383ec3a/src/core/algorithm/NNdeployment/src/network_deployment_lib.cpp) | JSON loading, option parsing, default NMS thresholds and the preprocess, infer, postprocess sequence |
| [`src/core/algorithm/NNdeployment/src/preprocess/network_preprocess.cpp`](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models/blob/ccb5dfe09696edeea445ffb8f99adaa7c383ec3a/src/core/algorithm/NNdeployment/src/preprocess/network_preprocess.cpp) | Resize and gray padding shared by both backends |
| [`src/core/algorithm/NNdeployment/src/inference/network_deployment_openvino.cpp`](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models/blob/ccb5dfe09696edeea445ffb8f99adaa7c383ec3a/src/core/algorithm/NNdeployment/src/inference/network_deployment_openvino.cpp) | OpenVINO engine: model compile, sync, 2-request and 4-request pipelines |
| [`src/core/algorithm/NNdeployment/src/inference/network_deployment_tensorrt.cpp`](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models/blob/ccb5dfe09696edeea445ffb8f99adaa7c383ec3a/src/core/algorithm/NNdeployment/src/inference/network_deployment_tensorrt.cpp) | Optional TensorRT engine: loads a serialized engine file and manages CUDA buffers |
| [`src/core/algorithm/NNdeployment/inc/postprocess/network_postprocess.hpp`](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models/blob/ccb5dfe09696edeea445ffb8f99adaa7c383ec3a/src/core/algorithm/NNdeployment/inc/postprocess/network_postprocess.hpp) | One class per model type, with the class name and color name lists in Chinese |
| [`src/core/algorithm/NNdeployment/src/postprocess/network_postprocess.cpp`](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models/blob/ccb5dfe09696edeea445ffb8f99adaa7c383ec3a/src/core/algorithm/NNdeployment/src/postprocess/network_postprocess.cpp) | Output decoding for armor V5, armor V8, radar station and power rune; white-plate history check |
| [`src/app_plugin/detector/tests/detector_smoke_test.cpp`](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models/blob/ccb5dfe09696edeea445ffb8f99adaa7c383ec3a/src/app_plugin/detector/tests/detector_smoke_test.cpp) | Automatic test: model loading, blank image, empty input, bad config, wrong model type. Uses `detector_smoke.json` |
| [`src/app_plugin/detector/tests/main_test_speed.cpp`](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models/blob/ccb5dfe09696edeea445ffb8f99adaa7c383ec3a/src/app_plugin/detector/tests/main_test_speed.cpp) | Speed test for the three models |
| Models folder at the root (Chinese name), subfolder openvino | Three OpenVINO models: infantry V5n, infantry V8n, rune V8n |
| Test videos folder at the root (Chinese name) | AVI clips: armor spinning at near, middle and far range, armor moving sideways, and the power rune |

## To run it on your robot

- Device: set `device` in `src/app_plugin/detector/config/detect.json`. README default is `GPU` (Intel, needs compute drivers); use `CPU` without one. `main_test_speed.cpp` hard-codes `GPU` for `benchmark_app`, so change that too.
- Own color: pass `my_color` to `netProcess()` from your referee system data: 1 = we are blue, 0 = we are red. The demo passes 2, which keeps both colors.
- Image input: replace the `cv::VideoCapture` loop in `main.cpp` with your camera driver. Frames must be 8-bit, 3-channel BGR.
- Image size: comments in `network_preprocess.cpp` say 2026 images are 1440x1080 for a 640x480 model input. Other aspect ratios work but get gray padding.
- Pipeline delay: if you change `infer_mode` in the JSON, also change `pipeline_delay` in the calling code. For OpenVINO use 0 for `sync`, 1 for `async`, 3 for `async4`.
- Own model: put it in the models folder and set `xml` in `detect.json`. The output layout must match a decoder in `network_postprocess.cpp`. V5 armor expects 22 columns: 8 corner values, 1 score, 4 colors, 9 classes.
- NVIDIA PC: build with `-DNNDEPLOYMENT_ENABLE_TENSORRT=ON`, which replaces OpenVINO. Pass a `.trt` engine made for your GPU, `sync` and `tensorrt`. Tensor names must be `images` and `output0`.
- Aiming: add your own pose, tracking and trajectory code. The library returns only pixels; armor corners are ordered top-left, bottom-left, bottom-right, top-right.

## Worth reusing

- `src/core/algorithm/NNdeployment` as a whole: a detector behind one header. Needs OpenCV and either OpenVINO or TensorRT with CUDA.
- `OpenVINOEngine` async code: 2-request and 4-request pipelines where each request owns its input buffer. Needs OpenVINO and the `InferenceEngine` base class.
- `preProcessImage()`: resize with padding, plus the scale and offset needed to map points back. Needs only OpenCV once separated from the class.
- `shouldAppendArmorResult()` and `getArmorIoU()`: keep a white plate only if a stored recent result has an enemy-color plate of the same class with IoU above 0.3. Needs OpenCV and `NetArmorResult`.
- `takeMatchedFrame()` queue in `NNDetector.cpp`: keeps delayed results with the right image. Needs only OpenCV and the standard library.
- `runOfficialBenchmark()` in `network_performance.cpp`: runs `benchmark_app` and logs a Markdown table. Linux only; needs `benchmark_app` on `PATH`.

## Watch out

- The demo and smoke test open an armor MP4 in the test videos folder. The file list used for this tour is partial (41 of 56 files) and shows only AVI clips, so check that the MP4 exists before running them.
- `async` results belong to the previous frame. If you call `ArmorModel` directly, the first result comes from a gray start-up image, and you must pair results with the right frame, timestamp and gimbal pose yourself.
- Corners from delayed results are scaled with the newest frame's `m_infer_param`. Changing the image size while running in `async` or `async4` gives wrong coordinates for the frames in between.
- The V5 decoder sets `size` from the class only: hero (1) and base bottom (7) are large, all others small. An infantry robot with large plates would be reported as small, which breaks distance estimates.
- In the TensorRT engine, `asyncInfer()` has the same code as `syncInfer()` and waits for the result, so its delay is 0. `async4` throws an error. CUDA return codes are not checked.
- NMS thresholds are fixed in `defaultNmsThreshold()`: 0.2 overlap for armor, 100 pixels for the power rune. The JSON loader reads no key for them. Detections with any keypoint outside the image are dropped.
- The smoke test passes even if no armor plate or power rune is found in the real frame. It checks only that an image comes back and that a blank image gives no results.
- A radar station decoder exists (`LidarPostProcessor`), but the partial file list shows no radar model or `.trt` engine. Part of `network_postprocess.cpp` was cut from the copy read for this tour, so V8 and radar decoding were not checked.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
