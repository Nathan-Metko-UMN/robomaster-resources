# rune_traditional_detector: classical power rune detector, WYU-IMCA, 2025

<!-- source: https://github.com/WYU-IMCA/rune_traditional_detector -->
<!-- section: vision/energy-rune -->
<!-- about: C++/OpenCV power rune detection and aim prediction from WYU-IMCA, based on Harbin Institute of Technology code with modified armor plate detection. -->

C++ program that finds the power rune with classical vision and predicts the gimbal pitch and yaw needed to hit it. For infantry or sentry. WYU-IMCA modified the armor plate detection step of the Harbin Institute of Technology code. It runs on video files; camera and serial code are not included.

[Repository](https://github.com/WYU-IMCA/rune_traditional_detector) · C++ · 2025 · license: MIT · last change 2025-05-14

## What you need

- Ubuntu 20.04 (the README's default; other systems are left to the reader)
- OpenCV 4.6.0, built from source (other versions allowed)
- ceres-solver, built from source
- Eigen3, glog, gflags, gtest, ATLAS
- SuiteSparse (optional)
- CMake and a C++ compiler
- Low-exposure video of the power rune
- Intel NUC 10 was the original author's test computer

## Build and run

1. Install the OpenCV packages listed in README section 3.1, then build OpenCV 4.6.0 with `cmake -D CMAKE_BUILD_TYPE=RELEASE -D CMAKE_INSTALL_PREFIX=/usr/local -D WITH_TBB=ON -D WITH_V4L=ON ..`, `make -j$(nproc)`, `sudo make install`.
2. Install the ceres-solver dependencies: `sudo apt-get install cmake libgoogle-glog-dev libgflags-dev libgtest-dev libatlas-base-dev libeigen3-dev libsuitesparse-dev`.
3. Run `git clone https://ceres-solver.googlesource.com/ceres-solver`, then in a `build` folder run `cmake ..`, `make -j$(nproc)`, `sudo make install`.
4. Clone this repository: `git clone https://github.com/WYU-IMCA/rune_traditional_detector`. The README's own clone command fetches the original project, `zmsbruce/rm_power_rune`, instead.
5. Set the parameters in `config.yaml` to match your video.
6. In the repository folder run `mkdir build && cd build`, `cmake ..`, `make -j$(nproc)`.
7. From `build`, start it with `../bin/power_rune` (name taken from the original README). Keep the working directory in `bin` or a folder at the same level, because file paths are relative.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/WYU-IMCA/rune_traditional_detector/blob/main/README.md) | Mostly the original project's text: purpose, results, install steps |
| [`main.cpp`](https://github.com/WYU-IMCA/rune_traditional_detector/blob/main/main.cpp) | Example program; per the README it reads example.mp4 at 30 fps with roll, pitch and yaw set to 0 |
| [`config.yaml`](https://github.com/WYU-IMCA/rune_traditional_detector/blob/main/config.yaml) | Parameters that must match your video |
| [`src/`](https://github.com/WYU-IMCA/rune_traditional_detector/tree/main/src) | Source folder |
| [`include/`](https://github.com/WYU-IMCA/rune_traditional_detector/tree/main/include) | Header folder |
| [`CMakeLists.txt`](https://github.com/WYU-IMCA/rune_traditional_detector/blob/main/CMakeLists.txt) | Build file |
| [`example.mp4`](https://github.com/WYU-IMCA/rune_traditional_detector/blob/main/example.mp4) | Sample video named in the README |
| [`Video_20250513124845562.avi`](https://github.com/WYU-IMCA/rune_traditional_detector/blob/main/Video_20250513124845562.avi) | One of three extra .avi videos with 2025-05-13 in the name; not described in the README |
| [`LICENSE`](https://github.com/WYU-IMCA/rune_traditional_detector/blob/main/LICENSE) | MIT license |

## Good to know

- Inputs are the current time, an image, and roll, pitch and yaw. Outputs are pitch and yaw; roll is assumed fixed.
- To use it on a robot you must add the camera driver, serial communication and real gimbal angles. The example sets all angles to 0.
- Detection fails if the image is too bright or the parameters in `config.yaml` are wrong.
- The README says only that armor plate detection was changed. It does not explain what changed or why, and gives no test results for the change.
- Original author's speed claim: 4 ms average per 1280x1024 frame on an Intel NUC 10, with close to 100% detection.
- Original author's prediction error for the large power rune: 0.20 rad maximum, 0.06 rad average.
- The original README reports a best score of 44 rings at 208 fps and calls it a 2023 University Championship record. This is not a result of the modified version.
- The README describes the base code as a 2023 project, while the heading added by WYU-IMCA calls it Harbin's 2024 release. Check it against the current power rune rules.
- MIT license. The original is `zmsbruce/rm_power_rune`; compare the two to see the changes. The README also links a method article at https://bbs.robomaster.com/article/371982.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
