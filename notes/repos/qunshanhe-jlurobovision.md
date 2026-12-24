# JLURoboVision: infantry auto-aim and power rune vision, TARS-GO (Jilin University), 2020

<!-- source: https://github.com/QunShanHe/JLURoboVision -->
<!-- section: vision/auto-aim -->
<!-- about: 2020 infantry vision code from Jilin University: OpenCV armor plate and power rune detection, SVM number reading, angle solving, Daheng camera driver and serial/CAN link. -->

Vision software for the 2020 infantry robot of team TARS-GO, Jilin University. It finds armor plates and reads their numbers, finds the power rune target, solves gimbal yaw, pitch and distance, and sends them to the embedded controller. It predicts the aim point for the power rune, but not for moving armor plates.

[Repository](https://github.com/QunShanHe/JLURoboVision) · C · TARS Go (Jilin University) · 2020 · license: MIT · last change 2020-09-30

## What you need

- Computer: DJI Manifold 2-G (TX2)
- Camera: Daheng MER-050, 640x480, exposure setting 3000 to 5000
- Lens: M0814-MP2, 8 mm focal length, aperture 4
- Ubuntu 16.04 or 18.04
- Qt Creator 4.5.2
- OpenCV 3.4.0
- Daheng Galaxy SDK (camera driver)
- Embedded controller that speaks the team's 16-byte serial/CAN protocol

## Build and run

1. Install Qt and Qt Creator, OpenCV 3.4.0, and the Daheng Galaxy camera driver.
2. Open `JLURoboVision.pro` in Qt Creator, or run `make` in the repository root.
3. Check and correct the paths to `camera_params.xml` and `123svm.xml`; both files are listed under `General/`.
4. Build and run. The program entry point is `Main/main.cpp`.
5. For debugging, set the 0/1 flags in `detector.showDebugInfo(...)` (images, light bars, armor plates, scores) and `angleSolver.showDebugInfo(...)` (results, P4P, pinhole, compensation).

## Where things are

| Path | What is there |
|---|---|
| [`Main/`](https://github.com/QunShanHe/JLURoboVision/tree/master/Main) | `main.cpp` entry point, plus the image update thread and the armor detection thread |
| [`Armor/`](https://github.com/QunShanHe/JLURoboVision/tree/master/Armor) | Light bar detection, armor plate matching, SVM number classifier and target selection |
| [`AngleSolver/`](https://github.com/QunShanHe/JLURoboVision/tree/master/AngleSolver) | Yaw, pitch and distance solving with P4P and pinhole models |
| [`Windmill/`](https://github.com/QunShanHe/JLURoboVision/tree/master/Windmill) | Power rune module, judging by the name; the README file tree does not describe it |
| [`GxCamera/`](https://github.com/QunShanHe/JLURoboVision/tree/master/GxCamera) | Wrapper class for the Daheng camera and the SDK headers |
| [`Serial/`](https://github.com/QunShanHe/JLURoboVision/tree/master/Serial) | Serial link to the embedded controller |
| [`General/`](https://github.com/QunShanHe/JLURoboVision/tree/master/General) | `123svm.xml` number model, `camera_params.xml` and shared declarations |
| [`JLURoboVision.pro`](https://github.com/QunShanHe/JLURoboVision/blob/master/JLURoboVision.pro) | Qt project file |
| [`Makefile`](https://github.com/QunShanHe/JLURoboVision/blob/master/Makefile) | Command-line build from the repository root |
| [`README.md`](https://github.com/QunShanHe/JLURoboVision/blob/master/README.md) | Algorithm explanation, protocol table and debug flags, in Chinese |

## Good to know

- Team-reported results: 98% armor plate detection at 1 to 7 m and 98% number accuracy. Peak detection rate is about 340 fps at 640x480 and 1400 fps at 320x240.
- Color extraction subtracts the red and blue channels at low exposure. A pointer loop replaces the OpenCV split and threshold calls and is reported as 1.7 times faster.
- A region of interest raised the rate to about 420 fps, but the team removed it: gimbal response was already the limit, and it could miss targets elsewhere in the frame.
- Target choice is a weighted score of plate area, match with the operator's chosen number, and distance from the previous target.
- Angle solving switches between P4P and a pinhole model by distance, with camera-to-barrel offset and gravity compensation. Distance error was within 10% on a calibration board.
- The 16-byte frame has header 0xAA, CRC-8, 4 bytes each for yaw, pitch and distance, a target number/mode byte (mode 1 auto-aim, 2 power rune) and a fire command. The field notes are unclear on scaling, so check `Serial/`.
- Power rune code finds the hammer-shaped blade, its armor plate and the center R, then predicts the aim point from the angle around the center. For armor plates, Kalman prediction and deep learning detection are only future work.
- For another robot, expect to replace the camera parameters, the camera-to-barrel offset and possibly the protocol. The README gives no calibration or SVM training steps.
- MIT license. Last change was September 2020. The README links separate demos on Gitee (`mountain123/JLUVision_Demos`), including an armor plate demo for Linux and Windows.

## Known problems and fixes

- **Build in Qt Creator reports the files "general" and "general.h" as missing (OpenCV 3.4.3).** Not solved in the thread. The owner says the code runs only in Qt Creator on Linux with the Daheng camera driver and OpenCV set up. To test only the armor plate module, use Armor_Demo at https://gitee.com/qunshanhe/JLUVision_Demos. ([issue 1](https://github.com/QunShanHe/JLURoboVision/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
