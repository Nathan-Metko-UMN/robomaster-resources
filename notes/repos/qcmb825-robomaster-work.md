# robomaster-work: seven solved vision recruit exercises, C++17/OpenCV, team not stated

<!-- source: https://github.com/qcmb825/robomaster-work -->
<!-- section: vision/tutorials -->
<!-- about: Seven solved vision recruit exercises in C++17 and OpenCV, from basic C++ to still-image armor plate detection and outpost rotation state estimation. -->

Worked solutions to a vision group's weekly recruit tasks, from C++ basics through OpenCV contours and still-image armor plate detection to outpost rotation state estimation. The README marks all seven as passing; one (circle count) was optional. This is training material, not robot code.

[Repository](https://github.com/qcmb825/robomaster-work) · C++ · 2027 · license: not stated · last change 2026-12-06

## What you need

- C++17 compiler; author used MinGW-w64 GCC 16.2.0 (x86_64, UCRT, SEH, posix)
- CMake (author used 4.4.3)
- Ninja (author used 1.13.2)
- OpenCV 4.12.0 for the image projects, self-built with MinGW
- OpenCV modules built: core, imgproc, imgcodecs, highgui, calib3d, videoio, video, features2d, flann
- Projects 01 and 02 need no OpenCV

## Build and run

1. Each numbered folder is a separate project. Enter one, for example `cd 01-9.21-9.27-student-scores`.
2. Plain C++ projects (01, 02): `cmake -S . -B build -G Ninja && cmake --build build`, then for 01 run `./build/student_scores`.
3. OpenCV projects: `cmake -S . -B build -G Ninja -DOpenCV_DIR=<folder containing OpenCVConfig.cmake>`, then `cmake --build build`.
4. Example for project 05: run `./build/contour_detect` from its folder after building.
5. Project 03 opens image windows; pass `--no-window` to turn them off.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/qcmb825/robomaster-work/blob/main/README.md) | Overview: tool versions, task list with results, build commands, key points per project |
| [`01-9.21-9.27-student-scores/`](https://github.com/qcmb825/robomaster-work/tree/main/01-9.21-9.27-student-scores) | Student score statistics in plain C++ (struct, vector, six functions) |
| [`02-9.28-10.4-address-book/`](https://github.com/qcmb825/robomaster-work/tree/main/02-9.28-10.4-address-book) | Menu-driven address book with file storage, split into header, source and main |
| [`03-10.5-10.11-opencv-basics/`](https://github.com/qcmb825/robomaster-work/tree/main/03-10.5-10.11-opencv-basics) | Basic OpenCV operations: grayscale, HSV, region of interest, resize |
| [`04-extra-circle-count/`](https://github.com/qcmb825/robomaster-work/tree/main/04-extra-circle-count) | Optional exercise: count circles and reject rectangles and triangles by shape |
| [`05-10.12-10.18-preprocess-contour/`](https://github.com/qcmb825/robomaster-work/tree/main/05-10.12-10.18-preprocess-contour) | Grayscale and HSV masks compared, morphology, contour filtering |
| [`06-10.26-11.8-armor-static/`](https://github.com/qcmb825/robomaster-work/tree/main/06-10.26-11.8-armor-static) | Armor plate detection on a still image, with ordered corner points |
| `06-10.26-11.8-armor-static/PROBLEMS.md` | Tuning log for four types of problem: symptom, cause, change, result, cost |
| `06-10.26-11.8-armor-static/DEFENSE.md` | Oral review outline for the armor project, with 15 questions and answers |
| [`07-outpost-state/`](https://github.com/qcmb825/robomaster-work/tree/main/07-outpost-state) | Outpost rotation state estimation and filtering, checked in offline and online versions |

## Good to know

- Armor detection (06): two-range HSV red mask, light bar candidates, pairing by ratios, an overall ratio check, then ordered corners. The reported test is one image with one valid plate, at a spacing to light bar length ratio of 2.31.
- Outpost (07): 4210 frames decoded, 1979 with a valid state (47.0%). In a 60-frame masking test all frames were flagged masked and the state recovered in 2 frames. The README says three distance filter targets were met but gives no values.
- Circle count (04) found 12 circles. It uses fill ratio (circle 1.0, rectangle 0.64) because that gap of 0.36 is wider than the 0.21 gap for circularity.
- Contours (05) found 6 targets. The HSV mask kept 3.5% more target pixels than grayscale. A 3x3 opening removed only 28 pixels, so an area threshold of 100 does the real noise removal.
- Geometry checks use ratios instead of pixel sizes, so a change in target size should not need retuning. Each stage saves intermediate images for debugging.
- The described armor mask covers red only. The README mentions no blue detection, number recognition, pose solving, serial link or live camera use for that project.
- On Windows with MinGW, the build copies the OpenCV DLLs next to the executable. The README gives no Linux instructions or test results.
- Documentation is in Chinese. Each folder is said to have its own README with algorithm, parameter table and known limits; two more study and oral review guides sit at the top level. The task PDFs are cited but not in the top-level file list.
- No license is stated, so ask the author before reusing code. The repository was created and last changed on 2026-12-06 and has 0 stars.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
