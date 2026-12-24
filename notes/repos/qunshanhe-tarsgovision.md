# TarsGoVision: armor plate detection for Windows and Linux, TARS-GO (Jilin Univ.), 2020

<!-- source: https://github.com/QunShanHe/TarsGoVision -->
<!-- section: vision/armor-detection -->
<!-- about: Armor plate detection, number recognition and angle solving in C++ with OpenCV for a Daheng camera on Windows or Linux, by TARS-GO (Jilin University), 2020 season. -->

C++ vision code for infantry robots that finds armor plates, reads their numbers and computes yaw, pitch and distance from a Daheng camera. It is TARS-GO's cross-platform version of three JLURoboVision modules: camera driver, armor detection and angle solving. C++11 threads replace pthread, so it also runs on Windows.

[Repository](https://github.com/QunShanHe/TarsGoVision) · C · TARS Go (Jilin University) · 2020 · license: Apache-2.0 · last change 2026-01-25

## What you need

- Computer: Jetson Nano (B01) or Intel NUC
- Camera: Daheng MER-050-560U3C, 640x480, auto exposure 3000 to 5000 us
- Lens: M0814-MP2, 8 mm focal length, aperture 4
- System: Ubuntu 18.04 or Windows 10
- IDE: Qt Creator 4.5.2 (Ubuntu) or Visual Studio 2019 (Windows)
- OpenCV 3.4.10
- Daheng Galaxy SDK (camera driver)

## Build and run

1. Windows 10: open `TarsGoVision.sln` in Visual Studio, set up the project property sheet and link the OpenCV dynamic libraries.
2. Ubuntu 18: open `TarsGoVision-qt.pro` in Qt Creator and edit it to link the `.so` files from your OpenCV build.
3. In `Main/ArmorDetecting.cpp`, replace `YOUR_PATH_TO` with your absolute path for `General/123svm.xml` (number model) and `General/camera_params.xml` (camera parameters).
4. In `Main/ImageUpdating.cpp`, put your camera serial number in `gxCam.openDeviceBySN(...)`, or switch to the commented `openDeviceByIndex` line.
5. In the same file, set ROI, exposure, gain and white balance. The example uses `setRoiParam(640, 480, 80, 120)` and `setExposureParam(2000, false, 1000, 3000)`.
6. In `Main/ArmorDetecting.cpp`, choose debug output with the 0/1 flags of `detector.showDebugInfo(...)` (images, light bars, armor, scores) and `angleSolver.showDebugInfo(...)` (result, P4P, PinHole, compensation).

## Where things are

| Path | What is there |
|---|---|
| `TarsGoVision/Main/main.cpp` | Program entry point |
| `TarsGoVision/Main/ArmorDetecting.cpp` | Detection thread: model paths and debug flags |
| `TarsGoVision/Main/ImageUpdating.cpp` | Image capture thread: camera selection, ROI, exposure, gain, white balance |
| `TarsGoVision/Armor/findLights.cpp` | Light bar detection functions |
| `TarsGoVision/Armor/matchArmors.cpp` | Pairing of light bars into armor plates |
| `TarsGoVision/Armor/ArmorNumClassifier.cpp` | SVM number recognition |
| `TarsGoVision/Armor/ArmorDetector.cpp` | Armor detector class |
| `TarsGoVision/AngleSolver/AngleSolver.cpp` | Yaw, pitch and distance calculation |
| `TarsGoVision/General/` | SVM model `123svm.xml`, `camera_params.xml` and the shared header |
| `TarsGoVision/GxCamera/` | Daheng camera wrapper class and SDK headers |
| [`TarsGoVision.sln`](https://github.com/QunShanHe/TarsGoVision/blob/main/TarsGoVision.sln) | Visual Studio solution |
| [`TarsGoVision-qt.pro`](https://github.com/QunShanHe/TarsGoVision/blob/main/TarsGoVision-qt.pro) | Qt Creator project |

## Good to know

- Detection is classical OpenCV: subtract the red and blue channels at low exposure, threshold, dilate 3x3, fit ellipses to contours, then pair light bars by angle, misalignment, length and X/Y offset.
- Team-reported results: 98% armor detection at 1 to 7 m, 98% number accuracy, peak 340 FPS at 640x480 and 1400 FPS at 320x240. The README does not describe the test conditions.
- ROI tracking reached about 420 FPS but was left out: the mechanical and control delay already hid the gain, and a cropped view can miss targets elsewhere in the frame.
- Angle solving switches by distance between P4P and a pinhole model, with camera-to-muzzle Y offset and gravity compensation. Reported distance error is within 10% on a calibration board.
- Target choice is a score from plate area, distance to the previous target in the image, and whether the number matches the one set by the operator.
- There is no motion prediction. Kalman filtering and program autostart are listed only as future work.
- The README summary mentions power rune detection and serial output to the embedded controller, but its file tree shows no module for either. Expect to add the link to your gimbal yourself.
- For another robot, supply your own camera parameters and check the camera-to-muzzle offset, exposure and color threshold. The README gives no calibration steps and no SVM training steps.
- Apache-2.0 license. The README links separate demos for armor detection and angle solving in the JLUVision_Demos repository on Gitee; the armor demo runs on Linux and Windows.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
