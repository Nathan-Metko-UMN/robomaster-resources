# LabelRoboMaster: four-corner armor plate labeling tool, Jiaoloong (SJTU), 2021

<!-- source: https://github.com/xinyang-go/LabelRoboMaster -->
<!-- section: vision/datasets -->
<!-- about: Qt5 and OpenCV desktop tool that labels the 4 corners, light color and sticker of armor plates, with model pre-labeling and TXT output in 36 classes. -->

Desktop app for building auto-aim training datasets. The user marks the 4 corner points of each armor plate in an image, plus its light color and sticker type. A bundled model can pre-label images. It is usable, but the README calls this branch in development and recommends the release downloads.

[Repository](https://github.com/xinyang-go/LabelRoboMaster) · C++ · Jiaoloong (Shanghai Jiao Tong University) · 2021 · license: MIT · last change 2021-11-16

## What you need

- Qt 5.12 or 5.15 (both compiled successfully; older versions untested)
- OpenCV (version not stated)
- Optional: OpenVINO SDK with its bundled OpenCV, for int8 acceleration
- CMake and a C++ compiler
- Images in jpg, jpeg or png format

## Build and run

1. Download the software or source from the GitHub releases, as the README advises, or build the current branch with the next step.
2. Build: `mkdir build`, `cd build`, `cmake ..`, `make`.
3. Click `Open Directory` and choose the image folder. The app finds all jpg, jpeg and png files in it.
4. Click `Smart` to pre-label the current image, or `Add Label` to mark one armor plate by hand.
5. For a manual label, click the light bar ends in this order: left top, left bottom, right bottom, right top.
6. Double-click the target entry at the upper right to set its class. Adjust the 4 points until the overlaid standard plate edge matches the plate in the image.
7. Click `Save` or tick `Auto Save`. Right-drag pans, the wheel zooms, a right double-click resets the view, and `Stay Position` keeps the view between images.
8. To interpolate a box: press `I` on the image that needs it, select a box on the previous image, press `I`, select the second box, then press `I` again to return and insert the result.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xinyang-go/LabelRoboMaster/blob/main/README.md) | Usage, class table and label format, in Chinese |
| [`CMakeLists.txt`](https://github.com/xinyang-go/LabelRoboMaster/blob/main/CMakeLists.txt) | CMake build file |
| [`main.cpp`](https://github.com/xinyang-go/LabelRoboMaster/blob/main/main.cpp) | Program entry point |
| [`mainwindow.cpp`](https://github.com/xinyang-go/LabelRoboMaster/blob/main/mainwindow.cpp) | Main window code; layout is in mainwindow.ui |
| [`drawonpic.cpp`](https://github.com/xinyang-go/LabelRoboMaster/blob/main/drawonpic.cpp) | By its name, drawing and point selection on the image |
| [`labeldialog.cpp`](https://github.com/xinyang-go/LabelRoboMaster/blob/main/labeldialog.cpp) | By its name, the dialog for choosing a target class; layout is in labeldialog.ui |
| [`model.cpp`](https://github.com/xinyang-go/LabelRoboMaster/blob/main/model.cpp) | By its name, the pre-labeling model code; header is model.hpp |
| [`resource/`](https://github.com/xinyang-go/LabelRoboMaster/tree/main/resource) | Resource files; contents not listed |
| [`scripts/`](https://github.com/xinyang-go/LabelRoboMaster/tree/main/scripts) | Scripts; contents not listed |

## Good to know

- Labels are saved beside each image as a .txt file with the same base name. Each line is one target with 9 space-separated numbers: class ID, then x y for top left, bottom left, bottom right, top right. x is divided by image width, y by image height.
- There are 36 classes. ID = color offset + sticker index. Offsets: blue 0, red 9, unlit 18, purple 27. Sticker index: sentry 0, numbers 1 to 5 are 1 to 5, outpost 6, base 7, base large armor 8.
- Four corners are stored instead of a bounding box because a plain box makes single-camera distance estimation difficult.
- Known bug: image file names must not contain extra dots. The program treats everything after the first dot as the file extension.
- New target types require source code changes and a rebuild.
- The overlaid standard plate assumes an image without lens distortion. Undistort the images first if label accuracy matters.
- Pre-labeling works without OpenVINO but is slower, and int8 acceleration is then unavailable. The model is now in ONNX format, which replaced a version-sensitive OpenVINO model.
- One click can label all images automatically, but the run cannot be stopped midway or resumed. The README gives no accuracy or speed figures.
- The light bar corner definition was refined at some point, and no script exists to convert older label files. MIT license; last change 2021-11-16, so check the classes against current armor stickers.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
