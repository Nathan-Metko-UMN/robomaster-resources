# RM_four: power rune detection and sine speed fitting exercise (team not known, 2024)

<!-- source: https://github.com/Huyudan/RM_four -->
<!-- section: vision/energy-rune -->
<!-- about: Training exercise in C++ that finds the target blade and center R on a simulated power rune with OpenCV and fits its sine speed with Ceres. -->

A worked solution to a vision training task: find the target blade and center R on a simulated, noisy power rune, then fit its sine rotation speed. By GitHub user Huyudan; team not stated. It is an exercise on generated images, not robot-ready auto-aim code.

[Repository](https://github.com/Huyudan/RM_four) · Makefile · 2024 · license: not stated · last change 2023-12-06

## What you need

- C++ with CMake (a `CMakeLists.txt` is present)
- OpenCV (version not stated)
- Ceres Solver (version not stated)

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/Huyudan/RM_four/blob/master/readme.md) | Task statement, five-step method and a short result statement, in Chinese |
| [`main.cpp`](https://github.com/Huyudan/RM_four/blob/master/main.cpp) | Main program; the task asks for the solution code in its marked code area |
| [`src/`](https://github.com/Huyudan/RM_four/tree/master/src) | Source folder; contents not listed |
| [`include/`](https://github.com/Huyudan/RM_four/tree/master/include) | Header folder; contents not listed |
| [`image/`](https://github.com/Huyudan/RM_four/tree/master/image) | Image folder; contents not listed |
| [`CMakeLists.txt`](https://github.com/Huyudan/RM_four/blob/master/CMakeLists.txt) | CMake build file |
| [`build/`](https://github.com/Huyudan/RM_four/tree/master/build) | Committed build folder |

## Good to know

- Detection: each frame is thresholded so red areas become white and black stays black, then OpenCV connected-region detection finds the five blades and the center R.
- The target blade is chosen by white pixel count: about 3500 pixels, against about 4000 for each of the other four blades. R has fewer still; no figure is given.
- These pixel counts fit the simulated image only. A real camera, another distance or another resolution would need new thresholds or a scale-independent test.
- Speed model: v = A * sin(w*t + alpha) + b, with noise added by the simulator. The angle comes from the line between the centroids of the blade and R, and Ceres fits the parameters.
- The README says the target and R are located accurately, and that a fit from 300 data points comes fairly close to the values set in the source. It gives no error figures.
- The task has three levels: detect the target, fit with known parameter ranges (read from the source), or fit without looking in the source. The README does not say which level this solution meets.
- The task also asks for a circle drawn midway between the target rectangle and R, and for the time per detection loop. The README reports no timing result.
- The README gives no build or run steps and no library versions. Because `build/` is committed, an old CMake cache may need to be cleared before building.
- No license is stated. The repository was created and last changed on 2023-12-06.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
