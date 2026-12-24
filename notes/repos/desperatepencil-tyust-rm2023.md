# TYUST-RM2023 sentry vision write-up (no code), NewMaker, 2023 season

<!-- source: https://github.com/DesperatePencil/TYUST-RM2023- -->
<!-- section: vision/armor-detection -->
<!-- about: README-only description of NewMaker's 2023 sentry auto-aim: light-bar filtering, SVM digits, PnP and serial output, with no source code. -->

A README describing the 2023 sentry auto-aim of team NewMaker, Taiyuan University of Science and Technology: classical armor plate detection, SVM digit recognition, PnP angle solving and serial output. The repository calls itself open-source code but lists only the README and a license, no source files.

[Repository](https://github.com/DesperatePencil/TYUST-RM2023-) · NewMaker (Taiyuan University of Science and Technology) · 2023 · license: GPL-3.0 · last change 2023-11-13

## What you need

- Intel NUC11 onboard computer
- Do3Think (Dushen) industrial camera with 8 mm lens (dual-camera driver mentioned; model not stated)
- USB-to-TTL serial adapter, 4-pin cable to the main controller
- Ubuntu (version not stated)

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/DesperatePencil/TYUST-RM2023-/blob/main/README.md) | The whole write-up: detection steps, SVM digits, PnP angles, serial link, hardware, strengths and weaknesses, with pictures |
| [`LICENSE`](https://github.com/DesperatePencil/TYUST-RM2023-/blob/main/LICENSE) | GPL-3.0 license text |

## Good to know

- No source code, trained SVM model, build steps or library list is present. Use it as a design reference only.
- Detection: the embedded controller sends the target color; the image goes through channel subtraction, thresholding and dilation; contours with minimum-area rectangles are then filtered by size to find light bars.
- Light bars are paired into armor plates by parallelism, how level the line between their centers is, aspect ratio and left/right length difference.
- A perspective transform straightens each plate before SVM digit recognition. Weights then set target priority among infantry, hero and engineer robots.
- PnP gives the plate pose in the camera frame, which is converted to the gimbal frame for pitch, yaw and distance. The rotation formulas are garbled in the README text.
- Otsu automatic thresholding was added this season to keep detection stable in dim light.
- Known problems from the authors: poor prediction and a low hit rate on moving targets (they suggest a Kalman filter), lost detection on fast plates, and jitter at long range. No frame rate or hit-rate figures are given.
- The program starts at boot through a script and Ubuntu's Startup Applications, but the script is not included. The serial message format is not documented. A revive mechanism and dual-camera driver are listed as modules but not explained.
- The license file is GPL-3.0, while the README also says the work is for exchange between teams and not for commercial use. Created and last changed on 2023-11-13.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
