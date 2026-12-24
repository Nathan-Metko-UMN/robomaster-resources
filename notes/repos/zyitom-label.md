# LabelMaster fork by Helios: armor plate four-point labeling tool, 2024

<!-- source: https://github.com/zyitom/label -->
<!-- section: vision/datasets -->
<!-- about: Qt and OpenCV tool for labeling armor plate keypoints, class and color, with model auto-labeling, power rune and ore modes, and a written labeling standard. -->

Desktop tool (Qt, OpenCV, C++) for labeling four keypoints, class and color of armor plates in images. It also has power rune and engineer ore modes. This fork, signed Helios, adds model-based auto-labeling with classical vision correction, undo and a resizable window to LabelMaster 1.3.6.

[Repository](https://github.com/zyitom/label) · C++ · 2024 · license: MIT · last change 2024-10-16

## What you need

- Linux; the guide was written for Ubuntu 20.04
- Qt 6.4.3 is named as the guide's setup, but its install steps use Qt 5 (`qt5-default` or 5.15.2 Desktop gcc 64-bit)
- Qt SVG: `libqt5svg5-dev`
- OpenCV 4.5.4 (no install steps given)
- OpenGL packages: `libgl1-mesa-dev`, `libglu1-mesa-dev`, `freeglut3-dev`
- Build tools: `git`, `cmake-qt-gui`, `build-essential`

## Build and run

1. Install Qt with `sudo apt install qt5-default` and `sudo apt install libqt5svg5-dev`. This route needs no `CMakeLists.txt` edit.
2. Install the OpenGL and build packages with apt, and install OpenCV yourself.
3. Clone this fork: `git clone https://github.com/zyitom/label`. The README's clone command points to a different repository, `MonthMoonBird/LabelRoboMaster`.
4. If you used the Qt online installer instead, add `set(CMAKE_PREFIX_PATH "<Qt dir>/<version>/gcc_64")` near line 8 of `CMakeLists.txt`.
5. Build in the source folder: `mkdir build`, `cd build`, `cmake ..`, `make`.
6. Start `./LabelRoboMaster`. Optional arguments: an image or folder path, then a mode number defined near line 14 of `drawonpic.h`.
7. Pick the labeling mode at the top left before opening a dataset with O. The wrong mode can misread the data.
8. Press Space to auto-label or A to add a target, click the 4 points in order, drag them to fit the template, press D to change class, Ctrl+S to save, E for the next image.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/zyitom/label/blob/main/README.md) | Chinese guide: labeling standard with good and bad examples, shortcuts, build steps, label format, developer notes |
| [`CMakeLists.txt`](https://github.com/zyitom/label/blob/main/CMakeLists.txt) | Build setup; place to set the Qt path |
| [`config.yaml`](https://github.com/zyitom/label/blob/main/config.yaml) | Configuration file; its contents are not described in the README |
| [`drawonpic.h`](https://github.com/zyitom/label/blob/main/drawonpic.h) | Labeling mode list (`LabelMode`) near line 14 |
| [`drawonpic.cpp`](https://github.com/zyitom/label/blob/main/drawonpic.cpp) | Source for the `Drawonpic` class, the image labeling canvas |
| [`labeldialog.cpp`](https://github.com/zyitom/label/blob/main/labeldialog.cpp) | Class names shown in the target list and the class-change dialog |
| [`configure.cpp`](https://github.com/zyitom/label/blob/main/configure.cpp) | Loading and saving of user settings |
| [`configuredialog.ui`](https://github.com/zyitom/label/blob/main/configuredialog.ui) | Limits for point snap distance and brightness factor |
| [`Traditional.cpp`](https://github.com/zyitom/label/blob/main/Traditional.cpp) | By its name, the classical vision step that corrects class and color |
| [`model.cpp`](https://github.com/zyitom/label/blob/main/model.cpp) | By its name, model inference; see also `yolox.cpp`, `yolov5_smart.cpp`, `yolox_smart.cpp` |
| [`resource/`](https://github.com/zyitom/label/tree/main/resource) | Resource files; `resource.qrc` lists the SVG templates |
| [`scripts/`](https://github.com/zyitom/label/tree/main/scripts) | Scripts; purpose not described in the README |

## Good to know

- Each image gets a `.txt` file of the same name, one target per line: normalized x y of each point in click order, then class ID, then color ID. Your training code must accept this order.
- Class IDs: 0 sentry, 1 to 5 robot numbers, 6 outpost, 7 base small plate, 8 base large plate, 9 to 11 balancing infantry 3 to 5. Color IDs: 0 blue, 1 red, 2 off, 3 purple.
- Labeling standard: label plates less than 30% hidden, with at least one light bar 70% visible, a readable sticker and a tilt under 80 degrees.
- Zoom until the plate fills the canvas, then fit the green template lines to the black and white sticker edges. The 4 points sit directly above and below the corners of the sticker's side notches, not always on the light bars.
- Do not leave the parallel or parallelogram modes on: perspective and lens distortion mean the two sides are not truly parallel. Interpolated labels also need manual adjustment.
- Auto-labeling uses the SJTU tool's model. V runs classical vision for class and color on targets you add by hand. A model selector was added to check Helios 2024 detector models. The README does not explain model file formats.
- D then Enter deletes the target unless you changed its class or color. Undo is short and is lost when you change image. T (brightness) and R (equalization) fail if the path has Chinese characters. If you cannot type while the program is running, close it.
- Autosave, if ticked, works only when you change image with Q or E. The author reports once labeling 600 images in one hour. No accuracy figures are given for auto-labeling.
- MIT license. Based on SJTU's `xinyang-go/LabelRoboMaster`. Last change October 2024. The README explains how to add a custom mode with an SVG template, limited to two template sizes per mode.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
