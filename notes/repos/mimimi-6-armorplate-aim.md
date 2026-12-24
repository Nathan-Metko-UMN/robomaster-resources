# armorPlate-aim: single-file OpenCV armor plate detection demo, v2.0 (team not stated)

<!-- source: https://github.com/mimimi-6/armorPlate-aim -->
<!-- section: vision/armor-detection -->
<!-- about: Single-file C++ and OpenCV demo that detects red and blue armor plates by color and geometry, with seeded synthetic test scenes; its batch evaluation is broken. -->

A C++ demo by GitHub user mimimi-6 that finds red and blue armor plates using HSV color masks, light bar extraction and geometric pairing, with no neural network. It runs on synthetic scenes, images, video or a camera. It is a detection demo only, with no tracking, pose solving or robot control.

[Repository](https://github.com/mimimi-6/armorPlate-aim) · C++ · license: not stated · last change 2026-09-16

## What you need

- OpenCV (version not stated)
- Visual Studio on Windows (version not stated)
- Optional camera; DirectShow is tried first on Windows
- Optional image or video file for testing

## Build and run

1. Create a Visual Studio C++ project, link OpenCV and add `armor_demo.cpp`. The repository lists no project or CMake file.
2. Edit `IMG_PATH` and `VIDEO_PATH` at the top of `armor_demo.cpp` to point to your own files.
3. Build and start it. The default input is the synthetic scene; press `r` for a new random scene and `p` to pause the animation.
4. Switch input with `0` (synthetic), `i` (image), `c` (camera) or `v` (video).
5. Choose the color with `1` (red), `2` (blue) or `3` (both). Press `d` to draw all candidate light bars.
6. Tune the `MinArea` and `Aspectx10` (aspect ratio times 10) trackbars while it runs.
7. Read the result: a green box, a center point and a label such as `RED r0.00`, where r is light bar center spacing divided by plate height.
8. Press `s` to save the result as `armor_detected.png`, or `Esc` to quit.

## Where things are

| Path | What is there |
|---|---|
| [`armor_demo.cpp`](https://github.com/mimimi-6/armorPlate-aim/blob/main/armor_demo.cpp) | All code, about 540 lines: scene generator, detection, key controls, input switching and batch evaluation |
| [`README.md`](https://github.com/mimimi-6/armorPlate-aim/blob/main/README.md) | Chinese description of the pipeline, controls, v1 to v2 changes and known problems |

## Good to know

- Red uses two hue ranges (0-10 and 156-180) because red wraps around the hue scale; blue uses HSV (95,60,60) to (125,255,255). A 3x3 morphological opening then removes small noise.
- Two light bars pair if their length ratio is at most 1.5, angle difference at most 18 degrees, vertical offset at most 0.6 h and horizontal spacing 0.8 h to 3.8 h. The README does not define h here; it appears to be plate height.
- Passing pairs are ranked by a cost that favors a spacing-to-height ratio near 2.1, then matched greedily with each bar used once. The README notes this may not be the best overall match when there are many bars.
- Synthetic scenes are repeatable from a seed. Decoys include short thin bars near the area limit, low-saturation bars, lone bars of real length and 1 px dots.
- The batch evaluation `runBatch()` does not work and is not bound to a key. `gMinArea = gMinArea;` should be `gMinArea = areas[ai];`, so the five area settings (40 to 200) are never applied. The `mode` loop never increments and can hang.
- The README gives no recall, precision, F1, frame rate or real-footage results.
- Each frame is processed alone: no tracker or Kalman filter, no number recognition and no PnP pose. The numbers drawn on synthetic plates are not used for detection.
- Use v2.0 on `main`. The v1.0 tag has fixed scenes, no working blue mask, and includes `ARM.h`, which is not in the repository.
- No license is stated, so reuse terms are unknown; ask the author before reusing the code.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
