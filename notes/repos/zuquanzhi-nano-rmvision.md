# nano_RMVision: OpenVINO armor plate detector with corner refinement (2025)

<!-- source: https://github.com/zuquanzhi/nano_RMVision -->
<!-- section: vision/armor-detection -->
<!-- about: Armor plate detector for an MVSDK industrial camera using OpenCV and OpenVINO, with light-bar corner refinement, YAML settings and a debug GUI; no aiming step is described. -->

Vision program that takes frames from an MVSDK industrial camera, finds RoboMaster armor plates with an OpenVINO neural network, and refines the plate corners from the light bars. It is detection only: the README describes no pose, trajectory or gimbal control step. The team and target robot are not named.

[Repository](https://github.com/zuquanzhi/nano_RMVision) · C · 2025 · license: MIT (stated in README, no license file) · last change 2025-05-27

## What you need

- Ubuntu 18.04 or later / 20.04 LTS
- OpenCV 4.x or later
- OpenVINO 2021.4 or later
- Industrial camera SDK (MVSDK) and a compatible camera; no model named
- CPU or GPU supported by OpenVINO
- At least 4 GB of memory
- CMake and make

## Build and run

1. Clone `https://github.com/zuquanzhi/nano_RMVision`. The clone address in the README is a placeholder with `username` in it.
2. Install OpenCV, OpenVINO and the camera SDK by hand. The README calls `./install_dependencies.sh`, but that script is not in the top-level file list.
3. Build: `mkdir build && cd build`, then `cmake ..` and `make -j$(nproc)`.
4. Set camera exposure, gain and fps, plus detection `threshold`, `nms_threshold` and `roi_expand`, in the YAML configuration file.
5. Start the built program. The README does not give its name; look for the target in `CMakeLists.txt`.
6. In the GUI, press S to save the configuration, R to refresh the display and ESC to quit.
7. If the window is black over SSH, start with `--fix-black`, connect with `ssh -Y` instead of `ssh -X`, or set `export XLIB_SKIP_ARGB_VISUALS=1` on the host.
8. If the camera does not connect, check the driver and permissions, run `sudo usermod -aG video $USER`, then log in again.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/zuquanzhi/nano_RMVision/blob/main/README.md) | Chinese README: requirements, options, configuration example, troubleshooting |
| [`CMakeLists.txt`](https://github.com/zuquanzhi/nano_RMVision/blob/main/CMakeLists.txt) | Build file; check it for the program name and library paths |
| [`config/`](https://github.com/zuquanzhi/nano_RMVision/tree/main/config) | By its name, the YAML settings for camera and detection |
| [`model/`](https://github.com/zuquanzhi/nano_RMVision/tree/main/model) | By its name, the armor plate detection model files |
| [`inc/`](https://github.com/zuquanzhi/nano_RMVision/tree/main/inc) | By its name, headers; the README mentions `ArmorDetect.hpp` (class names) and `SimpleCamera.h` (camera interface) |
| [`src/`](https://github.com/zuquanzhi/nano_RMVision/tree/main/src) | By its name, the source code |
| [`lib/`](https://github.com/zuquanzhi/nano_RMVision/tree/main/lib) | By its name, bundled libraries; contents not listed |
| [`img/`](https://github.com/zuquanzhi/nano_RMVision/tree/main/img) | By its name, images |

## Good to know

- Detection steps: resize and pad the image, run the model, filter by confidence and non-maximum suppression, optionally refine corners, then draw the result.
- Corner refinement expands the region around each plate, extracts light-bar contours, weights brightness and color, and checks plate geometry. Tune it with `ROI_EXPAND_RATIO`, `LENGTH_EXTEND_FACTOR` and `MIN_CONTOUR_POINTS`.
- The README's example configuration uses exposure 5000, gain 10, 120 fps, confidence threshold 0.6, NMS threshold 0.3 and ROI expansion 1.5. These are settings, not measured results.
- `--no-gui` and `--headless` are the same mode, and the option table describes it as camera capture only. Check in the source whether detection runs without the GUI before using it on a robot.
- The README claims high performance but gives no frame rate, latency or accuracy figures.
- The README does not mention distance or pose estimation, target prediction, or a link to an embedded controller. A team would have to add these for auto-aim.
- To add a plate type, edit the `CLASS_NAMES` array in `ArmorDetect.hpp` and train a new model. The README does not cover the training process or data set.
- To use another camera, add its interface in `SimpleCamera.h`, write the initialization and frame capture functions, and update the configuration structure.
- The README says MIT License, but there is no license file at the top level and GitHub shows none. The last change was 2025-05-27.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
