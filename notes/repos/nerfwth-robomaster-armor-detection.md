# Hybrid armor plate detector: YOLOv8-Pose with OpenCV fallback (team not stated)

<!-- source: https://github.com/nerfwth/robomaster-armor-detection -->
<!-- section: vision/armor-detection -->
<!-- about: C++ armor plate detector for Daheng MER2 cameras using YOLOv8n-Pose with an OpenCV fallback, plus red/blue and digit 1 to 5 recognition. -->

C++ program that finds armor plates in live images from a Daheng MER2 industrial camera, then reads plate color (red or blue) and digit (1 to 5). It covers detection only and draws its results on screen. Author team, season and target robot are not stated.

[Repository](https://github.com/nerfwth/robomaster-armor-detection) · C++ · license: not stated · last change 2026-10-07

## What you need

- Daheng MER2 series industrial camera (Galaxy)
- OpenCV (version not stated)
- spdlog for debug output
- Pose model `models/armor_pose.onnx`
- Digit model `models/number_classifier.onnx`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/nerfwth/robomaster-armor-detection/blob/main/README.md) | Feature list, data flow diagram, model input and output shapes (Chinese and English mixed) |
| [`ArmorCamera.cpp`](https://github.com/nerfwth/robomaster-armor-detection/blob/main/ArmorCamera.cpp) | By its name, the camera program; contents not checked |
| [`HybridArmorDetector.cpp`](https://github.com/nerfwth/robomaster-armor-detection/blob/main/HybridArmorDetector.cpp) | By its name, the detector combining YOLO and the OpenCV fallback |
| [`HybridArmorDetector.h`](https://github.com/nerfwth/robomaster-armor-detection/blob/main/HybridArmorDetector.h) | Header for the hybrid detector |
| [`traditional_fallback.cpp`](https://github.com/nerfwth/robomaster-armor-detection/blob/main/traditional_fallback.cpp) | Classic OpenCV light bar detection used as fallback |
| [`traditional_fallback.h`](https://github.com/nerfwth/robomaster-armor-detection/blob/main/traditional_fallback.h) | Header for the fallback detector |
| [`models/`](https://github.com/nerfwth/robomaster-armor-detection/tree/main/models) | Location the README gives for the two ONNX models |
| [`Makefile.armor`](https://github.com/nerfwth/robomaster-armor-detection/blob/main/Makefile.armor) | Makefile for the project |
| [`Common/`](https://github.com/nerfwth/robomaster-armor-detection/tree/main/Common) | Shared code folder; contents not described |

## Good to know

- No build or run steps are given. A `Makefile.armor` exists, but the README does not explain it, nor list the operating system, camera SDK version or ONNX inference library.
- Pose model: input 1 x 3 x 640 x 640, output 1 x 17 x 8400. Each candidate holds box center, width, height, one armor confidence, and x, y, confidence for 4 keypoints.
- Keypoint order is left-top, left-bottom, right-bottom, right-top. Keep this order if you add your own pose solver or retrain the model.
- The OpenCV fallback runs only when YOLO finds no plate at all in a frame. If YOLO finds one plate and misses another, the fallback does not recover the missed one.
- Fallback steps: color threshold, morphology, contour search, minimum-area rectangles, light bar filtering, then light bar pairing.
- Both paths share the last stage: a perspective transform from the 4 keypoints, then color recognition and digit classification. The digit model takes 1 x 3 x 64 x 64 and outputs 5 classes.
- Only digits 1 to 5 are classified. The README lists no class for sentry, outpost or base plates, and no reject class.
- The README mentions no distance or pose solving, tracking, trajectory calculation or serial link to the gimbal, so it is not a full auto-aim system.
- No accuracy, frame rate, training data or test hardware is reported, and no license is stated. The repository was created and last changed on 2026-10-07.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
