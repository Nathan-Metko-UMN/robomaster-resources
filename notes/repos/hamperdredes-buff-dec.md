# BUFF_DEC: power rune detection with OpenCV and an SVM, season 2019, team not known

<!-- source: https://github.com/HamPerdredes/BUFF_DEC -->
<!-- section: vision/energy-rune -->
<!-- about: C++ and OpenCV program from 2019 that finds the power rune plate to hit in a video, using color filtering, an SVM blade classifier and a Kalman filter for missed frames. -->

C++ program that finds the power rune in a video file and marks the center of the armor plate that must be hit. It uses classic image processing plus a trained SVM classifier. The README covers detection only, with no mention of a live camera, gimbal control or aiming.

[Repository](https://github.com/HamPerdredes/BUFF_DEC) · C++ · 2019 · license: not stated · last change 2019-08-25

## What you need

- C++ compiler and CMake (a `CMakeLists.txt` is present; versions not stated)
- OpenCV (version not stated)
- A recorded video of the power rune as input

## Build and run

1. Build with the top-level `CMakeLists.txt`. The README gives no build commands.
2. Start the BUFF program with two arguments: the absolute path of the video, then the rune color, `red` or `blue`.
3. Tune for your footage: the two binarization thresholds, the dilation and erosion kernel sizes, and the contour area limits.
4. To retrain the SVM, set the BUFF parameter `is_save_data` to true to collect samples, label the data set in `data/` by hand, then run `./train`.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/HamPerdredes/BUFF_DEC/blob/master/readme.md) | Chinese description of the detection steps, the two arguments and retraining |
| [`main.cpp`](https://github.com/HamPerdredes/BUFF_DEC/blob/master/main.cpp) | Main source file at the top level |
| [`src/`](https://github.com/HamPerdredes/BUFF_DEC/tree/master/src) | Source folder; contents not listed |
| [`include/`](https://github.com/HamPerdredes/BUFF_DEC/tree/master/include) | Header folder; contents not listed |
| [`train_svm.cpp`](https://github.com/HamPerdredes/BUFF_DEC/blob/master/train_svm.cpp) | SVM training source, by its name |
| [`train`](https://github.com/HamPerdredes/BUFF_DEC/blob/master/train) | Program the README runs as `./train` to retrain the SVM |
| [`svm_trained.xml`](https://github.com/HamPerdredes/BUFF_DEC/blob/master/svm_trained.xml) | Trained SVM model file, by its name |
| [`svm_model/`](https://github.com/HamPerdredes/BUFF_DEC/tree/master/svm_model) | SVM model folder, by its name; contents not listed |
| [`data/`](https://github.com/HamPerdredes/BUFF_DEC/tree/master/data) | Data set for SVM training, labeled by hand |
| [`video/`](https://github.com/HamPerdredes/BUFF_DEC/tree/master/video) | Video folder, by its name; contents not listed |
| [`Li_shouran_work/`](https://github.com/HamPerdredes/BUFF_DEC/tree/master/Li_shouran_work) | Not explained in the README; contents not listed |
| [`CMakeLists.txt`](https://github.com/HamPerdredes/BUFF_DEC/blob/master/CMakeLists.txt) | CMake build file |

## Good to know

- Preprocessing subtracts the U and V channels to bring out red or blue, applies two binarizations, dilates and combines them, then fills holes. Filled image minus unfilled image isolates the armor plates.
- Plate candidates are contours filtered by area and by the aspect ratio of their minimum bounding rectangle.
- The center R is filtered by area, aspect ratio and rotation angle. The line from it to a plate center must also be roughly perpendicular to the plate. If several pass, the largest contour wins, because field lights cause false hits.
- For each plate candidate, the matching blade is cropped from the binarized image, reshaped and passed to the SVM, which decides if it is the one to activate.
- A Kalman filter tracks the target plate center. Its prediction is trusted once it is within a threshold of the detection, and then replaces the detection in frames where no plate is found.
- The README does not describe lead prediction for the rotating rune, distance estimation, trajectory compensation or communication with an embedded controller.
- No accuracy, frame rate or test hardware is reported, and the README does not give the tuned parameter values.
- It was written for the 2019 power rune and last changed on 2019-08-25. Check the rune's appearance in the current rules before reuse; a different look would need new filter limits and SVM training.
- No license is stated, so reuse terms are unknown. Ask the author before copying code.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
