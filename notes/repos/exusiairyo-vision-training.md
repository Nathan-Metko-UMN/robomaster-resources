# vision_training: OpenCV C++ training exercise with power rune tracking (team not known)

<!-- source: https://github.com/exusiairyo/vision_training -->
<!-- section: vision/energy-rune -->
<!-- about: C++ training exercise covering OpenCV basics, a sine speed fit on synthetic video, and power rune tracking on two recorded videos (92.3% and 81.8% of frames detected). -->

A trainee's solution to a second vision training assignment, in C++17. Three programs cover basic image processing, fitting a sine speed model to a synthetic video, and detecting and tracking power rune targets in two recorded videos. It works on files only and is not robot code.

[Repository](https://github.com/exusiairyo/vision_training) · C++ · license: not stated · last change 2026-09-25

## What you need

- C++17 compiler (g++ or clang++)
- CMake 3.16 or newer
- OpenCV 4.x
- Eigen 3
- Ceres Solver
- Install commands are given for Ubuntu 22.04

## Build and run

1. Install dependencies: `sudo apt install build-essential cmake libopencv-dev libeigen3-dev libceres-dev`
2. Check that `resources/` holds `test_image.jpg`, `task_2.mp4`, `task_3.mp4` and `task_4.mp4`. The README has a `wget` command for the image; the videos were handed out with the assignment.
3. Build from the project root: `cmake -S . -B build`, then `cmake --build build -j4`
4. Stay in the project root, because input paths are relative. Run image processing: `./build/task1_image`
5. Run the curve fit: `./build/task2_fit`
6. Run small power rune tracking: `./build/task3_windmill resources/task_3.mp4`
7. Run large power rune tracking: `./build/task3_windmill resources/task_4.mp4`
8. Open the output in `result/`. Tracking videos go to `result/task3_windmill/<video name>/`.

## Where things are

| Path | What is there |
|---|---|
| `src/task3_windmill/main.cpp` | Power rune detection and tracking, the part closest to robot use |
| `src/task2_fit/main.cpp` | Cyan target detection and fit of the angular speed model |
| `src/task1_image/main.cpp` | Color spaces, filters, red mask, morphology, contours, drawing, rotation, crop |
| `src/common/` | Shared utility source code |
| [`include/`](https://github.com/exusiairyo/vision_training/tree/main/include) | Shared headers |
| [`config/`](https://github.com/exusiairyo/vision_training/tree/main/config) | Configuration files; contents not described |
| [`resources/`](https://github.com/exusiairyo/vision_training/tree/main/resources) | Input image and videos |
| `result/task2_fit_result.md` | Write-up of the curve fit results |
| `result/task3_tracking_result.md` | Detailed tracking method and failure analysis |
| [`result/`](https://github.com/exusiairyo/vision_training/tree/main/result) | Output images, plots and overlay videos |
| [`CMakeLists.txt`](https://github.com/exusiairyo/vision_training/blob/main/CMakeLists.txt) | Single build file for all three programs |

## Good to know

- Rune detection: two orange-red HSV ranges, morphological closing, then HoughCircles candidates checked by mask coverage. The center R mark is found as a small square contour with a hole.
- Tracking: greedy nearest neighbor that serves the selected target first, with velocity prediction and a gate that widens as frames are lost. A track needs 3 frames to confirm; reselection is allowed after 12 lost frames.
- While a target is lost, the tracker holds its last observed position instead of extrapolating at constant velocity.
- Small rune video (1440x1080, 30 FPS, 796 frames): detected in 735 frames (92.3%), with 1 reselection.
- Large rune video (1440x1080, 30 FPS, 1800 frames): detected in 1473 frames (81.8%), with 2 reselections. Of the 327 lost frames, 101 had no lit target in view.
- The fit estimates A, b, Ω and φ in ω(t) = b + A·sin(Ω·t + φ). It uses a known center (480, 360) and radius of 220 px, so another video needs new values. The README does not give the fitted numbers.
- Image task: red flowers touch in the mask and the 500 px² area threshold is too small, so some boxes are huge. Results are for a 6000x4000 image, but the `wget` link names a 1280 version, so your numbers may differ.
- The README describes no live camera input, pose estimation, aim prediction, gimbal communication or processing speed. Expect to add or verify these before any robot use.
- No license is stated. The team is not named, and the README and result write-ups are part of a training assignment.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
