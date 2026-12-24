# robomaster-homework2: C++/OpenCV vision training homework (rotation fit, power rune tracking)

<!-- source: https://github.com/openonelight/robomaster-homework2 -->
<!-- section: vision/energy-rune -->
<!-- about: C++ and OpenCV training homework that fits a rotating target's angle curve and tracks small and large power rune targets, with test videos and results included. -->

Three C++ programs answering a RoboMaster vision training assignment: basic image processing, fitting the angle curve of a rotating target, and tracking small and large power rune targets in recorded video. Outputs for all three tasks are included. It is offline coursework, not robot code; the team is not named.

[Repository](https://github.com/openonelight/robomaster-homework2) · C++ · license: not stated · last change 2026-09-26

## What you need

- C++17 compiler; tested with Visual Studio 2022 MSVC 19.44, x64
- Windows SDK 10.0.26100.0
- CMake (3.31.6-msvc6, bundled with Visual Studio)
- OpenCV 4.12.0 official Windows C++ package, unpacked in `.deps/opencv/`
- Linux alternative (untested): `build-essential`, `cmake`, `libopencv-dev`
- Graphical desktop for `task1` and `task2` on Linux
- No Eigen or Ceres required

## Build and run

1. Install Visual Studio 2022 with the C++ desktop tools and CMake support. Unpack `opencv-4.12.0-windows.exe` so that `.deps/opencv/build/OpenCVConfig.cmake` exists.
2. Build from the project root in PowerShell: `powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\build-windows.ps1`
3. Check the OpenCV setup: `powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\check-windows.ps1 -Gui`
4. Add the OpenCV DLLs to the path: `$env:PATH = "$PWD\.deps\opencv\build\x64\vc16\bin;$env:PATH"`
5. Image processing: `.\build\Release\task1.exe`. Click an image window and press a letter key to exit.
6. Rotation fit: `.\build\Release\task2.exe`. Let the video finish. Add `--fit-only` to refit from the saved CSV without processing the video.
7. Power rune: `.\build\Release\task3.exe resources/task_3.mp4 --no-preview` (small) or `resources/task_4.mp4` (large). Omit `--no-preview` to watch; space pauses, Esc stops early.
8. Linux (untested): install the packages, run `cmake -S . -B build` and `cmake --build build -j4`, then `./build/task3 resources/task_3.mp4 --no-preview` from the project root. Do not copy the Windows `build/` folder.

## Where things are

| Path | What is there |
|---|---|
| `src/task3_windmill/` | Power rune detection and tracking source |
| `config/tracking.md` | Rules for keeping a target's identity and reselecting targets |
| `config/r_center_template.png` | Template image of the R mark, listed as a file that must not be left out |
| `result/task3_tracking_result.md` | Power rune method, parameters, results and limits |
| `result/task3_windmill/` | Annotated videos, per-frame `tracking_log.csv` and `run_summary.md` for each input |
| `src/task2_fit/` | `main.cpp` detects and saves, `angle_fit.hpp` solves parameters, `fit_output.hpp` draws plots |
| `result/task2_fit_result.md` | Fit model, parameters, errors and method |
| `result/task2_fit/` | Observations CSV, annotated video, fit, angular velocity and residual plots |
| `src/task1_image/main.cpp` | Filtering, HSV red mask, morphology, contours and drawing |
| [`resources/`](https://github.com/openonelight/robomaster-homework2/tree/main/resources) | Test image and the three input videos |
| [`scripts/`](https://github.com/openonelight/robomaster-homework2/tree/main/scripts) | Windows build and environment check scripts |
| [`CMakeLists.txt`](https://github.com/openonelight/robomaster-homework2/blob/main/CMakeLists.txt) | Root build file with targets `task1`, `task2` and `task3` |

## Good to know

- Task 2 fits 1440 observations from a synthetic 960x720, 60 FPS video with an angle RMSE of about 0.00234 rad. The residuals still show a regular pattern whose cause is not identified.
- Task 3 inputs are 1440x1080 at 30 FPS: 796 frames of the small power rune with at most one valid target, and 1800 frames of the large one with at most two.
- Task 3 overlay colors: green for the R mark, yellow for the selected target and its link line, gray for other candidates. It also shows the target ID and detected/lost state.
- No accuracy figure is given for power rune detection; the README warns that detection counts are not accuracy. Limits are described in `result/task3_tracking_result.md`.
- Task 3 does not claim angular velocity fitting or short-term prediction, which the assignment did not require. The README describes no camera input, ballistics or gimbal control, so auto-aim use would need those added.
- Task 1 finds red with two HSV ranges, H 0-10 and 170-179 with S and V from 100 to 255, and keeps contours of at least 5000 px². These values were set for one 6000x4000 tulip photo.
- The Linux steps have not been tested, and video encoding there needs to be checked again.
- OpenCV binaries and build output are excluded from the repository, so a new Windows machine must download OpenCV separately.
- No license is stated. The README is in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
