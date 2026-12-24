# LabelMaster 1.3.6: armor, power rune and ore keypoint labeling (Nangong Xiaoying, 2023)

<!-- source: https://github.com/Astropiper/LabelRoboMaster -->
<!-- section: vision/datasets -->
<!-- about: Qt/OpenCV tool for labeling armor, power rune, ore and exchange station keypoints, with auto-label, interpolation and written armor labeling rules. -->

Qt/OpenCV desktop program for labeling keypoints on armor plates, power runes, ore and the exchange station to train auto-aim and engineer vision models. Built by team Nangong Xiaoying on SJTU's LabelRoboMaster. Usable tool with a full Chinese manual, including armor labeling rules.

[Repository](https://github.com/Astropiper/LabelRoboMaster) · C++ · 2023 · license: MIT (stated on the later copy) · last change 2023-12-18 · **[Code tour](../code-tours/astropiper-labelrobomaster.md)**

## What you need

- Linux PC; guide written for Ubuntu 20.04
- OpenCV 4.5.4 (install steps not given)
- Qt: guide names 6.4.3, but its install steps use Qt 5 from apt or Qt 5.15.2 Desktop gcc 64-bit
- Qt SVG: `libqt5svg5-dev`
- OpenGL: `libgl1-mesa-dev`, `libglu1-mesa-dev`, `freeglut3-dev`
- Build tools: git, cmake, `build-essential`
- Windows also supported by a CI workflow and publish script; no written build steps

## Build and run

1. Install Qt 5 on Ubuntu 20.04: `sudo apt install qt5-default libqt5svg5-dev`. This route needs no `CMakeLists.txt` edit.
2. Install the rest: `sudo apt install libgl1-mesa-dev libglu1-mesa-dev freeglut3-dev git build-essential cmake-qt-gui`, then install OpenCV yourself.
3. Only if you used the Qt online installer: add `set(CMAKE_PREFIX_PATH "<Qt dir>/<version>/gcc_64")` at line 8 of `CMakeLists.txt`.
4. Clone the repository, then in its root run `mkdir build && cd build && cmake .. && make`.
5. Start with `./LabelRoboMaster`. Optional arguments: a folder or image path, then a mode number (listed near line 14 of `drawonpic.h`).
6. Choose the labeling mode at the top left before opening a dataset with O; the wrong mode can misread the labels.
7. Press Space to auto-label or A to add a target, click the 4 armor points in order, double-click the target in the list to set its class, then drag points until the template fits.
8. Save with Ctrl+S, or tick auto-save, which only acts when you change image with Q (previous) or E (next).

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Astropiper/LabelRoboMaster/blob/main/README.md) | Chinese manual: labeling rules with example images, shortcuts, build guide, label format, developer notes |
| [`CMakeLists.txt`](https://github.com/Astropiper/LabelRoboMaster/blob/main/CMakeLists.txt) | Build configuration; the Qt path goes here if needed |
| [`drawonpic.h`](https://github.com/Astropiper/LabelRoboMaster/blob/main/drawonpic.h) | Labeling mode list (`LabelMode`), near line 14 |
| [`drawonpic.cpp`](https://github.com/Astropiper/LabelRoboMaster/blob/main/drawonpic.cpp) | Implementation of the image labeling area |
| [`model.cpp`](https://github.com/Astropiper/LabelRoboMaster/blob/main/model.cpp) | Model code; likely the auto-label inference, judging by the file name |
| [`resource/model-opt.onnx`](https://github.com/Astropiper/LabelRoboMaster/blob/main/resource/model-opt.onnx) | Bundled ONNX model |
| [`resource/model-opt-int8.xml`](https://github.com/Astropiper/LabelRoboMaster/blob/main/resource/model-opt-int8.xml) | Bundled model description, int8 by its name |
| [`labeldialog.cpp`](https://github.com/Astropiper/LabelRoboMaster/blob/main/labeldialog.cpp) | Class names shown in the target list and the class edit dialog |
| [`configuredialog.ui`](https://github.com/Astropiper/LabelRoboMaster/blob/main/configuredialog.ui) | Limits for point snap distance and brightness factor |
| [`mainwindow.ui`](https://github.com/Astropiper/LabelRoboMaster/blob/main/mainwindow.ui) | Main window layout, including the mode selector |
| [`resource.qrc`](https://github.com/Astropiper/LabelRoboMaster/blob/main/resource.qrc) | Resource list; new SVG templates are registered here |
| [`.github/workflows/`](https://github.com/Astropiper/LabelRoboMaster/tree/main/.github/workflows) | Automated workflows for Ubuntu and Windows |

## Good to know

- Label format: one `.txt` per image with the same name, one target per line: normalized x y of each point, then class ID, then color ID. The points come first, so a loader that expects the class first needs a conversion.
- Armor class IDs: 0 sentry, 1 to 5 robot numbers, 6 outpost, 7 base small armor, 8 base large armor, 9 to 11 balancing infantry 3 to 5. Color IDs: 0 blue, 1 red, 2 off, 3 purple.
- Modes: armor, power rune with 5 points (no template), power rune with 4 points (its armor plate), and engineer (ore and exchange station). ID tables are given only for armor.
- Team rules for armor: label if under 30% is hidden, at least one light bar is 70% visible, the sticker is readable by eye and the plate is tilted less than 80 degrees from the image plane.
- Fit the template to the black/white edges of the sticker with the plate zoomed to fill the view, not to the light bars, which sit in a different plane and shift in side views.
- Parallel and parallelogram helpers are only aids: perspective and lens distortion mean the two sides are not truly parallel. Interpolated labels (key I) also need manual adjustment.
- Known problems: brightness (T) and histogram equalization (R) fail if the path has Chinese characters; the program may block keyboard input in other programs until closed; text can be too large on high-DPI Windows. Key 2 moves an image out of the dataset and cannot be undone.
- A custom mode needs edits to the mode list, window, resource file, SVG template points and class names. Each custom mode supports only two template sizes.
- MIT license. The README's clone command points to `MonthMoonBird/LabelRoboMaster`, not this repository. No auto-label accuracy is given, and no dataset is listed. Last change 2023-12-18, so check the classes against current rules.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
