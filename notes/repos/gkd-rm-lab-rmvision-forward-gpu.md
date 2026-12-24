# RMvision_forward_gpu: GPU-accelerated auto-aim armor plate detector, GKD

<!-- source: https://github.com/GKD-RM-Lab/RMvision_forward_gpu -->
<!-- section: vision/armor-detection -->
<!-- about: C++ armor plate detector from GKD that runs a YOLO keypoint model on an Intel integrated GPU and solves PnP, at about 23 ms per frame on an older NUC. -->

C++ front end for auto-aim by the GKD team. A YOLO keypoint model finds the four corners of an armor plate on an Intel integrated GPU, then PnP gives the plate's position and rotation relative to the camera. It covers detection and pose; the README describes no aiming, firing or serial link.

[Repository](https://github.com/GKD-RM-Lab/RMvision_forward_gpu) · C++ · GKD (University of Chinese Academy of Sciences) · license: not stated · last change 2026-05-30

## What you need

- Computer with an Intel integrated GPU (GKD tested on an older NUC)
- Ubuntu 22.04 (implied by the package sources); newer NUCs need a 6.x kernel for the GPU driver
- OpenCL 3.0 with Intel compute-runtime 24.52.32224.5
- OpenCV 4.8 or newer, built from source with DNN and OpenCL enabled
- OpenVINO 2024.6.0
- Eigen3 and Ceres (listed under the EKF setup step)
- Camera with adjustable gain (0 to 16.8) and exposure; model not stated
- Calibration board

## Build and run

1. On a newer NUC, first install the 6.x kernel: `sudo apt install --install-recommends linux-generic-hwe-22.04`. Older NUCs can skip this.
2. Download the Intel graphics compiler 2.5.6 and compute-runtime 24.52.32224.5 packages listed in `readme.md`, then run `sudo dpkg -i *.deb` and `sudo apt install ocl-icd-libopencl1`.
3. Build OpenCV 4.8.0 with opencv_contrib using the README's CMake flags, including `-DWITH_OPENCL=ON` and `-DBUILD_opencv_dnn=ON`. Change `OPENCV_EXTRA_MODULES_PATH`, which points to the author's home folder.
4. Add Intel's OpenVINO 2024 apt source as shown in the README, then run `sudo apt install openvino-2024.6.0`.
5. Install Eigen with `sudo apt install libeigen3-dev`, adjust its include path as the README's linked post explains, and install Ceres from its official instructions.
6. In `config/config.yaml`, set the model paths, confidence threshold, camera gain, exposure, frame rate, and small and large armor plate dimensions (measured on the light bars).
7. Set the calibration board size, square size, image count and sampling period in the same file, then calibrate. This generates the camera parameter YAML file.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/GKD-RM-Lab/RMvision_forward_gpu/blob/master/readme.md) | Settings, output format, timing and environment setup, in Chinese |
| [`config/`](https://github.com/GKD-RM-Lab/RMvision_forward_gpu/tree/master/config) | `config.yaml` for all settings, plus `camera_paramets.yaml` (spelled this way), written by calibration |
| [`src/`](https://github.com/GKD-RM-Lab/RMvision_forward_gpu/tree/master/src) | Source code |
| [`models/`](https://github.com/GKD-RM-Lab/RMvision_forward_gpu/tree/master/models) | Model files |
| [`lib/`](https://github.com/GKD-RM-Lab/RMvision_forward_gpu/tree/master/lib) | Library folder; contents not described in the README |
| [`CMakeLists.txt`](https://github.com/GKD-RM-Lab/RMvision_forward_gpu/blob/master/CMakeLists.txt) | CMake build definition |
| [`build.sh`](https://github.com/GKD-RM-Lab/RMvision_forward_gpu/blob/master/build.sh) | Build script; not explained in the README |
| [`Grid-v1-10x8.3mf`](https://github.com/GKD-RM-Lab/RMvision_forward_gpu/blob/master/Grid-v1-10x8.3mf) | 3D-print file, by its name a 10x8 grid, possibly the calibration board |

## Good to know

- Measured on GKD's older NUC, per frame: preprocessing 6.4 ms, inference 16.4 ms, postprocessing 0.34 ms, total 23.2 ms. The authors estimate a steady 40 frames per second.
- Load in that test: about 62% of the integrated GPU, about 60% of one CPU core, and about 10% of the CPU overall.
- Output is `std::vector<yolo_kpt::Object>`: box, label, confidence, PnP status (-1 no solution, 0 not computed, 1 done), missing corner (0 top left, 1 bottom left, 2 bottom right, 3 top right, -1 none), and translation and rotation vectors from the camera origin.
- `rect_cut` crops the image to a square. Without it the detector still works, but letterbox resizing to the square YOLO input loses some pixels. Recalibrate the camera after changing this setting.
- Speedups the authors suggest but list as not done: run preprocessing on the GPU, run preprocessing and inference asynchronously, or convert the model to FP16, which would reduce corner accuracy.
- The README does not explain how to build or start this program, or how to launch calibration. Start with `build.sh`, `CMakeLists.txt` and `src/`.
- The README gives no camera model, training data, training steps, class list or detection accuracy. Check that the supplied model and label numbers suit your armor plates.
- The README lists `model_path_xml` twice for the model paths; the second is probably a typo for another key. Check the names in `config/config.yaml`.
- No license is stated, so reuse terms are unclear; ask GKD before copying code or models.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
