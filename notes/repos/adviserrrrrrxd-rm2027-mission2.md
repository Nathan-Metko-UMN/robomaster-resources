# RM2027-MISSION2: armor plate PnP and 0.1 s motion prediction exercise (season 2027)

<!-- source: https://github.com/AdviserrrrrrXD/RM2027-MISSION2 -->
<!-- section: vision/tutorials -->
<!-- about: C++17/OpenCV 4 exercise that solves armor plate pose from four corners in recorded video and draws the predicted image position 0.1 s ahead. -->

A small C++17/OpenCV training exercise for auto-aim. It reads a recorded video, finds armor plates, solves each plate's 3D pose from four corners, and draws a red circle where the plate center should be 0.1 s later. It runs on video files only, with no robot link described. Team not stated.

[Repository](https://github.com/AdviserrrrrrXD/RM2027-MISSION2) · C++ · 2027 · license: not stated · last change 2026-12-21

## What you need

- C++17 compiler
- CMake 3.16 or newer
- OpenCV 4 including the calib3d module
- A 640x640 recorded video of armor plates (not in the repository)
- Display for the playback window

## Build and run

1. In the project root, configure: `cmake -B build -DCMAKE_BUILD_TYPE=Release`
2. Build: `make -C build -j4`
3. Run the checks: `./build/check_task2`. It prints OK if they pass.
4. Play a video: `./build/task2 path/to/video.avi`. Green box = detected plate, cyan dot = current center, red circle = predicted center. Space pauses or resumes, q or Esc quits.
5. Export the annotated video by adding an output name: `./build/task2 path/to/video.avi out.avi`. Existing files are not overwritten.
6. After editing a .cpp file, run `make -C build -j4` again and restart the program.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/AdviserrrrrrXD/RM2027-MISSION2/blob/main/README.md) | Chinese walkthrough of the build, the reading order, the PnP geometry and the prediction math |
| `src/task2.cpp` | Entry point: main, processFrame for each frame, and display for the drawn overlay |
| `src/pose.cpp` | solve: turns each detection into a 3D pose, or no value if it cannot be computed |
| `src/predict.cpp` | update: matches plates between frames, assigns IDs and drops lost targets |
| `include/detector.hpp` | Detection result type: four corners and color |
| `include/pose.hpp` | Pose type: center, translation, rotation and color |
| `include/predict.hpp` | Contains after, which extrapolates the position by a given time |
| `tests/check.cpp` | Synthetic checks: known depth, two moving plates with swapped input order, missed detections |
| [`CMakeLists.txt`](https://github.com/AdviserrrrrrXD/RM2027-MISSION2/blob/main/CMakeLists.txt) | Build file |
| [`three.png`](https://github.com/AdviserrrrrrXD/RM2027-MISSION2/blob/main/three.png) | Image the program loads from beside the executable; its purpose is not explained |

## Good to know

- The README gives fixed camera values: fx = fy = 1739 px, principal point (320, 320), zero distortion. Use your own calibration for another camera.
- The plate model is 0.135 m wide and 0.056 m high. Corner order is top left, top right, bottom right, bottom left; a wrong order affects the pose. PnP uses the planar IPPE method.
- Prediction is 2D in image pixels, not 3D. Speed is the slope of a line fitted to about the last 0.1 s of center points, so the first frame has no prediction.
- Tracking matches plates by color and expected position. A target unseen for more than 0.12 s is removed. Same-color plates that cross can swap IDs.
- The constant-speed model drifts during sharp turns, sudden acceleration or camera shake. Corner errors also make the plate orientation fluctuate.
- Pose output is X right, Y down, Z forward in meters. Rotation is a Rodrigues vector in radians, not Euler angles.
- The README gives no accuracy figures. It says the poses, predictions and multi_frames counters printed in the terminal do not measure accuracy.
- The README describes no live camera input, trajectory compensation or gimbal control. The detector is copied in from an earlier task 1, so that project is not needed to build.
- No license is stated. The repository was created and last changed on 2026-12-21.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
