# YolovX-face-armor-detect: four-point armor plate detector on OpenVINO (C++)

<!-- source: https://github.com/Derkai52/YolovX-face-armor-detect -->
<!-- section: vision/armor-detection -->
<!-- about: C++ OpenVINO detector that outputs four light-bar corners, robot class, color and confidence for armor plates, averaging 9 to 11 ms on an Intel NUC 10 i5 integrated GPU. -->

C++ auto-aim detection stage that takes a camera image and returns each armor plate's four light-bar corners, robot class, color and confidence. It runs a YolovX-face keypoint network through OpenVINO on an Intel integrated GPU. The author's team is not stated. The README describes detection only.

[Repository](https://github.com/Derkai52/YolovX-face-armor-detect) · C++ · license: not stated · last change 2023-03-17

## What you need

- OpenVINO 2021 or later, with OpenCV 4.x
- Intel integrated GPU; the author tested on an Intel NUC 10 i5
- CMake (a `CMakeLists.txt` is included)
- Camera with correct focus; a `mindvision-cam-wrapper/` folder suggests MindVision cameras

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/Derkai52/YolovX-face-armor-detect/blob/master/readme.md) | Short Chinese README: output struct, test hardware, timing, OpenVINO requirement |
| [`main.cpp`](https://github.com/Derkai52/YolovX-face-armor-detect/blob/master/main.cpp) | Main source file at the top level; start reading here |
| [`detector/`](https://github.com/Derkai52/YolovX-face-armor-detect/tree/master/detector) | Detector code, judging by the name |
| [`model/`](https://github.com/Derkai52/YolovX-face-armor-detect/tree/master/model) | Network model files, judging by the name |
| [`general/`](https://github.com/Derkai52/YolovX-face-armor-detect/tree/master/general) | Shared code, judging by the name |
| [`Camera/`](https://github.com/Derkai52/YolovX-face-armor-detect/tree/master/Camera) | Camera code, judging by the name |
| [`mindvision-cam-wrapper/`](https://github.com/Derkai52/YolovX-face-armor-detect/tree/master/mindvision-cam-wrapper) | Wrapper for MindVision cameras, judging by the name |
| [`videoTest/`](https://github.com/Derkai52/YolovX-face-armor-detect/tree/master/videoTest) | Video test material, judging by the name |
| [`CMakeLists.txt`](https://github.com/Derkai52/YolovX-face-armor-detect/blob/master/CMakeLists.txt) | CMake build configuration |
| [`build.sh`](https://github.com/Derkai52/YolovX-face-armor-detect/blob/master/build.sh) | Build script; the README does not explain it |
| [`detect_display.png`](https://github.com/Derkai52/YolovX-face-armor-detect/blob/master/detect_display.png) | Picture of detection output, judging by the name |

## Good to know

- Average inference time is 9 to 11 ms with a 412 x 412 x 3 input on an Intel NUC 10 i5 using the integrated GPU. No accuracy figures are given.
- Each result is an `ArmorObject`: four corners counterclockwise from top left (stored as both array and vector), bounding rectangle, area, class, color and confidence.
- Class IDs: 0 sentry, 1 hero, 2 engineer, 3 to 5 infantry, 6 outpost, 7 base. Color IDs: 0 blue, 1 red, 2 gray.
- The author says it detects partly blocked plates and plates with damaged patterns, and needs much less parameter tuning across scenes. No test data backs this up.
- In low light, raise camera exposure or gain until the plate pattern is distinguishable. The lens must be clean and in focus.
- The README has no build or run steps. `build.sh` and `CMakeLists.txt` exist, but their contents were not reviewed for this note.
- The README does not mention training code, a dataset, pose solving, tracking or serial output to an embedded controller.
- No license is stated, so ask the author about reuse terms. Last change was 2023-03-17.
- The README credits Shenyang Aerospace University's open-source vision team and links its 2022 infantry code: https://github.com/tup-robomaster/TUP-InfantryVision-2022.git

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
