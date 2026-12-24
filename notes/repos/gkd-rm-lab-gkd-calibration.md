# GKD_Calibration: intrinsic calibration tool for Hikvision cameras (GKD, UCAS)

<!-- source: https://github.com/GKD-RM-Lab/GKD_Calibration -->
<!-- section: vision/camera-calibration -->
<!-- about: C++17 and OpenCV tool from team GKD that calibrates Hikvision camera intrinsics from live checkerboard images and saves the camera matrix and distortion to YAML. -->

C++17 and OpenCV program that grabs live images from a Hikvision camera, finds checkerboard corners and computes the camera matrix and distortion coefficients. Made by team GKD (University of Chinese Academy of Sciences). The README does not name a specific robot type.

[Repository](https://github.com/GKD-RM-Lab/GKD_Calibration) · C++ · GKD (University of Chinese Academy of Sciences) · license: not stated · last change 2025-09-19

## What you need

- Hikvision camera supported by the MVS SDK
- Hikvision MVS SDK (the manual build example uses /opt/MVS)
- OpenCV development libraries
- OpenVINO toolkit
- nlohmann_json
- X11
- CMake 3.16 or newer
- Compiler with C++17 support
- Printed checkerboard with known square size

## Build and run

1. Install OpenCV, OpenVINO, nlohmann_json and the Hikvision MVS SDK.
2. Build with the script: `chmod +x build.sh`, then `./build.sh`. The executable goes into `build`.
3. Or build by hand: `mkdir -p build && cd build`, `cmake .. -DCMAKE_BUILD_TYPE=Release -DHIK_SDK_PATH=/opt/MVS`, `make -j$(nproc)`.
4. In `configs/gkd_calibrate_configs.yaml`, set `boardSize_h` and `boardSize_w` (inner corner counts), `squareSize` (mm) and `calib_yaml_path` (output file).
5. In the same file, set `img_count` (images to use), `sample_period` (sampling interval in frames), `cam_gain`, `cam_exptime` and `framerate`.
6. Connect the camera and start the tool with `sudo ./run.sh`. Make the script executable first if needed.
7. Show the checkerboard to the camera from different angles. Images are captured and corners detected automatically.
8. Once enough images are collected, the tool computes the result and saves it to the YAML file set in `calib_yaml_path`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/GKD-RM-Lab/GKD_Calibration/blob/main/README.md) | Dependencies, build steps, parameter list and troubleshooting, in Chinese |
| `configs/gkd_calibrate_configs.yaml` | Board size, image count, camera settings and output path |
| `calibration/calibrate_gkd.*` | Main calibration code |
| `calibration/cali_HIKdriver.*` | Hikvision camera driver |
| `calibration/calibrate_parameter_gkd.*` | Calibration parameters |
| [`CMakeLists.txt`](https://github.com/GKD-RM-Lab/GKD_Calibration/blob/main/CMakeLists.txt) | Build configuration; check the library paths here if the build fails |
| [`build.sh`](https://github.com/GKD-RM-Lab/GKD_Calibration/blob/main/build.sh) | Build script |
| [`run.sh`](https://github.com/GKD-RM-Lab/GKD_Calibration/blob/main/run.sh) | Start script, run with sudo |

## Good to know

- Board dimensions are counted in inner corners, not squares. A board with 9 x 7 squares has 8 x 6 inner corners.
- The output YAML holds the camera matrix, the distortion coefficients, and a rotation and translation vector for each calibration image.
- It covers camera intrinsics only. The README describes no calibration between camera and gimbal.
- The README says to run the tool with a `--calibration` argument but does not say whether `run.sh` passes it. Check the script before starting.
- OpenVINO is listed as a dependency, but the README does not say what it is used for.
- Only Hikvision cameras are mentioned. Another brand would need a replacement for the driver in `calibration/cali_HIKdriver.*`.
- README troubleshooting: if the camera is not found, check its connection and the MVS SDK install. If the board is not detected, improve the lighting and keep the pattern clearly visible. For build errors, check the dependencies and the paths in `CMakeLists.txt`.
- Not stated: operating system version, tested camera models, library versions other than CMake, recommended image count, and achieved reprojection error.
- No license is stated. The repository was created 2025-09-12 and last changed 2025-09-19.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
