# ArmorPlate_Identify: single-image outpost armor plate detector (C++/OpenCV)

<!-- source: https://github.com/WWWWW419/ArmorPlate_Identify -->
<!-- section: vision/armor-detection -->
<!-- about: C++/OpenCV 4.12.0 program that finds outpost armor plates in one still image using HSV masking and light bar pairing, and outputs the box, center and four ordered corners. -->

Reads one still image of a RoboMaster outpost, finds red or blue light bars by color, pairs them, and outputs each armor plate's bounding box, center and four ordered corners. Small classical-vision project by GitHub user WWWWW419; team and season are not stated. No video, pose estimation or number recognition is described.

[Repository](https://github.com/WWWWW419/ArmorPlate_Identify) · C++ · license: not stated · last change 2026-11-07

## What you need

- OpenCV 4.12.0, MinGW build, placed in `opencv/` at the project root (not in the repository)
- MinGW-w64 GCC 16.2.0 (UCRT)
- CMake 4.4.2

## Build and run

1. Put an OpenCV 4.12.0 MinGW build in `opencv/` at the project root. `CMakeLists.txt` looks for `opencv/x64/mingw/lib/OpenCVConfig.cmake`.
2. Put the input picture in `images/`. The README does not say how the program selects the file.
3. Build with CMake and MinGW-w64 GCC. The README gives no exact commands or executable name.
4. Tune color ranges, `grayMin` and kernel sizes in the `LampColorRange` struct in `src/ImageProcess.h`; tune bar and pairing thresholds in `CollectBars` and `EvaluatePair`.
5. Run the program and check `output/` for results. If it prints `Read failed` and returns -1, the image path is wrong.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/WWWWW419/ArmorPlate_Identify/blob/main/README.md) | Pipeline, default parameters, problem log and two failure tests, in Chinese |
| `src/ImageProcess.h` | `LampColorRange` struct with the adjustable color and morphology parameters |
| `src/ImageProcess.cpp` | Image processing source file |
| `src/ImageProcess_main.cpp` | Main program source file |
| [`CMakeLists.txt`](https://github.com/WWWWW419/ArmorPlate_Identify/blob/main/CMakeLists.txt) | Build file; finds OpenCV in the local `opencv/` folder |
| [`images/`](https://github.com/WWWWW419/ArmorPlate_Identify/tree/main/images) | Input images |
| [`output/`](https://github.com/WWWWW419/ArmorPlate_Identify/tree/main/output) | Run output |

## Good to know

- Pipeline: HSV mask plus gray threshold, 5x5 close then 3x3 open, contour filter, pairwise matching, then one-to-one assignment and center-distance deduplication so each plate is reported once.
- Bar filter: contour area over 60, short side at least 3 px, short/long ratio under 0.8. Pairs must pass six checks: color class, hue and saturation match, length, direction, vertical offset and spacing ratio.
- Default HSV ranges: red (0,45,55) to (32,255,255) plus (160,45,55) to (179,255,255); blue (100,45,55) to (130,255,255). Minimum gray level is 55.
- The red upper hue of 32 is tuned to one overexposed image whose bars drifted to about H 13 to 22. Retune it for your camera and exposure.
- Overexposed bars left holes in the mask. Lowering the S minimum from 80 to 45 and V from 70 to 55, plus the 5x5 close, fixed this but lets in more background.
- A taller-than-wide check rejects orange clutter that matches the bar color. It may also reject real bars when the plate is rotated close to horizontal; this is not handled.
- Corners run top left, top right, bottom right, bottom left. Each is the bar center plus or minus half its length along the long axis, which fit tilted bars better than the earlier vertex-grouping method.
- The README reports no detection rate, processing time or multi-image test. Its two failure tests cover a missing file and a run with no detections.
- No license is stated. The repository was created and last changed on 2026-11-07.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
