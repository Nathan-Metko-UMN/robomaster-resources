# RP24-DetectionModel: armor plate detection model, RobotPilots (Shenzhen University), 2024

<!-- source: https://github.com/broalantaps/RobotDetectionModel -->
<!-- section: vision/armor-detection -->
<!-- about: Armor plate detection models (ONNX) with C++ OpenVINO inference code from Shenzhen University's RobotPilots; outputs four corners, color and number at about 100 FPS on a NUC12. -->

Trained neural network for auto-aim by RobotPilots, Shenzhen University. It finds armor plates and returns four corner points, color and number. The repository holds two ONNX models and C++ OpenVINO inference code (one .cpp and one .h file), not a complete auto-aim program.

[Repository](https://github.com/broalantaps/RobotDetectionModel) · C++ · RobotPilots (Shenzhen University) · 2024 · license: not stated · last change 2026-06-02 · **[Code tour](../code-tours/broalantaps-robotdetectionmodel.md)**

## What you need

- Onboard computer used by the team: Intel NUC12WSKi7 with 2 x 16 GB RAM at 3200 MHz
- Intel integrated GPU with compute runtime 23.09.25812.14 and graphics compiler 1.0.13463.18
- Ubuntu 20 or 22 (the README gives an OpenVINO package source for each)
- OpenVINO 2024.0.0 (the README says version 23 also works)
- Hikvision (Hikrobot) industrial camera, model not stated

## Build and run

1. Enable the NUC GPU: in a new folder, download the Intel packages and `ww09.sum` linked in the README. Check them with `sha256sum -c ww09.sum`, then run `sudo dpkg -i *.deb`.
2. Download Intel's package key from the README link and add it with `sudo apt-key add GPG-PUB-KEY-INTEL-SW-PRODUCTS.PUB`.
3. Add the OpenVINO 2024 apt source line for Ubuntu 20 or 22 from the README, then run `sudo apt update`.
4. Check the source with `apt-cache search openvino`, then install with `sudo apt install openvino-2024.0.0`.
5. Add `OpenvinoInfer.cpp` and `OpenvinoInfer.h` to your own C++ project and load `Model/0526.onnx`. The README gives no build steps or example call.
6. Set the camera to low exposure and high gain, with the lens aperture closed slightly from fully open.

## Where things are

| Path | What is there |
|---|---|
| [`Model/0526.onnx`](https://github.com/broalantaps/RobotDetectionModel/blob/main/Model/0526.onnx) | Newer model, announced 2025-08-09; start with this one |
| [`Model/0708.onnx`](https://github.com/broalantaps/RobotDetectionModel/blob/main/Model/0708.onnx) | Earlier model |
| [`OpenvinoInfer.h`](https://github.com/broalantaps/RobotDetectionModel/blob/main/OpenvinoInfer.h) | Header for the C++ OpenVINO inference code |
| [`OpenvinoInfer.cpp`](https://github.com/broalantaps/RobotDetectionModel/blob/main/OpenvinoInfer.cpp) | C++ OpenVINO inference code |
| [`README.md`](https://github.com/broalantaps/RobotDetectionModel/blob/main/README.md) | Output layout, camera tips, GPU driver and OpenVINO installation (Chinese, commands in English) |

## Good to know

- Network: modified YOLOv5 with a MobileNetV3 backbone, trained on about 15,000 images using RTX 4090-class GPUs (4 rented, 1 owned). The team reports a stable 100 FPS for inference alone on the NUC GPU.
- Output indices: 0 to 7 are the four corner points, counterclockwise from top left; 8 is confidence; 9 to 12 are color (red, blue, gray, purple); 13 to 21 are the number class.
- Number classes in order: G sentry, 1, 2, 3, 4, 5, O outpost, Bs base, Bb base large armor plate.
- The team says model 0526 is clearly better than 0708 in accuracy and performance, but gives no figures for either.
- False detections usually last one frame. The team suggests locking a target only after three consecutive detections, and a higher confidence threshold on sentries.
- If results cannot be reproduced, the README points to the computer, its memory modules and the OpenVINO version as likely causes.
- Not included: training code, dataset, build file, example program, tracking, trajectory or gimbal control. Retraining for other plates needs your own data and pipeline.
- No license is stated. Ask the authors before reusing the models or code.
- The GitHub description says 2022, but the README title is RP24 and it links a video from the 2024 southern regional. The video is on Baidu Pan, extraction code RP24.

## Known problems and fixes

- **Does the model take a single-channel grayscale image?** No. It takes a three-channel BGR image with input shape {1, IMAGE_HEIGHT, IMAGE_WIDTH, 3}. The first dimension is the batch size and the last is the number of channels. ([issue 1](https://github.com/broalantaps/RobotDetectionModel/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
