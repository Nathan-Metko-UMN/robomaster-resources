# DUT0BUG-RM-CV-2021: auto-aim vision code, Ling BUG (Dalian Univ. of Technology), 2021

<!-- source: https://github.com/tbh111/DUT0BUG-RM-CV-2021 -->
<!-- section: vision/auto-aim -->
<!-- about: Unofficial 2021 Ling BUG vision code in C++ with Qt 5.15.2 and OpenCV 4.5.2: classical armor plate detection, PnP angle solving and a CAN link on a Manifold 2-G. -->

C++/Qt vision program that finds armor plates with classical OpenCV, solves aim angles with PnP and sends data over CAN. Config files cover sentry and infantry cameras. A former member published it unofficially; armor detection ran at the 2021 national finals, power rune and motion prediction did not.

[Repository](https://github.com/tbh111/DUT0BUG-RM-CV-2021) · C++ · LingBUG (Dalian University of Technology) · 2021 · license: Unlicense · last change 2022-01-18

## What you need

- DJI Manifold 2-G onboard computer
- Ubuntu 16.04
- MindVision industrial camera and its SDK (`libMVSDK`)
- OpenCV and OpenCV_contrib 4.5.2
- Qt 5.15.2 (the team compiled it from source)
- Qt Creator 4.15.1
- CAN bus link to the embedded controller, through Qt's QCanBus module

## Where things are

| Path | What is there |
|---|---|
| [`doc/`](https://github.com/tbh111/DUT0BUG-RM-CV-2021/tree/main/doc) | Design notes on how each part works; the README sends readers here |
| [`DUT0BUG-RM-CV-2021.pro`](https://github.com/tbh111/DUT0BUG-RM-CV-2021/blob/main/DUT0BUG-RM-CV-2021.pro) | Qt project file for the main program |
| `src/main.cpp` | Program entry point |
| `src/taskmanager.cpp` | Thread scheduling; capture and processing are in `capturethread.cpp` and `processthread.cpp` |
| `src/armordetector.cpp` | Armor plate detection: light bars plus number recognition |
| `src/anglesolver.cpp` | PnP angle solving |
| `src/commprotocol.cpp` | Communication protocol with the embedded controller |
| `src/energydetector.cpp` | Power rune detection, not used at the finals |
| `config/config.json` | System parameters |
| `config/camera.xml` | Lens calibration for the sentry lower gimbal and infantry |
| `config/long_camera.xml` | Calibration for the telephoto lens on the sentry upper gimbal |
| [`can-bus-test/`](https://github.com/tbh111/DUT0BUG-RM-CV-2021/tree/main/can-bus-test) | Small separate Qt tool for testing the CAN bus |

## Good to know

- The README gives no build, install or run steps. It only names the tool versions and the Qt project file.
- Used at the finals: armor plate detection, PnP, Qt multithreading, XML config files and the CAN link. Not used: global logging, JSON config, power rune, UART link, laser ranging, motion prediction.
- The README blaming Linux multithreading for core dumps after some run time refers to the regional. The team moved to Qt threads for the finals.
- UART on the Manifold 2-G was judged too inefficient for talking to the embedded controller, so the finals version uses CAN.
- All algorithms use classical OpenCV methods, with an SVM model for the power rune. The author describes a very frustrating week with this approach under the flashy arena lighting at the finals.
- The README tree shows a `lib/` folder with the camera SDK binaries, but the top-level file list has no `lib/`. Expect to get the MindVision SDK yourself.
- For another robot, replace the lens calibration files, check whether the code still reads `config.json` (the README marks JSON config as unused at the finals) and match the CAN protocol to your embedded controller.
- No accuracy, frame rate or latency figures are given in the README.
- License is the Unlicense. This is a personal memorial release, not an official team one, and the last change was in January 2022.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
