# RM_Vision_Architecture: whole-robot EKF armor plate tracking demo (C++/OpenCV)

<!-- source: https://github.com/322160/RM_Vision_Architecture -->
<!-- section: vision/prediction-ballistics -->
<!-- about: C++/OpenCV demo that detects armor plates in video and uses a whole-robot EKF to predict all four plate positions 0.1 s ahead. -->

Offline auto-aim vision demo that finds armor plates in recorded video, solves their pose, and tracks the whole target robot with an EKF to predict plate positions 0.1 s ahead. By GitHub user 322160, apparently as an assignment; team not stated. It covers vision only, with no described gimbal or shooter control.

[Repository](https://github.com/322160/RM_Vision_Architecture) · C++ · license: not stated · last change 2026-12-22

## What you need

- Linux or WSL (Ubuntu) with a graphical display
- g++ with C++14
- CMake 3.10 or newer
- OpenCV including `highgui` (version not stated)
- Input video: the author used 1440x1080 at 150 fps
- Camera intrinsics and distortion values for your own camera

## Build and run

1. Clone the repository and open its root folder.
2. Supply test videos. The README uses `001.avi` (moving target) and `002.avi` (spinning in place), but neither is in the top-level file list.
3. Run `cmake .`, then `make armor_car_app -j4`.
4. Run both videos with `bash run_final.sh`. CSV files, logs and screenshots go to `final/`.
5. For one video: `mkdir -p final/002_spin`, then `./armor_car_app 002.avi 0 final/002_spin/out_car_spin150.csv`. The second argument is reserved; use 0.
6. Keys while running: space pauses, `s` saves the full-resolution frame, `q` or Esc quits early and leaves the CSV incomplete.

## Where things are

| Path | What is there |
|---|---|
| `src/armor_car_demo.cpp` | Entry point of `armor_car_app`: video input, drawing, CSV output, self-scoring, hard-coded camera calibration |
| `include/ArmorCarEKF.h` | Interface of the whole-robot EKF, the core of the project |
| `src/ArmorCarEKF.cpp` | EKF update, plate matching, coasting through lost frames, 0.1 s prediction |
| `src/ArmorDetector.cpp` | HSV light-bar detection and pairing into armor plates |
| `src/ArmorPnp.cpp` | IPPE PnP pose solving, choice between the two solutions, reprojection checks |
| `src/armor_predict_demo.cpp` | Older single-plate tracking demo, kept for comparison |
| [`CMakeLists.txt`](https://github.com/322160/RM_Vision_Architecture/blob/main/CMakeLists.txt) | Build targets; `armor_car_app` is the main one, older assignment targets remain |
| [`run_final.sh`](https://github.com/322160/RM_Vision_Architecture/blob/main/run_final.sh) | Builds the app and runs both test videos |
| [`final/`](https://github.com/322160/RM_Vision_Architecture/tree/main/final) | Result folder; the README describes CSV files, logs and screenshots for both videos |

## Good to know

- The EKF state is robot center (x, z), its velocity, heading and angular rate. Four plates sit 90 degrees apart on a fixed 180 mm radius, so a plate change switches the index instead of restarting the track.
- Reported 0.1 s prediction error, spinning in place: mean 6.84 px, 95th percentile 14.18 px, mean IoU 0.757. Assuming the plate stays where it was gives 100.35 px.
- Reported 0.1 s prediction error, moving target: mean 10.56 px, 95th percentile 29.66 px, mean IoU 0.640. The stay-in-place baseline gives 86.62 px.
- Scores compare predictions with the program's own later detections, not hand-labeled truth, and cover only two videos. They do not show hit rate on a real robot.
- Processing takes about 7 ms per frame, nearly all of it detection. The computer used is not stated.
- Plate height is tracked per plate as an 11-frame median, because opposite pairs differed by about 51 mm on the test robot. The author says this cut center error from about 25 px to 7-10 px.
- To adapt it, change the camera calibration in `src/armor_car_demo.cpp`, the 180 mm radius, the 135x55 mm small-plate size, and the red and blue HSV thresholds. Large armor plates are not mentioned.
- The README describes no live camera input, number classification, trajectory compensation, or serial link to an embedded controller. These would have to be added for use on a robot.
- No license is stated, so reuse terms are unclear; ask the author before copying code. The repository dates from November to December 2026 and has 0 stars.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
