# QYG-open-cv-calibration: camera, hand-eye and time-offset calibration toolkit

<!-- source: https://github.com/QYG-Vision/QYG-open-cv-calibration -->
<!-- section: vision/camera-calibration -->
<!-- about: C++ toolkit for camera intrinsics, gimbal-to-camera and camera-IMU time-offset calibration, with a browser workbench and support for Hikrobot, UVC or saved images. -->

C++17 tools from QYG-Vision that calibrate a camera's intrinsics, the gimbal-to-camera transform, and the camera-to-IMU time offset for auto-aim style vision. They run from a browser workbench or separate command-line programs. Not tied to one robot type. Team and season are not stated.

[Repository](https://github.com/QYG-Vision/QYG-open-cv-calibration) · C · license: Apache-2.0 · last change 2026-12-21

## What you need

- Linux with apt and udev (distribution version not stated)
- CMake 3.14+ and a C++17 compiler
- OpenCV, yaml-cpp, fmt and Eigen3 development packages
- Hikrobot industrial camera, UVC USB camera, or a folder of saved images (time offset needs a live camera)
- Chessboard or circle-grid calibration board (sample config: 8 x 8 pattern, 35 mm squares)
- For live hand-eye and time offset: gimbal pose over serial, 921600 baud in the sample config
- Web browser for the interface, default port 8080

## Build and run

1. Install packages: `sudo apt install -y cmake g++ libopencv-dev libyaml-cpp-dev libfmt-dev libeigen3-dev`. For a Hikrobot camera, also add the udev rule for vendor ID 2bdf given in the README.
2. Build: `cmake -S . -B build`, then `cmake --build build -j`.
3. Edit `config/calibration.yaml`: `device` (HIK, UVC or IMG), `pattern`, `pattern_rows`, `pattern_cols`, `square_size` in mm, and the `Serial` port and baud rate.
4. Start `./build/calibrationWorkbench --config-path=config/calibration.yaml` and open `http://localhost:8080`. Click the page so keyboard shortcuts work.
5. Run the intrinsic task and accept the result, which writes it into `config/calibration.yaml`.
6. Run hand-eye with board and gimbal base fixed: change yaw and pitch, stop, capture, repeat, then compute. Output is `handeye_calibration.yaml`. Then run hand-eye validation.
7. Run the time-offset task: swing the gimbal about 5 degrees each way for 6 to 10 s, compute, then validate with a second recording before writing the offset back.
8. To recompute hand-eye from saved data: `./build/calibrateHandEye -l -d ./handeye_calib_data`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QYG-Vision/QYG-open-cv-calibration/blob/main/README.md) | Workflow, configuration, coordinate conventions and troubleshooting (Chinese) |
| `config/calibration.yaml` | Runtime configuration shared by all programs |
| `apps/calibrateCamera.cpp` | Intrinsic calibration program; the README suggests reading it first |
| `apps/calibrationWorkbench.cpp` | Browser workbench entry point and HTTP API |
| `include/calibrate.hpp` | Facade API over the intrinsic, hand-eye and validation classes |
| `src/extrinsic_calibrator.cpp` | Hand-eye capture, PnP and solver call |
| `src/serial_driver.cpp` | Reads gimbal pose from serial and interpolates it to image time |
| `docs/QD_PROTOCOL.md` | Layout and sign conventions of the 24-byte serial frame |
| `src/device_factory.cpp` | Creates the input source; the place to add a new camera type |
| `src/task_controller.cpp` | Workbench task state machine |
| [`hikSDK/`](https://github.com/QYG-Vision/QYG-open-cv-calibration/tree/main/hikSDK) | Bundled Hikrobot SDK headers and libraries |
| [`tests/`](https://github.com/QYG-Vision/QYG-open-cv-calibration/tree/main/tests) | Unit tests and an offline hand-eye integration test |

## Good to know

- Live pose input expects the QD 24-byte frame: big-endian float32, roll/pitch/yaw in rad. Another robot must send this frame or have `src/serial_driver.cpp` changed.
- With the command-line tools, `calibrateCamera` does not update the shared config. Copy the intrinsics and distortion into `config/calibration.yaml` by hand before hand-eye calibration. The workbench writes them after you confirm.
- Hand-eye output has `R_camera2gimbal` and `t_camera2gimbal` (m), from optical frame (right, down, forward) to gimbal frame (forward, left, up), plus xyz/rpy for the QD launch file. The rpy already includes the optical-frame rotation, so do not flip pitch again.
- Old result files with only `gimbal2camera` and no version number have ambiguous RPY order and must be recomputed from the raw data.
- Time-offset search covers +/-60 ms in 1 ms steps. It needs at least 30 frames, 4 s, 6 degrees of total swing and 3 reversals. Frames above 2 px reprojection error or with pose gaps over 20 ms are dropped.
- An offset can be written back only if a second recording shows over 5% lower RMS angle error than the original setting and no more error than zero offset. Redo it after changing camera, capture method or timestamp source.
- The README gives no measured accuracy. It says its thresholds are for screening or display and do not guarantee accuracy on a real robot.
- The workbench backs up old results to `backups/<task>/<timestamp>/` before recalibrating. `previewCamera` does not support saved-image mode.
- The repository license is Apache-2.0. The automatic sample collector is ported from ROS `image_pipeline/camera_calibration`, which the README lists as BSD-3.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
