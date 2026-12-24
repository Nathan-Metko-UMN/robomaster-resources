# Board_detect_RM: classical OpenCV armor plate detector in C++ (2025, team not stated)

<!-- source: https://github.com/ailuree/Board_detect_RM -->
<!-- section: vision/armor-detection -->
<!-- about: Small Visual Studio C++ project that detects red or blue armor plates with classical OpenCV light bar pairing, with documented steps and default parameters. -->

A small C++ program by GitHub user ailuree that finds RoboMaster armor plates in images by locating and pairing their light bars with classical OpenCV operations. It is a detection demo only: no tracking, distance estimate, target selection or gimbal control.

[Repository](https://github.com/ailuree/Board_detect_RM) · C++ · 2025 · license: MIT · last change 2025-02-21

## What you need

- Visual Studio (version not stated)
- OpenCV for C++ (version not stated)

## Build and run

1. Install OpenCV and make its include and library paths available to Visual Studio. The README does not describe this step.
2. Open `ConsoleApplication1.sln` in Visual Studio, then build and run it from there.
3. Set the target color with `Armor_Color` in the `ArmorParam` struct. The default is `BLUE`; the other setting selects red plates.
4. Tune `Image_bright` (default -100) and `threshold_value` (default 25) for your camera and lighting, then adjust the light bar and plate limits.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ailuree/Board_detect_RM/blob/main/README.md) | Chinese explanation of each detection step, with code excerpts and the full default parameter list |
| [`ConsoleApplication1.sln`](https://github.com/ailuree/Board_detect_RM/blob/main/ConsoleApplication1.sln) | Visual Studio solution to open and build |
| [`ConsoleApplication1/`](https://github.com/ailuree/Board_detect_RM/tree/main/ConsoleApplication1) | Project folder; the README names ArmorDetector.h and ArmorDetector.cpp as the main files |
| [`x64/`](https://github.com/ailuree/Board_detect_RM/tree/main/x64) | Folder named after the 64-bit build target; contents not described |
| [`LICENSE`](https://github.com/ailuree/Board_detect_RM/blob/main/LICENSE) | MIT license text |

## Good to know

- Preprocessing: lower brightness by 100, subtract channels (red: (R - G) * 2; blue: B - R), blur with a 1x3 kernel, threshold at 25, then dilate with a 3x3 ellipse.
- Light bars: contours are fitted with `fitEllipse`. Defaults keep those with area of at least 20 px, width/height up to 0.7, tilt up to 5 degrees and contour-to-rectangle area ratio of at least 0.5.
- Pairing: two bars match if their angles differ by less than 4.2 degrees and their lengths and widths each differ by no more than 25%.
- Plate filter: width/height ratio 1.0 to 5.0, horizontal offset at least 0.5 and vertical offset at most 2.0 (both relative to mean bar height), tilt up to 5 degrees.
- `Armor_angle_min` is misleadingly named: the code rejects plates whose angle is above it, so it acts as a maximum.
- The author lists three gaps: no tracking between frames, no distance calculation, and no choice of the best target when several plates are visible.
- The described pipeline has no number or pattern classifier, so it does not identify which robot a plate belongs to.
- The README gives no accuracy, frame rate, camera model or test conditions. A demo video is included in the top level.
- The code uses old constants such as `CV_RETR_EXTERNAL`. OpenCV 4 may need `RETR_EXTERNAL` and `CHAIN_APPROX_SIMPLE` instead. MIT license; created and last changed 2025-02-21.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
