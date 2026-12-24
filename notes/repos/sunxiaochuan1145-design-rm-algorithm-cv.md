# rm-algorithm-cv: vision training notes, from light bars to armor plate detection

<!-- source: https://github.com/sunxiaochuan1145-design/rm-algorithm-cv -->
<!-- section: vision/tutorials -->
<!-- about: A trainee's Chinese notes and small C++ and NumPy programs for detecting light bars and pairing them into armor plates, with later lessons on camera capture and armor plate detection. -->

One trainee's notes, exercise code and results from a RoboMaster team's algorithm course. The README covers lecture 1: finding light bars in one image and pairing them into armor plate candidates. Team not named. It is study material, not a complete auto-aim system.

[Repository](https://github.com/sunxiaochuan1145-design/rm-algorithm-cv) · C++ · license: not stated · last change 2026-12-11

## What you need

- C++ version: Ubuntu 22.04, g++ with C++17, CMake 3.16 or newer
- C++ version: OpenCV 4.x development package (`libopencv-dev`)
- Python version: `numpy` and `Pillow` only, no OpenCV; the author ran it on Windows
- ROS 2 Humble is part of the course environment setup
- Hikrobot camera for the later ROS 2 detector, per the library index entry

## Build and run

1. Python: generate the synthetic test image (fixed random seed) with `python code/make_demo_image.py`.
2. Python: run detection with `python code/light_bar_detect.py --image code/demo_board.png --out results`.
3. C++: install OpenCV, for example `sudo apt install libopencv-dev`.
4. C++: build with `cd code && mkdir -p build && cd build && cmake .. && make -j`.
5. C++: from `code/build`, run `./light_bar_detect ../demo_board.png ../results`. That output path is `code/results`, not the top-level `results/`.
6. Check the stage images `01_gray.png` to `05_detected.png` and `run_log.txt` in the output folder; the log gives rejection reasons and pairing values for tuning.

## Where things are

| Path | What is there |
|---|---|
| `code/light_bar_detect.cpp` | Light bar detection and pairing in C++17 with OpenCV |
| `code/light_bar_detect.py` | Same pipeline written by hand in NumPy and Pillow |
| `code/make_demo_image.py` | Generates the synthetic test image `code/demo_board.png` |
| `code/CMakeLists.txt` | Build script for the C++ program |
| `notes/01-computer-vision.md` | Full lecture 1 notes, including the author's open questions |
| `docs/00-environment.md` | Setup and check commands for C++, CMake, git, OpenCV and ROS 2 Humble |
| [`results/`](https://github.com/sunxiaochuan1145-design/rm-algorithm-cv/tree/main/results) | Output image of each stage and the run log |

## Good to know

- Pipeline: red minus blue score, threshold, 3x3 closing, outer contours, `minAreaRect`, light bar filter, pairing. Corners 0-3 are top left, top right, bottom right, bottom left: light bar axis ends, not plate corners. No pose solving or tracking.
- Code thresholds: R-B > 90 and R > 100, area >= 20, aspect ratio >= 2, tilt <= 35 deg. Pairing: length ratio <= 1.5, height difference ratio <= 0.35, spacing ratio 0.8 to 3.2, angle <= 15 deg.
- The lecture notes use a color difference threshold of 60 while the code uses 90. At 140, only 125 of the first 300 frames gave a candidate, so retune for your camera and exposure.
- Closing is used because saturated light bars leave a hollow outline about 2 px wide. Opening split one bar into 32 px and 19 px pieces and broke the pairing.
- The README result is one synthetic image: both armor plates found, a white lamp and a red reflection rejected. It gives no accuracy figure on real match footage.
- Known failure: frame 668 of the Red_5000 footage is rejected by the 0.35 height difference limit. Raising it to 0.5 recovers the frame but admits more wrong pairs.
- The documented rule is for red targets. For blue, the notes say to use B-R instead.
- Three more folders with Chinese names hold a lecture 2 Hello World, lecture 3 on camera capture and image processing, and lecture 3 part 2 on armor plate detection. The README does not describe them or how to build them.
- The library index lists a ROS 2 detector at 1.6 ms per frame at 640x480 and a YOLOv8n-pose write-up at 30 ms on CPU. The README does not mention either. No license is stated, and notes are in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
