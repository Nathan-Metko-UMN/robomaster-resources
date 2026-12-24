# SP Vision auto-aim ported to Jetson Orin Nano (YOLO11s-Pose, TensorRT)

<!-- source: https://github.com/Wsolitary/rm-jetson-auto-aim -->
<!-- section: vision/auto-aim -->
<!-- about: Auto-aim for Jetson Orin Nano using YOLO11s-Pose and TensorRT, 80-93 FPS for the full pipeline; no weights included, and the debug window sends no gimbal commands. -->

C++ auto-aim program that detects armor plates, tracks them and computes gimbal aim on a Jetson Orin Nano. It is a port of an Intel NUC/OpenVINO project to CUDA and TensorRT. The Jetson program is a debug window: it shows aim and fire-ready state but sends nothing to the embedded controller. Team not stated.

[Repository](https://github.com/Wsolitary/rm-jetson-auto-aim) · C · license: MIT · last change 2026-08-12

## What you need

- Jetson Orin Nano 8 GB with JetPack 6
- CUDA and TensorRT 10
- Hikrobot USB industrial camera (model not stated)
- Hikrobot MVS SDK installed in `/opt/MVS`
- OpenCV, Eigen3, fmt, spdlog, yaml-cpp
- CMake
- Python 3 with Ultralytics, for model export
- Your own YOLO11s-Pose weights: 2 classes (blue, red), 4 keypoints

## Build and run

1. Put your trained weights at `assets/rm_yolo11s_pose_2class_best_20260717.pt`. The file is not in the repository.
2. On the target Jetson, export to ONNX with the Ultralytics Python snippet in `README.md`: `imgsz=640`, `opset=17`, `simplify=False`, `dynamic=False`, `nms=False`.
3. Convert the ONNX file with `/usr/src/tensorrt/bin/trtexec`, using `--fp16 --memPoolSize=workspace:1024 --skipInference` and `--saveEngine` set to the matching `.fp16.engine` path in `assets/`.
4. Build: `cmake -S jetson -B build-jetson -DCUDAToolkit_ROOT=/usr/local/cuda`, then `cmake --build build-jetson -j2`.
5. Test the engine: `./build-jetson/yolov8_trt_smoke assets/rm_yolo11s_pose_2class_best_20260717.fp16.engine`.
6. Copy the settings: `cp jetson/sp_vision_params.yaml ~/Desktop/sp_vision_params.yaml`. Set model, enemy color, exposure, gain, thresholds and muzzle speed there.
7. Calibrate your camera and enter the intrinsics, distortion and camera-to-gimbal transform in `configs/standard3.yaml`.
8. Start: `chmod +x jetson/start_yolov8_live.sh`, then `./jetson/start_yolov8_live.sh`. The script expects the project at `/home/jetson/sp_vision_25-jetson`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Wsolitary/rm-jetson-auto-aim/blob/main/README.md) | Pipeline, model export, build, settings and measured speed |
| [`jetson/`](https://github.com/Wsolitary/rm-jetson-auto-aim/tree/main/jetson) | Jetson CMake project, start script and settings template |
| `jetson/sp_vision_params.yaml` | Template for the settings file that is copied to the desktop |
| `jetson/start_yolov8_live.sh` | Start script for the live recognition window |
| `configs/standard3.yaml` | Camera intrinsics, distortion and camera-to-gimbal transform |
| [`YOLO11_PIPELINE.md`](https://github.com/Wsolitary/rm-jetson-auto-aim/blob/main/YOLO11_PIPELINE.md) | Separate document on the YOLO11 pipeline, judging by its name |
| [`THIRD_PARTY_NOTICES.md`](https://github.com/Wsolitary/rm-jetson-auto-aim/blob/main/THIRD_PARTY_NOTICES.md) | Upstream sources, copyright and what this repository changed |
| [`calibration/`](https://github.com/Wsolitary/rm-jetson-auto-aim/tree/main/calibration) | Calibration folder; contents not described in the README |
| [`tasks/`](https://github.com/Wsolitary/rm-jetson-auto-aim/tree/main/tasks) | Top-level source folder; contents not described in the README |
| [`io/`](https://github.com/Wsolitary/rm-jetson-auto-aim/tree/main/io) | Top-level source folder; contents not described in the README |

## Good to know

- Measured on the Orin Nano 8 GB: about 6.63 ms (150 FPS) for YOLO11 FP16 inference alone, and about 80-93 FPS with capture, inference, display and aiming decision. Power mode, cooling, exposure and desktop load change this.
- The Jetson debug window only displays and logs yaw, pitch, tracking state and fire-ready state. To aim a real robot you must connect the output to your embedded controller; the README does not explain how.
- Neither weights nor TensorRT engines are included, and the README gives no download link, dataset or training steps. Export the engine on the target Jetson so it matches its TensorRT, CUDA and GPU.
- Pipeline: Hikrobot camera, CUDA color conversion and letterbox, YOLO pose model, digit classifier, PnP, EKF tracking, aiming decision, fire gating. The digit classifier can be turned off, which shows only raw YOLO boxes.
- The runtime reads tensor sizes from the engine and accepts both YOLOv8 (4x2 keypoints) and YOLO11 (4x3 keypoints). Expected YOLO11 tensors: input [1, 3, 640, 640], output [1, 18, 8400].
- Template settings include exposure 4.0 ms, gain 16.9, YOLO confidence 0.25, digit confidence 0.80 and muzzle speed 23.0 m/s. The file is read only at startup, so restart the program after a change.
- For another robot, recalibrate after any camera or lens change, set the muzzle speed, and adjust the start script if the project is not at its default path.
- MIT license. The project is a derivative of open-source RoboMaster vision code; see `THIRD_PARTY_NOTICES.md` for upstream credits.
- The repository was created and last changed on 2026-08-12 and has 0 stars. The README reports no match use or hit-rate results.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
