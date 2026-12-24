# AutoAim by Makue672: basic OpenCV armor plate detector in C++ (2026, team not stated)

<!-- source: https://github.com/Makue672/AutoAim -->
<!-- section: vision/armor-detection -->
<!-- about: Small C++17 and OpenCV armor plate detector with SVM number reading and PnP distance; no tracking or prediction described, and plate mismatches remain. -->

A starter auto-aim vision program that finds armor plates in a camera or video feed, reads the plate number with an SVM, and computes the plate's 3D distance with PnP. Written by GitHub user Makue672; no team or robot type is named. It is a base framework, not a complete aiming system.

[Repository](https://github.com/Makue672/AutoAim) · C++ · 2026 · license: not stated · last change 2026-02-03

## What you need

- OpenCV 3.4.x or 4.x (suggested), including the `opencv_ml` module
- CMake 3.10 or newer
- Compiler with C++17 support; Visual Studio on Windows is mentioned
- A camera or a video file as input
- Camera intrinsics file `camera_info.yaml`, required for PnP

## Build and run

1. Supply a `camera_info.yaml` with your camera's intrinsics. The README expects it in the project root, but it is not in the top-level file list.
2. Check that the absolute paths to `camera_info.yaml` and `svm_model.xml` are correct for your computer.
3. In `src/main.cpp`, set the video source (camera index or video file path) and the enemy color (red or blue) at the commented place.
4. Build: `mkdir build`, `cd build`, `cmake ..`, then `cmake --build .`. On Windows you can instead open the generated `.sln` in Visual Studio.
5. Run the executable and move the `Threshold` slider until the light bars are complete with little noise. To debug with the binary image window, first edit the channel subtraction code in `main.cpp`.
6. To collect training images, focus the main window and press `1` to `5`. The current number crop is saved to `data/` with the label and a timestamp in the file name.
7. Press `Esc` to quit.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Makue672/AutoAim/blob/master/README.md) | Features, build steps, key controls and pipeline, in Chinese with some English headings |
| `src/main.cpp` | Main program: video source, enemy color, debug windows and drawing |
| `src/light_bar_detector.cpp` | Light bar detection with convex hulls and shape filters |
| `src/armor_matcher.cpp` | Scores light bar pairs and decides large or small plate |
| `src/number_recognizer.cpp` | SVM number inference |
| `include/pose_solver.h` | PnP pose solver class |
| `include/camera_param.h` | Reads the camera parameters |
| `include/armor_def.h` | Basic types: Armor, LightBar, EnemyColor |
| [`svm_model.xml`](https://github.com/Makue672/AutoAim/blob/master/svm_model.xml) | Trained SVM model for the number classifier |
| [`CMakeLists.txt`](https://github.com/Makue672/AutoAim/blob/master/CMakeLists.txt) | CMake build script |

## Good to know

- Known problem: the author says light bars from different plates are still paired wrongly, and leaves the fix for later.
- Detection subtracts the red and blue channels to reject white light, applies a low threshold, dilates vertically to join broken edges, then filters by area, aspect ratio and angle to drop floor reflections.
- Every light bar pair is scored on angle, length and height difference. Pairs are sorted by score and accepted greedily; the width-to-height ratio then separates large from small plates.
- The SVM covers only the numbers 1, 2, 3, 4 and 7. The capture keys are `1` to `5`, so there is no described key for saving samples of 7.
- The README describes no target tracking, motion prediction, trajectory compensation, or serial link to a gimbal. You would have to add these to aim a robot.
- The README mentions a separate SVM training tool but gives no file name or usage steps, and its project tree does not show one.
- No accuracy, frame rate or range results are given, and no camera model or test computer is named.
- No license is stated, so ask the author before reusing the code. The repository was created 2026-01-30 and last changed 2026-02-03.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
