# PnX opencv_cpp_HW: beginner OpenCV C++ lessons with a light-bar detection exercise

<!-- source: https://github.com/PnX-HKUSTGZ/opencv_cpp_HW -->
<!-- section: vision/tutorials -->
<!-- about: Beginner OpenCV C++ lessons from PnX (HKUST Guangzhou) with a CMake demo and a homework outline for detecting light bars and pairing them into armor plates. -->

A beginner tutorial from PnX (HKUST Guangzhou) that ports a Python OpenCV course to C++ and ships a small CMake demo project. It closes with a homework task: find armor plate light bars and pair them into plates. It is teaching material, not a working auto-aim program.

[Repository](https://github.com/PnX-HKUSTGZ/opencv_cpp_HW) · C++ · PnX (Hong Kong University of Science and Technology, Guangzhou) · license: not stated · last change 2025-10-18

## What you need

- OpenCV for C++ (no version given; `libopencv-dev` on Ubuntu, Debian or WSL)
- CMake and make
- A C++ compiler
- Ubuntu/Debian/WSL, macOS (Homebrew) or Windows (prebuilt OpenCV or `vcpkg`)
- Optional: a webcam for the video capture lesson

## Build and run

1. Install OpenCV on Ubuntu, Debian or WSL: `sudo apt-get update`, then `sudo apt-get install libopencv-dev`. On macOS: `brew install opencv`.
2. On Windows, download the prebuilt library from the OpenCV site and set the environment variables, or install through `vcpkg`.
3. From the repository root: `mkdir build`, `cd build`, `cmake ..`, `make`.
4. Run the demo from the build folder: `./opencv_cpp_demo`.
5. Edit `src/main.cpp` to try the functions from each lesson, then rebuild.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/PnX-HKUSTGZ/opencv_cpp_HW/blob/main/README.md) | The full lesson text in Chinese, with C++ snippets and the homework outline in section 8 |
| [`src/`](https://github.com/PnX-HKUSTGZ/opencv_cpp_HW/tree/main/src) | Demo source; the README names `src/main.cpp` as the file to practice on |
| [`CMakeLists.txt`](https://github.com/PnX-HKUSTGZ/opencv_cpp_HW/blob/main/CMakeLists.txt) | Build file for the `opencv_cpp_demo` executable |
| [`images/`](https://github.com/PnX-HKUSTGZ/opencv_cpp_HW/tree/main/images) | Images for the lessons; the README examples load `images/RGBD-sample.jpg` |
| [`video/`](https://github.com/PnX-HKUSTGZ/opencv_cpp_HW/tree/main/video) | Video folder; contents are not described in the README |
| [`todo.md`](https://github.com/PnX-HKUSTGZ/opencv_cpp_HW/blob/main/todo.md) | To-do file; contents not seen for this note |

## Good to know

- Topics: `cv::Mat` and pixel access, image and video I/O, FourCC codecs, color spaces, Gaussian and median blur, custom kernels, channel split/merge, fixed, Otsu and adaptive thresholds, Canny, contours, shape fitting, morphology.
- Homework pipeline: blur, subtract channels (B-R or R-B) or convert to grayscale, threshold, find contours, filter by aspect ratio, area and tilt, check color, then pair bars by angle difference, height difference and distance.
- The README describes the homework only as steps. It gives no solution code, recommended thresholds, sample results or accuracy figures, and does not say whether `src/` contains a solution.
- The README does not cover number classification, pose estimation, tracking, trajectory or communication with an embedded controller, so a full auto-aim needs other sources.
- Example code uses relative paths such as `./images/RGBD-sample.jpg`. If the demo does the same, running it from `build/` may fail to find the image; check the paths in `src/main.cpp`.
- The README says `.at<>()` checks bounds and throws. In standard OpenCV that check is a debug assertion and is normally absent in release builds, so do not rely on it.
- The README links a Notion page, described as last year's detailed tutorial on the subject. It was not opened for this note.
- No license is stated, so ask the team before reusing the text or code. The repository was created 2025-10-15 and last changed 2025-10-18.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
