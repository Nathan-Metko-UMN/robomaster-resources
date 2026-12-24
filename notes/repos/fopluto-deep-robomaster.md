# deep-robomaster: YOLOv5 inference with OpenVINO in C++ (Yanshan University)

<!-- source: https://github.com/FOPluto/deep-robomaster -->
<!-- section: vision/deployment -->
<!-- about: Yanshan University's C++ YOLOv5 demo on OpenVINO 2022.3, with model files, test videos and a source build guide for Ubuntu 18.04; detected classes are not stated. -->

Deep learning module of Yanshan University's Ysu-Robomaster team: a C++ demo that runs a YOLOv5 detector through OpenVINO, with model files and test videos included. Most of the README is an OpenVINO source build guide. The target robot and the detected objects are not stated.

[Repository](https://github.com/FOPluto/deep-robomaster) · C++ · Yanying (Yanshan University) · license: not stated · last change 2024-03-18

## What you need

- Ubuntu 18.04
- CMake 3.26
- OpenCV 3.4.9
- OpenVINO 2022.3 (tag `2022.3.0`), built from source
- Miniconda with a Python 3.8 environment
- pybind11, built from source
- Python packages: cython, pytest, and OpenVINO's `requirements-dev.txt`

## Build and run

1. Install Miniconda, then create the environment: `conda create -n robomaster python=3.8`. Install cython and OpenVINO's `src/bindings/python/wheel/requirements-dev.txt` with pip (the second needs the OpenVINO clone below).
2. Install OpenCV 3.4.9 with the `opencv.sh` script, which the README places in `tools/`.
3. Clone pybind11 from GitHub, then build it with `cmake ..`, `make` and `sudo make install`.
4. Get OpenVINO: `git clone -b 2022.3.0 https://github.com/openvinotoolkit/openvino.git`. Inside it, run `git submodule update --init --recursive` and `sudo ./install_build_dependencies.sh`.
5. In `openvino/build`, run `cmake -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=<install dir> -DENABLE_PYTHON=ON ..`, then `make` and `sudo make install`. This corrects a typo in the README command.
6. Load the OpenVINO variables: `source <install dir>/setupvars.sh`. The README suggests adding this and the conda activation to `~/.bashrc`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/FOPluto/deep-robomaster/blob/main/README.md) | Environment setup guide and an older project tree |
| [`demo.cpp`](https://github.com/FOPluto/deep-robomaster/blob/main/demo.cpp) | Test program; start here to see how the detector is called |
| [`best/`](https://github.com/FOPluto/deep-robomaster/tree/main/best) | Model folder; README lists `best.onnx` (original model), `best.xml` and `best.bin` (weights the code loads) and `best.mapping` |
| [`src/`](https://github.com/FOPluto/deep-robomaster/tree/main/src) | Source folder; probably holds the YOLOv5 detector code, which the README tree shows as `Yolov5.cpp` in the root |
| [`include/`](https://github.com/FOPluto/deep-robomaster/tree/main/include) | Header folder; probably holds `Yolov5.h`, also shown in the root in the README tree |
| [`CMakeLists.txt`](https://github.com/FOPluto/deep-robomaster/blob/main/CMakeLists.txt) | Build file for the demo |
| [`tools/`](https://github.com/FOPluto/deep-robomaster/tree/main/tools) | Setup scripts; README says the OpenCV install script `opencv.sh` is here |
| [`test_001.mp4`](https://github.com/FOPluto/deep-robomaster/blob/main/test_001.mp4) | Test video, also supplied as `test_001.avi` |
| [`demo.png`](https://github.com/FOPluto/deep-robomaster/blob/main/demo.png) | Image file, not described in the README |

## Good to know

- The README does not explain how to build or run the demo itself. Read `CMakeLists.txt` and `demo.cpp` for the target name, model path and video path.
- The detected classes, training data, input size, accuracy and frame rate are not given. Inspect the model in `best/` before planning to use it.
- The README describes no camera input, target tracking, trajectory calculation or link to an embedded controller, so do not expect a complete auto-aim system from it.
- The README's OpenVINO `cmake` command has a stray `set` before `-DENABLE_PYTHON=ON` and a space after a line-continuation backslash. Fix both before running it.
- Paths are hard-coded to the authors' home directory, and the install prefix is spelled `/home/robomater` in one place and `/home/robomaster` elsewhere. Use one path of your own throughout.
- The README first says to source `openvino.sh`, then uses `setupvars.sh` in the `~/.bashrc` lines. The two names conflict; check which file your install directory contains.
- The README's project tree does not match the current top level: it omits `src/`, `include/` and `tools/`. Its sections on Python tools and on OpenVINO itself are empty headings.
- The pip commands use mirrors in China, and the last section installs a proxy client (v2rayA) unrelated to the detector. Teams in the US can use the default pip index and skip that section.
- No license is stated, so reuse terms are unknown; ask the authors before copying code. The last change was 2024-03-18.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
