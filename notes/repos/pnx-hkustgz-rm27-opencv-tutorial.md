# rm27_opencv_tutorial: OpenCV armor plate corner detection example, PnX, season 2027

<!-- source: https://github.com/PnX-HKUSTGZ/rm27_opencv_tutorial -->
<!-- section: vision/tutorials -->
<!-- about: C++17 and OpenCV 4 tutorial from PnX that finds the four corners of blue armor plates in two sample videos and saves a video of each processing step. -->

A C++17 and OpenCV teaching example from PnX (HKUST Guangzhou) for new members. It finds the four corners of blue armor plates in two supplied videos and saves a video of every processing step. It covers 2D detection only and is not a complete auto-aim system.

[Repository](https://github.com/PnX-HKUSTGZ/rm27_opencv_tutorial) · C++ · PnX (Hong Kong University of Science and Technology, Guangzhou) · 2027 · license: not stated · last change 2026-09-25

## What you need

- CMake 3.16 or newer
- C++17 compiler
- OpenCV 4 development package with MP4 read and write support
- Git LFS, to download the MP4 files
- Video player that supports MPEG-4 Part 2, to view the output

## Build and run

1. Clone the repository. If the MP4 files are only text pointers, run `git lfs pull`.
2. Configure: `cmake -S . -B build`
3. Build: `cmake --build build -j`
4. Process the first video: `./build/armor_demo videos/example1.mp4 results`
5. Process the second video: `./build/armor_demo videos/example2.mp4 results`
6. Open `results/<video name>_annotated.mp4` for the final corners and `results/<video name>_summary.mp4` for a 1600x360 grid of all steps.
7. To study single steps, open the eight videos in `results/<video name>_stages/` or the PNG grids in `results/<video name>_steps/`, saved every 30 frames and at the last frame.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/PnX-HKUSTGZ/rm27_opencv_tutorial/blob/main/README.md) | Build commands, output files, and the full processing sequence with every threshold (in Chinese) |
| [`src/`](https://github.com/PnX-HKUSTGZ/rm27_opencv_tutorial/tree/main/src) | C++ source, with Chinese comments for beginners before each step |
| [`videos/`](https://github.com/PnX-HKUSTGZ/rm27_opencv_tutorial/tree/main/videos) | Two input videos, `example1.mp4` and `example2.mp4`, stored with Git LFS |
| [`example_results/`](https://github.com/PnX-HKUSTGZ/rm27_opencv_tutorial/tree/main/example_results) | H.264 annotated result videos, viewable without building |
| [`CMakeLists.txt`](https://github.com/PnX-HKUSTGZ/rm27_opencv_tutorial/blob/main/CMakeLists.txt) | Build configuration |

## Good to know

- Preprocessing: 3x3 median filter, CLAHE on HSV brightness (clip limit 2.0, 8x8 tiles), absolute difference of the blue and red channels with threshold 40, then a 3x5 vertical closing and a 3x3 opening.
- Light bar filter: contour area at least 15 px², long axis at least 18 px, aspect ratio at least 1.9, tilt from vertical at most 30°. The earlier aspect limit of 2.5 missed bars that looked thicker in the binary image.
- Pairing: length ratio up to 1.7, tilt difference up to 25°, center height difference up to 0.5 mean bar lengths, spacing 1.0 to 2.5 mean lengths. The spacing limit rises to 2.6 only if a video frame has no pair.
- To reject empty plate brackets, at least 5% of the pixels between two bars must have a gray value above 80. A pair may not skip over a similar bar between them, and each bar belongs to at most one plate.
- Corners are the end points of the two light bars, ordered top left, top right, bottom right, bottom left. They are approximate positions.
- There is no number recognition, tracking between frames or 3D pose estimation. Pairing can fail with occlusion, overexposure or only one visible bar.
- The program reports the share of frames with at least one detected pair. This is not recall or corner accuracy, which would need hand-labeled data. The README gives no measured value.
- The example covers blue plates only, and the README shows results only for its two videos. Other cameras, exposures or red plates will probably need new thresholds or a changed color step.
- No license is stated. Output videos use the `mp4v` codec and may not open in the VS Code player. The color step is based on the team's `auto-aim-new` repository.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
