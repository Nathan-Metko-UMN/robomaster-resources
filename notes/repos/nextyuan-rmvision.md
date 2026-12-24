# RMvision: beginner OpenCV armor plate and digit detector for Windows (C++)

<!-- source: https://github.com/NextYuan/RMvision -->
<!-- section: vision/armor-detection -->
<!-- about: Beginner C++ and OpenCV 4 armor plate detector for Windows with SVM digits, KLT optical-flow tracking, PnP distance and three test videos. -->

Finds light bars and armor plates in video, reads the plate digit with an SVM and estimates distance with PnP. It is a one-person learning project, built in a little over a week by a student applying to a school RoboMaster team. It is a vision demo on test videos, not a full auto-aim system.

[Repository](https://github.com/NextYuan/RMvision) · C++ · license: not stated · last change 2026-01-29

## What you need

- Windows
- Visual Studio compiler (version not stated)
- OpenCV 4.x, through vcpkg or a manual install
- CMake (version not stated in the README)

## Build and run

1. Install OpenCV 4.x. The README covers both a vcpkg install and a separate install.
2. Create the build folder: `mkdir build`, then `cd build`.
3. With vcpkg: `cmake -DCMAKE_TOOLCHAIN_FILE=[your vcpkg path]/scripts/buildsystems/vcpkg.cmake ..`
4. Without vcpkg: set the OpenCV path in the CMake configuration, then run `cmake ..`
5. Compile: `cmake --build .`
6. Go to `build/Debug` and open `Detection.exe`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/NextYuan/RMvision/blob/main/README.md) | Chinese explanation of each detection stage, with build steps |
| `include/config_manager.h` | Global adjustable parameters; start here for tuning |
| `src/main.cpp` | Main source file |
| `src/lightbar_detector.cpp` | Light bar detection |
| `src/armor_matcher.cpp` | Armor plate detection from light bars |
| `src/num_recognizer.cpp` | Digit recognition on armor plates |
| `src/perspective.cpp` | PnP pose estimation |
| `General/svm.xml` | SVM parameters for digit recognition |
| `General/camera_info.yaml` | Camera parameters used by PnP |
| [`Video/`](https://github.com/NextYuan/RMvision/tree/main/Video) | Three match test videos, test01.mp4 to test03.mp4 |
| [`imgs/`](https://github.com/NextYuan/RMvision/tree/main/imgs) | Result pictures for light bars, plates, digits, KLT tracking and PnP |
| [`CMakeLists.txt`](https://github.com/NextYuan/RMvision/blob/main/CMakeLists.txt) | CMake build file |

## Good to know

- Light bars: the image is converted to HSV. Hue selects red or blue, and saturation and value thresholds reject white light, reflections and dark areas. Smoothing, dilation, contour search and bounding rectangles follow.
- Plates: light bars are paired by near-parallel angle, similar length, similar center height and aspect ratio. Aspect ratio also separates large from small plates. If two plates share a light bar, only the better match is kept.
- Tracking: KLT optical flow follows plate corners from the previous frame, so a plate can be held when its light bars are blurred. Tracked plates reuse the earlier digit. Plates with a bad aspect ratio or skewed corners are dropped.
- PnP: OpenCV solvePnP uses the four plate corners. Only the distance from camera to plate is drawn on screen, although the README also explains how to get bearing and Euler angles.
- Known limits: the author says the small SVM, chosen to keep video smooth, is not very accurate, and that plate detection is unreliable in cluttered scenes.
- The README gives no frame rate, accuracy or distance error for this version. Its claims rest on the three included videos.
- The README does not describe live camera input, motion prediction, trajectory compensation, or communication with a gimbal or embedded controller.
- For another camera, replace the values in `General/camera_info.yaml` with your own calibration, or the PnP distance will be wrong. Color thresholds will probably need retuning too.
- No license is stated, so reuse terms are unclear; ask the author before copying code. The repository was created 2026-01-24 and last changed 2026-01-29.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
