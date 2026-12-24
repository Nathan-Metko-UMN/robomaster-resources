# rm-lecture3-detection: minimal C++ armor plate detector for single images (team unknown)

<!-- source: https://github.com/peilinstar/rm-lecture3-detection -->
<!-- section: vision/armor-detection -->
<!-- about: Small C++17/OpenCV 4 teaching example that finds armor plate light bars in one image, pairs them and outputs four corner pixels. -->

Teaching example for the first stage of auto-aim: it finds the light bars of an enemy armor plate in one image and computes the plate's four corner pixels. Published by GitHub user peilinstar. It covers detection only and is not tied to a robot type.

[Repository](https://github.com/peilinstar/rm-lecture3-detection) · C++ · license: README: for learning and exchange only · last change 2026-07-14

## What you need

- C++17 compiler
- OpenCV 4.x
- CMake 3.16 or newer
- Ubuntu is the example system (version not stated)

## Build and run

1. Install dependencies on Ubuntu: `sudo apt update`, then `sudo apt install build-essential cmake libopencv-dev`
2. From the repository root, build: `mkdir build && cd build`, `cmake ..`, `make -j$(nproc)`
3. From `build/`, run on the supplied image or your own: `./rm_armor_detector ../test.png`. The result is saved as `build/result.jpg`.
4. Or run the built-in demo: `./rm_armor_detector --demo`. The result is saved as `build/data/demo_result.jpg`.
5. All parameters are in `ArmorParam`. If detection is poor on a new image, tune `binary_thres` first, then `light.max_ratio` and `armor.max_center_distance`.

## Where things are

| Path | What is there |
|---|---|
| `src/ArmorDetector.cpp` | Core detection algorithm |
| `include/ArmorDetector.hpp` | Detector header |
| `src/main.cpp` | Example program |
| [`CMakeLists.txt`](https://github.com/peilinstar/rm-lecture3-detection/blob/main/CMakeLists.txt) | Build file |
| [`test.png`](https://github.com/peilinstar/rm-lecture3-detection/blob/main/test.png) | Input image used in the README run command |
| [`result.jpg`](https://github.com/peilinstar/rm-lecture3-detection/blob/main/result.jpg) | Image file at the top level, by its name a sample detection result |

## Good to know

- Light bars: fixed grayscale threshold (`binary_thres` 180), `findContours`, then `minAreaRect`. Kept if short/long side ratio is 0.1 to 0.6 and tilt from vertical is under 35 degrees.
- Color is decided by comparing mean blue and red channel values inside each contour. The default target `color` is `BLUE`, so change it to detect red plates.
- Pairing needs same color, no other bar between the two, length ratio of at least 0.7, center distance 1.5 to 5.0 times mean bar length, and center line within 30 degrees of horizontal.
- Corners are the top and bottom points of the left and right light bars, ordered top-left, top-right, bottom-right, bottom-left. They mark the light bar ends, not the outer plate edges.
- The README describes no number classification, distance or pose estimation, tracking, trajectory calculation, camera input or link to an embedded controller. You would have to add these for auto-aim.
- No accuracy, speed or test results are given. The fixed threshold assumes bright bars on a dark background, so expect to retune it for other exposure or lighting.
- The approach follows the `armor_detector` package of rm_vision/rm_auto_aim on GitLab, simplified in code and parameters. The README also cites ailuree/Board_detect_RM on GitHub.
- There is no license file. The README says only that the code is for learning and exchange, so ask the author before other use.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
