# hsrmrepository: classical armor plate detection and outpost rotation estimation (C++)

<!-- source: https://github.com/hanstim227/hsrmrepository -->
<!-- section: vision/armor-detection -->
<!-- about: C++ and OpenCV 5 exercises that find armor plates by light bar pairing and estimate outpost center, angle and spin rate, built on Windows. -->

Two vision group exercises by GitHub user hanstim227 (team not stated). One finds armor plates in a single outpost image and outputs four corners. The other tracks the outpost's three plates across frames to estimate center, angle and spin rate. Both are offline test programs, not a full auto-aim system.

[Repository](https://github.com/hanstim227/hsrmrepository) · C++ · license: MIT · last change 2026-12-03

## What you need

- Windows with Visual Studio 2026 (generator "Visual Studio 18 2026")
- CMake 3.16 or newer (author tested 4.3)
- OpenCV 5.0.0 prebuilt Windows package (vc16)
- C++17 compiler

## Build and run

1. Configure: `cmake -S . -B build -G "Visual Studio 18 2026" -A x64 -DOpenCV_DIR="<your path>/opencv/build"`
2. Build: `cmake --build build --config Release`
3. Run on the default image `images/outpost_frame.png`: `build\Release\ArmorDetect.exe`
4. Run on another image and open a result window: `build\Release\ArmorDetect.exe images\selftest_f300.png --show`
5. Optional flags: `--out <dir>` sets the output folder (default `output`), `--min-area <pixels>` sets the smallest light bar contour (default 25).
6. Check `output/` for the red and blue masks, numbered light bar candidates, the annotated result, a 4x zoom and `result.txt`.
7. To debug, open `build\ArmorDetect.slnx` in Visual Studio and press F5.

## Where things are

| Path | What is there |
|---|---|
| `src/detect.h` | Data structures, all thresholds in `DetectParams`, and the single-frame function `detectFrame()` |
| `src/detect.cpp` | Color segmentation, light bar candidates, pairing, corner ordering, drawing |
| `src/main.cpp` | Command line entry: reads the image, runs detection, saves results |
| [`outpost-state/`](https://github.com/hanstim227/hsrmrepository/tree/main/outpost-state) | Second task: per-frame detection and PnP, three-plate tracking, rotation estimate, distance filter; has its own README |
| [`images/`](https://github.com/hanstim227/hsrmrepository/tree/main/images) | Main test image and 4 self-test frames |
| [`docs/`](https://github.com/hanstim227/hsrmrepository/tree/main/docs) | Design record in Chinese (thresholds, tests, 3 problems met) and run screenshots |
| [`CMakeLists.txt`](https://github.com/hanstim227/hsrmrepository/blob/main/CMakeLists.txt) | Build script; takes the OpenCV location from `OpenCV_DIR` |

## Good to know

- Color step: HSV thresholds with S >= 110 and V >= 140 separate lit bars from red posters and wall reflections. A 3x9 vertical closing joins the LEDs into one bar, then a 3x3 opening removes noise.
- Light bar limits are in pixels: area >= 25 px², long side 18 to 120, short side 2 to 30, aspect ratio >= 1.8, tilt <= 30 degrees from vertical. Expect to retune them for another camera, resolution or range.
- Bars of the same color are paired by 6 relative checks (length, vertical alignment, spacing, parallelism, vertical overlap, plate aspect ratio), then kept greedily by score with non-maximum suppression.
- Corner order is 0 top left, 1 top right, 2 bottom right, 3 bottom left, meant to feed `solvePnP` directly.
- Reported tests cover only 5 still images: one plate found in the main image and in 3 self-test frames, and 0 candidates in `selftest_f150`, where the light bars are seen side-on. No speed or accuracy figures are given in the README.
- The library index says the outpost module gives a valid estimate on 60% of frames in its test video, and that the video is not included.
- The main README does not explain how to build or run `outpost-state/`; see the README in that folder.
- The README describes no plate number recognition, live camera input, or link to a gimbal or embedded controller. Only a Windows build is documented.
- MIT license: reuse and modification are allowed if the copyright and license notice are kept.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
