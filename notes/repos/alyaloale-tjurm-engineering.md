# TJURM-Engineering: engineer robot ore exchange vision, TJURM (Tianjin University), 2025

<!-- source: https://github.com/Alyaloale/TJURM-Engineering -->
<!-- section: vision/engineer-vision -->
<!-- about: C++ vision code from TJURM (Tianjin University) that locates the ore exchange station for a 2025 engineer robot using corner points, V marks, PnP and RealSense depth checks. -->

C++ vision program for the engineer robot by TJURM of Tianjin University. It finds the 4 or 12 corner points and the side V marks of the ore exchange station, then computes its 3D pose. The README lists features and build steps but gives no accuracy or speed results.

[Repository](https://github.com/Alyaloale/TJURM-Engineering) · C++ · Peiyang Robot (Tianjin University) · 2025 · license: not stated · last change 2025-07-04

## What you need

- Intel RealSense depth camera, RealSense SDK 2.0+
- Optional Daheng industrial camera for the two-camera mode
- NVIDIA GPU with CUDA 11.0+
- TensorRT (version not stated)
- Ubuntu 18.04 or 20.04
- CMake 3.12+ and GCC 7.0+
- OpenCV 4.5.4
- OpenRM (RoboMaster vision library)
- Eigen3, Ceres, nlohmann/json

## Build and run

1. Install the listed libraries first. The README names them but gives no install steps.
2. Clone the repository and enter it: `git clone https://github.com/Alyaloale/TJURM-Engineering` then `cd TJURM-Engineering`.
3. Put your camera matrix, distortion coefficients and resolution in `config/CamLens.json`.
4. Set world coordinates of the key points, camera parameters, image thresholds and debug options in `config/param.json`.
5. Create the build folder and configure: `mkdir -p build && cd build && cmake ..`. The repository already contains a `build/` folder, so clear old CMake cache files if configuring fails.
6. Compile with `make -j4`.
7. Start the program from the build folder with `./TJURM-Engineering`.
8. For tuning, use the debug flags `show_image_flag`, `show_binary_image_flag`, `show_contour_flag`, `show_triangle_flag` and `show_depth`.

## Where things are

| Path | What is there |
|---|---|
| `src/main.cpp` | Program entry point |
| `src/mining_tank/` | Core detection of the ore exchange station |
| `src/locate/` | Pose and positioning algorithms |
| `src/aruco/` | ArUco marker detection, used to locate the robot arm |
| `src/cuda/` | CUDA acceleration code |
| `src/data_manager/` | Data handling and parameter control |
| `config/param.json` | Key point coordinates, camera settings, thresholds and debug options |
| `config/CamLens.json` | Camera matrix, distortion coefficients and resolution |
| [`include/`](https://github.com/Alyaloale/TJURM-Engineering/tree/master/include) | Header files |
| [`libs/`](https://github.com/Alyaloale/TJURM-Engineering/tree/master/libs) | Third-party libraries |
| [`CMakeLists.txt`](https://github.com/Alyaloale/TJURM-Engineering/blob/master/CMakeLists.txt) | Build configuration |
| PDF in the top folder | RM2023 engineer vision release by South China University of Technology; file name is in Chinese |

## Good to know

- Four-corner detection uses classical image processing: color channel split, thresholding, contour filtering by area and aspect ratio, polygon fitting, then clockwise sorting. The README does not explain the 12-point method.
- V marks are found by contour shape. The code determines which way the V opens, then uses depth data to compute its 3D position.
- Pose comes from OpenCV `solvePnP`. Depth data then checks the result through flatness, angles and lengths of the detected shape.
- There are two positioning modes: RealSense alone, or a Daheng industrial camera combined with the RealSense.
- TensorRT is a listed dependency, but the README does not say which neural network uses it or where a model file is.
- The README gives no measured accuracy, frame rate, detection range or tested computer model. It also does not describe how the pose is sent to the embedded controller or used by the arm.
- Key point coordinates, thresholds and camera calibration are set in the config files. Expect to change them for your own camera, lighting and season.
- `run.sh`, `cali.py`, `baseconfig`, `test` and `test.cpp` are in the top folder, but the README does not explain them.
- No license is stated, so ask the authors before reusing the code. The last change was on 2025-07-04.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
