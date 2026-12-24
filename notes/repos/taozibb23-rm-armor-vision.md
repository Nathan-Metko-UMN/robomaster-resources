# rm-armor-vision: YOLO26-pose armor plate corner detection in C++ and ROS2

<!-- source: https://github.com/taozibb23/rm-armor-vision -->
<!-- section: vision/armor-detection -->
<!-- about: Trains a YOLO26-pose armor plate corner detector and runs it in C++ with onnxruntime and ROS2 Humble; a few Hz on CPU, weights not included. -->

Trains a YOLO26-pose model to find armor plates and their 4 corners, exports it to ONNX, runs it in C++ with onnxruntime, and publishes annotated images in ROS2. A personal learning and team assessment project by GitHub user taozibb23, not a full auto-aim system. No robot type is named.

[Repository](https://github.com/taozibb23/rm-armor-vision) · C++ · license: not stated · last change 2026-09-19

## What you need

- Ubuntu 22.04
- OpenCV 4.5.4
- onnxruntime 1.23.2 (CPU)
- ROS2 Humble with cv_bridge
- C++17 compiler (g++)
- Training: Python 3.10.12, ultralytics 8.4.142, PyTorch
- Training GPU used by the author: RTX 4060 Laptop, 8 GB
- XJTLU 2023 Keypoints dataset

## Build and run

1. Get the XJTLU 2023 Keypoints dataset and check the settings in `01-yolo-training/dataset.yaml` (14 classes, 4 keypoints).
2. Train with `01-yolo-training/train.sh`, then export with `01-yolo-training/export_onnx.sh`.
3. Put the exported `best.onnx` in `02-onnx-inference/weights/`.
4. In `02-onnx-inference`, compile `draw_refactored.cpp` with `g++ -std=c++17`, adding your onnxruntime include and library paths, an rpath, and the OpenCV flags from `pkg-config`. The README has the full command.
5. Test on a video: `./draw_refactored weights/best.onnx test.mp4`. The result is written to `out.mp4`.
6. For ROS2, copy `armor_pkg` into your workspace, edit the paths in its CMakeLists, then run `colcon build --packages-select armor_pkg`.
7. Source `/opt/ros/humble/setup.bash` and `install/setup.bash`, then run `ros2 run armor_pkg armor_yolo_node`.
8. Check the rate with `ros2 topic hz /armor_image`, and view the `/armor_image` topic in `rviz2`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/taozibb23/rm-armor-vision/blob/main/README.md) | Overview, results, build commands and troubleshooting table |
| `01-yolo-training/README.md` | Training details, per-class results |
| `01-yolo-training/dataset.yaml` | Dataset configuration: 14 classes, 4 keypoints |
| `01-yolo-training/train.sh` | Training command |
| `01-yolo-training/export_onnx.sh` | ONNX export command |
| `01-yolo-training/results/` | Training and PR curves, confusion matrix, args.yaml, results.csv |
| `02-onnx-inference/draw_refactored.cpp` | C++ video inference program |
| `03-ros2-integration/README.md` | ROS2 setup, CMake path changes, problems met |
| [`docs/`](https://github.com/taozibb23/rm-armor-vision/tree/main/docs) | Full text of three companion blog posts |
| `docs/demo.mp4` | Demo video of detection in low light |

## Good to know

- Model weights (`.onnx`, `.pt`) are not included, so you must train first. The author trained from random initialization for 100 epochs in about 68 minutes.
- The dataset has 6732 images: 4224 for training and 2508 for validation.
- Validation results for boxes: precision 0.850, recall 0.760, mAP50 0.842, mAP50-95 0.559. For corners: precision 0.744, recall 0.662, mAP50 0.675, mAP50-95 0.610.
- Class `R5` has a box mAP50 of 0.897 but a corner mAP50 of only 0.329. The author blames poor corner labels for that class.
- The ROS2 node runs at about 20 Hz when only forwarding images and drops to a few Hz with CPU inference. The author suggests smaller input, frame skipping, FP16/INT8, TensorRT or threading as fixes.
- Letterbox, decoding of 8400 candidates, IoU, NMS and coordinate restoration are written by hand. Input must match training: gray padding 114, BGR to RGB, divide by 255, HWC to CHW.
- If `libonnxruntime.so.1` is not found at run time, add the missing symlink, set `INSTALL_RPATH` in CMake, or set `LD_LIBRARY_PATH`.
- The README describes only annotated image output. It mentions no pose solving, tracking, trajectory compensation or gimbal control, so those would have to come from elsewhere.
- No code license is stated. The README asks users to credit the source of the XJTLU dataset.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
