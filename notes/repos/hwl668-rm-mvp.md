# armor_vision (rm-mvp): classical OpenCV armor plate detection and PnP teaching pipeline

<!-- source: https://github.com/hwl668/rm-mvp -->
<!-- section: vision/armor-detection -->
<!-- about: Teaching-level C++ and OpenCV pipeline that detects armor plates by light bars and solves their pose with PnP, with sample video and unit test. -->

C++ teaching project by GitHub user hwl668 that finds RoboMaster armor plates in video and computes their position in meters. It uses classical image processing and no neural network. Detection and PnP work on the sample video; number recognition, tracking and firing logic are not built.

[Repository](https://github.com/hwl668/rm-mvp) · C++ · license: MIT · last change 2026-10-05

## What you need

- Linux, WSL, macOS or Windows
- C++17 compiler (`build-essential` on Linux; Visual Studio 2019 or newer on Windows)
- CMake
- OpenCV (indexed as OpenCV 4; `libopencv-dev` on Linux)
- yaml-cpp (`libyaml-cpp-dev` on Linux)
- WSLg or an X server for the preview window under WSL
- Camera is optional: a sample video is included

## Build and run

1. Install dependencies on Debian or Ubuntu: `sudo apt install build-essential cmake libopencv-dev libyaml-cpp-dev`
2. Build: `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release`, then `cmake --build build -j"$(nproc)"`
3. On Windows, point `CMAKE_PREFIX_PATH` at the OpenCV build directory, supply yaml-cpp, and build with `cmake --build build --config Release`
4. Optional test: `cd build && ctest --output-on-failure && cd ..`. Run the other commands from the repository root
5. Preview: `./build/armor_vision [source]`. Default source is `data/videos/arm.avi`, played in a loop; `0` selects a camera
6. Preview keys: ESC quits, P pauses, R reloads `config/params.yaml` without a restart, S saves the current frame and color mask
7. Batch run without a window: `./build/armor_vision data/videos/arm.avi --headless --output output --stride 10`. `--stride 10` saves every 10th annotated frame
8. For your own camera, set `K`, `dist` and `calib_*` in `config/camera.yaml`, then tune the thresholds in `config/params.yaml`

## Where things are

| Path | What is there |
|---|---|
| `config/camera.yaml` | Camera matrix, distortion coefficients and calibration resolution |
| `config/params.yaml` | HSV color ranges, light bar and pairing thresholds, corner extension, PnP limits, armor plate size |
| `src/main.cpp` | Main program: preview window and headless batch mode |
| `src/color_selector.cpp` | Red and blue HSV masks and automatic team color choice |
| `src/lightbar_detector.cpp` | Thresholding, contour extraction, light bar filtering and endpoints |
| `src/pairing.cpp` | Geometric filters and weighted score for matching two light bars |
| `src/plate_corners.cpp` | Builds the four armor plate corners from a light bar pair |
| `src/pnp_solver.cpp` | IPPE pose solver with RANSAC (AP3P) fallback and reprojection check |
| `include/armor/` | Eight module headers |
| `tests/test_pnp.cpp` | PnP unit test that needs no video or window |
| [`tools/`](https://github.com/hwl668/rm-mvp/tree/main/tools) | Step-by-step debug programs `step2_main`, `step3_main`, `step4_main`, plus `probe_input` for video and camera parameters |
| `data/videos/arm.avi` | Sample video: 100 frames, 720x540 at 25 fps |

## Good to know

- Author's result on the sample video: pose solved in 97 of 100 frames, mean reprojection error 0.442 px, mean distance 1.241 m. The 3 failures occur while the target turns or is nearly occluded. This is one short clip, with no ground-truth distance check described.
- Speed claims differ: the README says under 1 ms per frame, but its batch log shows 67.8 fps, about 15 ms per frame. The log also reports 100 saved images, although `--stride 10` should save about 10. The test computer is not named.
- Pairs that fail the geometry check are drawn in orange as `fallback` and get no pose. If the light bar thresholds are too strict, the program loosens them and retries.
- The unit test sets these limits: without noise, under 1 mm and 0.1 degree error; with 0.5 px noise, under 5 cm position error. It also covers coincident corners and intrinsics scaling.
- The configured plate size is 130 x 50 mm. The roadmap lists 0.135 m and 0.230 m plates, and telling them apart is not implemented. Check this size against your target, because a wrong size gives a wrong distance.
- Not implemented, listed as roadmap: number recognition, EKF filtering, a camera calibration script, and firing decisions with rotation speed prediction. You need another tool to calibrate your camera.
- The README describes no gimbal control, serial link to an embedded controller, ROS interface or trajectory compensation. Treat it as a learning base, not a complete auto-aim system.
- Camera intrinsics scale automatically when the input resolution differs from the calibration resolution. A different camera or lens still needs its own calibration.
- MIT license. The README says the structure follows the style of Southeast University's open-source project, simplified for teaching. The author's own team and season are not stated.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
