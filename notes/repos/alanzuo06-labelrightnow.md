# labelRightnow: armor plate labeling tool with model-assisted pre-labeling (2026)

<!-- source: https://github.com/AlanZuo06/labelRightnow -->
<!-- section: vision/datasets -->
<!-- about: Qt5 and OpenCV desktop tool for labeling armor plate corners, color and class, with CPU pre-labeling by a bundled ONNX model through OpenVINO. -->

Desktop program for building armor plate datasets for auto-aim. It records 4 corner points, light color and sticker class per plate, and a bundled ONNX model can pre-label images. Modified by AlanZuo06 from the Shanghai Jiao Tong University tool LabelRoboMaster. Team not stated.

[Repository](https://github.com/AlanZuo06/labelRightnow) · C++ · 2026 · license: MIT · last change 2026-07-20

## What you need

- Qt 5, including the SVG module (`qtbase5-dev`, `libqt5svg5-dev`)
- OpenCV 4 with `core`, `dnn`, `imgcodecs`, `imgproc`
- OpenVINO Runtime 2025.4
- CMake 3.16 or newer
- C++17 compiler
- CPU only for inference
- Linux with apt for the documented setup; `vcpkg.json` lists the Windows C++ dependencies

## Build and run

1. Install Qt: `sudo apt install qtbase5-dev libqt5svg5-dev`. Install OpenCV 4 and OpenVINO Runtime 2025.4 separately.
2. Configure: `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release`
3. Build: `cmake --build build --parallel`, or run `./scripts/build.sh` in place of both CMake commands.
4. Start: `./build/LabelRoboMaster`
5. Click `Open Directory` and choose a folder of jpg, jpeg or png images.
6. Click `Smart` to pre-label the current image, or `Add Label` and click the light bar ends in this order: left top, left bottom, right bottom, right top.
7. Double-click a target at the upper right to set its class. Adjust the points until the overlaid plate outline fits. Keep points on the light bar corners; do not force the digit pattern to align.
8. Click `Save` or tick `Auto Save`. Use Q for the previous image and E for the next.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/AlanZuo06/labelRightnow/blob/main/README.md) | Setup, controls, class table, file format and labeling rules with example pictures (Chinese) |
| `src/inference/` | OpenVINO model loading, preprocessing and postprocessing |
| `src/ui/` | Qt interface and interaction logic |
| `src/core/` | Label data structures |
| [`assets/`](https://github.com/AlanZuo06/labelRightnow/tree/main/assets) | Icons, sticker SVG files and the ONNX model |
| [`scripts/`](https://github.com/AlanZuo06/labelRightnow/tree/main/scripts) | Build and release scripts |
| [`tests/`](https://github.com/AlanZuo06/labelRightnow/tree/main/tests) | Smoke tests for model loading and inference |
| `docs/images/` | Example pictures used by the README |
| [`CMakeLists.txt`](https://github.com/AlanZuo06/labelRightnow/blob/main/CMakeLists.txt) | Build definition |
| [`vcpkg.json`](https://github.com/AlanZuo06/labelRightnow/blob/main/vcpkg.json) | Windows C++ dependency list |

## Good to know

- Each image gets a txt file with the same base name in the same folder. Each line is one plate with 9 space-separated numbers: class ID, then x y for left top, left bottom, right bottom, right top. Coordinates are divided by image width and height.
- There are 28 class IDs. Within each color the order is G (sentry), 1, 2, 3, 4, O (outpost), Bs (base). Blue is 0-6, red 7-13, unlit 14-20, purple 21-27. There is no class for number 5.
- The bundled model is `nail_lts_3.3.4.onnx`, 640x480 input, with 4 color, 7 label and 8 keypoint outputs. Preprocessing and NMS follow `YOLOv5-pose-master/deploy`. No accuracy or speed figures are given.
- `Confidence` defaults to 0.50. Lower values find more plates but may add false detections. Pre-labels need checking: the README warns that base (Bs) labels are almost always wrong.
- Auto-classify (F) fills in color and class after you click 4 points by hand. It keeps your points and ignores the `Confidence` threshold.
- The `Color Block` tool (C) writes a solid rectangle straight into the original image file. Ctrl+Z undoes only the latest block on the current image, so work on a copy of the dataset.
- Interpolation (I) creates a box from two boxes you select on other images. Low-light enhancement uses CLAHE. The plate outline assumes no lens distortion, so undistort images first if you need precise corners.
- README labeling rules: skip plates with a missing light bar, unreadable motion blur, or tilt beyond about 75 degrees. Label tilted plates on spinning robots if the whole plate is visible. Delete images of the large base plate.
- MIT license. The README gives no Windows build steps, although `vcpkg.json` covers Windows dependencies. It does not say how the model was trained or how to substitute another one.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
