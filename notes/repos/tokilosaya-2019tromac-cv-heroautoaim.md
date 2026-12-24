# TRoMaC hero auto-aim with camera and IMU time sync (Taiyuan Univ. of Technology, 2019)

<!-- source: https://github.com/tokilosaya/2019TRoMaC-CV-HeroAutoAim -->
<!-- section: vision/auto-aim -->
<!-- about: C++ auto-aim for a 2019 hero with 42 mm and 17 mm barrels on one gimbal, with camera and controller clock sync, Kalman prediction and a documented serial protocol. -->

C++ auto-aim for a hero robot whose 42 mm and 17 mm barrels share one gimbal. An onboard computer detects armor plates, fuses them with gimbal angles on a shared clock, predicts motion and sends aim and fire commands. It was used in 2019 matches with inconsistent results. Embedded control code is not listed.

[Repository](https://github.com/tokilosaya/2019TRoMaC-CV-HeroAutoAim) · Makefile · TRoMaC (Taiyuan University of Technology) · 2019 · license: GPL-3.0 · last change 2021-06-18

## What you need

- Intel NUC8I5BEK mini PC
- Do3think U3VT132-H USB 3.0 industrial camera (up to 442 FPS at 648x480, 1880 yuan)
- USB to TTL serial module; CH341 was more stable than CH340 in their tests
- Main controller that sends IMU yaw, pitch encoder value, barrel heat, system time and expected 17 mm muzzle speed
- Ubuntu 16.04.5
- CMake 3 and GCC 5
- OpenCV 3.4.3
- Eigen3
- KDevelop (optional IDE)

## Build and run

1. In `main/ThreadControl.cpp`, change the three file paths: camera calibration, small armor SVM classifier and large armor SVM classifier.
2. To skip number recognition, comment out `#define USE_ID` in `detector/ArmorDetector.h`.
3. The camera class uses OpenCV `VideoCapture`. For an industrial camera SDK, rewrite its open and get-frame functions in `camera/camera.cpp`.
4. Set `tvec17` or `tvec42` in `decision/Decision.cpp` to the translation between your camera and that barrel.
5. Correct remaining barrel and trajectory offset in the compensation part of `pix2angle` in `camera/camera.cpp`.
6. Implement the serial protocol on your main controller: 23-byte frames to the computer, 16-byte frames back, each ending in an XOR check byte.
7. Build with CMake from the `build/` folder, or open the project in KDevelop. The README gives no exact commands.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/tokilosaya/2019TRoMaC-CV-HeroAutoAim/blob/master/README.md) | Chinese text on time sync, serial frame layout, setup edits and known problems |
| `main/ThreadControl.cpp` | Thread management and the three file paths to edit |
| `camera/camera.cpp` | Camera capture, undistortion and pixel-to-angle conversion |
| `camera/intrinsics.yml` | Camera calibration data; replace with your own |
| `detector/ArmorDetector.cpp` | Light bar and armor plate detection, with number classification |
| `detector/classification.xml` | Classifier file; `big_armor.xml` sits beside it |
| `fusion/CoordinatesFusion.cpp` | Converts camera-relative angles to absolute gimbal coordinates |
| `predictor/KalmanFilter.cpp` | Kalman filter written with Eigen |
| `predictor/Predictor.cpp` | Target motion prediction |
| `decision/Decision.cpp` | Firing decision and camera-to-barrel offsets |
| `uart/serial.cpp` | Serial link to the main controller |
| [`logic.jpg`](https://github.com/tokilosaya/2019TRoMaC-CV-HeroAutoAim/blob/master/logic.jpg) | Image file; by its name, probably the control logic diagram |

## Good to know

- Clock sync: the computer takes its start time from the first controller timestamp minus serial delay, then resyncs when drift exceeds 6 ms three times in a row. The team measured agreement within 2 ms over a period of time.
- Image time is corrected for capture delay: 4 to 6 ms on their camera at 804x600 with 2 ms exposure. Measure your own camera. If a frame was already waiting in the buffer, the README suggests skipping it and timing the next one.
- Sync check: fix a calibrated camera to the IMU, detect an armor plate and rotate the camera quickly. The plate's absolute coordinates should stay nearly constant.
- Reported detection time is under 6 ms for a 1284x1024 image and under 2 ms for 640x480. Detection uses brightness, color and number checks, based on DJI's RoboRTS code.
- The Kalman filter runs on absolute pitch and yaw. Prediction combines position, speed and target distance; the author says the output must be limited.
- Three modes: automatic, 17 mm only and 42 mm only. Automatic prefers the 42 mm barrel and switches to 17 mm when remaining 42 mm heat falls below 100. The operator selects the mode.
- The author says it worked in one match and not the next, and blames limited test time. Two-way serial also lost frames at high message rates.
- There is no tuning tool or parameter file, so values are changed in source code. The author calls tuning inconvenient.
- License is GPL-3.0, so check its terms before sharing code built on it. The last change was in June 2021 and the stated software versions are old.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
