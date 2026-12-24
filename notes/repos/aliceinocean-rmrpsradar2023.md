# RMRPSradar2023: single-camera radar station program, RPS (China Univ. of Petroleum), 2023

<!-- source: https://github.com/AliceInOcean/RMRPSradar2023 -->
<!-- section: vision/radar -->
<!-- about: 2023 radar station program from team RPS in C++: one Hikrobot camera, YOLOv5 on TensorRT and six hand-picked field points; you must supply your own ONNX model. -->

C++ program for a RoboMaster radar station by team RPS, China University of Petroleum (East China), 2023 season. One industrial camera and YOLOv5 on TensorRT locate robots on the field and show them on a minimap. The ONNX model is not usable as shipped, so you must supply your own.

[Repository](https://github.com/AliceInOcean/RMRPSradar2023) · C++ · RoboPioneers (China University of Petroleum, East China) · 2023 · license: For RoboMaster teams only; no commercial use · last change 2024-01-27

## What you need

- Hikrobot MV-CA016-10UC industrial camera and its Hikrobot driver
- Author's computer: Intel Core i5-11400, GeForce RTX 3050 Laptop GPU (4 GB)
- Ubuntu 20.04 LTS, GCC 9.4.0
- CUDA 11.4, cuDNN 8.6.0
- TensorRT 8.5.1.7
- OpenCV 4.8.0
- Sophus, Eigen3, fmt, yaml-cpp (versions not given)
- YOLOv5 v6.0 model exported to ONNX with a single output

## Build and run

1. Install the listed libraries, then set `CUDA_GEN_CODE` (line 20 of `CMakeLists.txt`) for your GPU. The RTX 3050 and RTX 3070 both use `-gencode=arch=compute_86, code=sm_86`.
2. In `Net/TRTInfer/src/Inference.cpp`, near line 133, add an empty `TRTInfer::TRTInfer()` constructor and a `TRTInfer::getDevice(const int device)` that calls `cudaSetDevice(device)`. The README has the code.
3. Supply a single-output YOLOv5 v6.0 ONNX file with 13 classes: RG, R1 to R5, BG, B1 to B5, car. The order must match `cls_to_string` in `general/general.cpp`.
4. In `general/general.cpp`, set `pictureSource` to `picture_dir`, `single_picture`, `video` or `camera_`, and review the other commented parameters.
5. Edit the paths in `config.yaml`. For `picture_dir`, name images with consecutive numbers, such as `1200.jpg`, and set `picture_dir_start` to the first one to open.
6. For serial output, give your user permission on the port and set `Port_isOpen = TF::false_;` at line 17 of `general/general.cpp`, as the README instructs.
7. Set the 3D field parameters in `Place/src/place_post_cfg.cpp`, then build and run `main.cpp`. The first run converts ONNX to a TensorRT engine, which takes 1 to 10 minutes.
8. Click the six field points shown in the README picture, then press any key to start. Press `q` to quit. In `picture_dir` mode, `z` and `x` show the previous and next image.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/AliceInOcean/RMRPSradar2023/blob/main/README.md) | Setup and usage in Chinese, with pictures of the six points to click |
| [`main.cpp`](https://github.com/AliceInOcean/RMRPSradar2023/blob/main/main.cpp) | Main program file |
| [`config.yaml`](https://github.com/AliceInOcean/RMRPSradar2023/blob/main/config.yaml) | File paths and related settings |
| [`general/`](https://github.com/AliceInOcean/RMRPSradar2023/tree/main/general) | Shared classes and most parameter initialization; `general.cpp` sets the input mode, serial option and class names |
| [`Net/`](https://github.com/AliceInOcean/RMRPSradar2023/tree/main/Net) | Detection network wrapper (`Net.cpp`, `Net.h`) plus YOLOv5 TensorRT code from team TUP |
| [`Place/`](https://github.com/AliceInOcean/RMRPSradar2023/tree/main/Place) | Pixel and world coordinate conversion, mouse point picking, 3D field parameters |
| [`Camera/`](https://github.com/AliceInOcean/RMRPSradar2023/tree/main/Camera) | Industrial camera code |
| [`Port/`](https://github.com/AliceInOcean/RMRPSradar2023/tree/main/Port) | Serial port code |
| [`Image/`](https://github.com/AliceInOcean/RMRPSradar2023/tree/main/Image) | Display of detection results |
| [`CMakeLists.txt`](https://github.com/AliceInOcean/RMRPSradar2023/blob/main/CMakeLists.txt) | Build file; the GPU architecture flag must match your card |
| [`docs/`](https://github.com/AliceInOcean/RMRPSradar2023/tree/main/docs) | README illustrations |

## Good to know

- The README gives no build commands. It only says to edit `CMakeLists.txt` and run `main.cpp`.
- The author's earlier `best_.onnx` is not a single-output file, so you must prepare your own. No training data or training steps are described.
- The README says a test image is provided for `single_picture` mode and lists a `something` folder for test images and ONNX files, but that folder is not in the repository's top level. Expect to supply your own.
- Position comes from one camera and six hand-picked field points. A wrong click cannot be undone; you must restart the program.
- The library index entry says the author reports roughly meeting a 60 cm error limit, but the README gives no accuracy or frame rate figures.
- A ramp jump warning worked in the team's own tests but was not confirmed at a competition. The README also mentions unstable features that it does not list.
- The serial setting looks inverted: the README says to set `Port_isOpen` to `TF::false_` when using serial. Check the code before relying on it.
- The TensorRT inference code comes from team TUP (Shenyang Aerospace University), `tup-robomaster/TRTInferenceForYolo`, branch `yolov5`.
- No license is stated. The last change was 2024-01-27, and the program targets the 2023 season, so check field parameters and the serial protocol against current rules.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
