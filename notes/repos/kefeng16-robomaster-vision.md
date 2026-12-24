# robomaster_vision (kefeng16): classical OpenCV armor plate detection and auto-aim, 2018

<!-- source: https://github.com/kefeng16/robomaster_vision -->
<!-- section: vision/armor-detection -->
<!-- about: 2018 C++ and OpenCV 3.4.1 armor plate detector using color thresholds, light bar pairing and scoring, with yaw and pitch sent to an STM32 over serial. -->

C++ auto-aim program that finds armor plates in camera images with classical OpenCV, solves yaw and pitch, and sends the angles to an STM32 that drives the gimbal. The README discusses infantry armor plates. Team is not stated. It is a small 2018 codebase with an open TODO list.

[Repository](https://github.com/kefeng16/robomaster_vision) · C++ · license: MIT · last change 2018-11-06

## What you need

- Ubuntu 18.04
- OpenCV 3.4.1
- CMake
- gcc/g++
- Camera with adjustable exposure (model not stated)
- STM32 embedded controller on a serial link (board not stated)

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/kefeng16/robomaster_vision/blob/master/readme.md) | Chinese explanation of the full detection pipeline, with links to two result screenshots |
| [`main.cpp`](https://github.com/kefeng16/robomaster_vision/blob/master/main.cpp) | Program entry point, judging by the name |
| [`imgprdo.cpp`](https://github.com/kefeng16/robomaster_vision/blob/master/imgprdo.cpp) | Probably the image processing: light bar extraction, pairing and scoring (inferred from the name) |
| [`imgprdo.hpp`](https://github.com/kefeng16/robomaster_vision/blob/master/imgprdo.hpp) | Header for imgprdo.cpp |
| [`angslu.cpp`](https://github.com/kefeng16/robomaster_vision/blob/master/angslu.cpp) | Probably the yaw and pitch angle solver (inferred from the name) |
| [`angslu.hpp`](https://github.com/kefeng16/robomaster_vision/blob/master/angslu.hpp) | Header for angslu.cpp |
| [`serial.cpp`](https://github.com/kefeng16/robomaster_vision/blob/master/serial.cpp) | Serial link, used to send angles to the STM32 |
| [`serial.h`](https://github.com/kefeng16/robomaster_vision/blob/master/serial.h) | Header for serial.cpp |
| [`config/`](https://github.com/kefeng16/robomaster_vision/tree/master/config) | Configuration folder; contents are not described |
| [`CMakeLists.txt`](https://github.com/kefeng16/robomaster_vision/blob/master/CMakeLists.txt) | CMake build definition |

## Good to know

- The README gives no build or run commands, camera setup, serial protocol or calibration steps. A `CMakeLists.txt` is present, so expect a CMake build, but read it and `main.cpp` first.
- Light bar extraction: use low exposure, threshold the green and enemy-color channels separately, apply opening then closing, AND the two masks, apply a Gaussian blur, then call `findContours()`.
- Contour filter: PCA gives each contour's angle to the horizontal. Only 60 to 120 degrees is kept, and contours with fewer than 15 points are dropped.
- Light bars are paired by angle difference, center height difference, size range, similar width and height, and how close the pair's aspect ratio is to a real armor plate. The README gives no values for these limits.
- Each pair is scored and the best one becomes the target. Angle difference and center offset weigh most; shape similarity, tilt of the line between centers and deviation from vertical also count.
- Tracking only searches near the previous detection. The README does not describe motion prediction or trajectory compensation.
- Angle solving uses an existing official open-source program through `AngleSolverFactory` and `getAngle()`. The author warns that gimbal control needs filtering of the angles.
- The author's TODO list: machine learning detection, a stronger tracker such as KCF, better angle accuracy, and better detection of plates seen from the side. No frame rate, range or accuracy figures are given.
- MIT license. The repository was created and last changed on 2018-11-06, so expect to retune thresholds and possibly port it from OpenCV 3.4.1.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
