# Opencv-Learning: OpenCV lessons and armor plate detection exercises in Python (2025-2026)

<!-- source: https://github.com/mc260/Opencv-Learning -->
<!-- section: vision/tutorials -->
<!-- about: Seven OpenCV lessons in Python and weekly exercises that build an armor plate detector, from HSV filtering to a 6-state Kalman tracker, with test videos. -->

Personal study repository by GitHub user mc260: seven basic OpenCV lessons, then weekly training projects of a group called ICBK that build a classical armor plate detector and a Kalman tracker. It is teaching code for images and video files, not a complete auto-aim system for a robot.

[Repository](https://github.com/mc260/Opencv-Learning) · Python · license: MIT · last change 2026-07-04

## What you need

- Python 3.8 or later (the conda example uses 3.10)
- `opencv-python` 4.8.0 or later
- `numpy` 1.24.0 or later
- Webcam, only for the live capture script in Lesson 1; Linux may need `v4l-utils` and access to `/dev/video0`
- C++ example only: C++20 compiler (GCC 11+, Clang 14+ or MSVC 2022+)
- C++ example only: CMake 3.4+ and OpenCV 4.x

## Build and run

1. Clone: `git clone https://github.com/mc260/Opencv-Learning.git`, then `cd Opencv-Learning`.
2. Optional: create an environment with `python -m venv venv` and activate it (`source venv/bin/activate`, or `venv\Scripts\activate` on Windows).
3. Install the packages: `pip install -r requirements.txt`.
4. Work through the scripts in `Lesson 1/` to `Lesson 7/` in order. Each script is described as runnable on its own.
5. Run `HSVfinding.py` from a weekly project folder and move the sliders to find the HSV range of your light bars.
6. Run the weekly projects in order: weeks 2, 3, 4, 5, then 12 (`mian.py` for images, `mian_video.py` for video). Week 13 is a separate topic.
7. C++ example on Ubuntu: `sudo apt install build-essential cmake libopencv-dev`, then in `C++_Version` run `mkdir build && cd build`, `cmake ..`, `make`, `./C___Version`.
8. C++ example on Windows: from the build folder run `cmake .. -DOpenCV_DIR="C:/opencv/build"` with your own OpenCV path, then `cmake --build .`.

## Where things are

| Path | What is there |
|---|---|
| Lesson 1/ to Lesson 7/ | Short scripts on image and video I/O, crop and resize, color spaces, blur, thresholds, Canny edges, and drawing; most have Chinese theory notes |
| Week 2 folder (Chinese name) | `HSVfinding.py`, the slider tool for HSV ranges, plus a color filter script |
| Week 3 folder (Chinese name) | Detector v1.0 for images and video, a log of problems and fixes, and test videos |
| Week 4 folder (Chinese name) | Detector v2.0 and v3.0 with stricter contour filters and light bar pairing, plus a video version |
| Week 5 folder (Chinese name) | Most developed detector: one script of about 7.6 KB that merges HSV and brightness threshold masks; test videos |
| Week 12 folder (Chinese name) | Kalman tracking: `kalmanfilter.py`, `box.py`, `mian.py` (images), `mian_video.py` (video) |
| Week 13 folder (Chinese name) | `train.py`, a NumPy-only neural network for handwritten digits, with `data/mnist.npz` (about 11.5 MB) |
| [`C++_Version/`](https://github.com/mc260/Opencv-Learning/tree/master/C%2B%2B_Version) | Introductory OpenCV example in C++: `main.cpp` and `CMakeLists.txt` |
| [`requirements.txt`](https://github.com/mc260/Opencv-Learning/blob/master/requirements.txt) | Python package list |

## Good to know

- Detection chain: color mask, morphology, contours, geometric filters, light bar pairing, bounding box. v3.0 pairs bars by similar tilt, a height ratio of 0.7 to 1.3, and horizontal spacing.
- Week 5 joins the HSV and threshold masks with a bitwise OR to reduce missed detections. The README also claims an intersection removes background noise, which contradicts the OR, so check the code.
- The Kalman filter wraps `cv2.KalmanFilter` with 6 states (x, y, velocity, acceleration) and 2 measurements (x, y of the plate center in the image, not a 3D position). When a detection is missed, the predicted position keeps the track going.
- The README describes no plate number recognition, distance or pose estimate, trajectory calculation, or serial link to an embedded controller. A robot would need all of these added.
- HSV ranges change with lighting and must be tuned again at the venue. The author lists extreme light as a weakness up to v3.0 and says week 5 speed can still be improved.
- No accuracy, frame rate or latency figures are given, and no camera model or onboard computer is named.
- README and theory notes are in Chinese, and many script names contain Chinese characters. The entry scripts of week 12 are really spelled `mian`, not `main`.
- The week 13 network has 784 inputs, 20 hidden units and 10 outputs. It is trained on MNIST digits and is not connected to the armor plate detector.
- MIT license: reuse and modification are allowed if the copyright and license notice is kept.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
