# vision_calibration_tools: camera and IMU calibration scripts, Vision2027, team not stated

<!-- source: https://github.com/Adolf-ZH/vision_calibration_tools -->
<!-- section: vision/camera-calibration -->
<!-- about: Python tools to record MindVision or Hikvision camera and DJI C-board IMU data, calibrate with basalt, and check PnP range to an armor plate against a tape measure. -->

Scripts that record camera and IMU data, pick calibration frames, feed them to basalt, and check the result by measuring range to an armor plate with PnP. Made for auto-aim cameras and split out of a larger project called Vision2027. The Python flow is complete, but basalt must be installed separately.

[Repository](https://github.com/Adolf-ZH/vision_calibration_tools) · Python · 2027 · license: Project-internal use (README) · last change 2026-09-23 · **[Code tour](../code-tours/adolf-zh-vision-calibration-tools.md)**

## What you need

- MindVision or Hikvision industrial camera, plus the vendor SDK
- DJI C-board as IMU source (only for joint camera and IMU calibration)
- AprilGrid board: 10 x 6 tags, 13.7 mm tag side, spacing ratio 0.32 (other boards can be configured)
- Python 3.8+
- Python packages: `opencv-python`, `rosbags`, `numpy`, `pyserial` (IMU serial link)
- basalt (`basalt_calibrate`, `basalt_calibrate_imu`), not included
- OpenCV for C++ (`libopencv-dev`), to rebuild `libapriltag2.so`
- Tape measure and an armor plate for the range check

## Build and run

1. Install Python packages: `pip install opencv-python rosbags pyserial numpy`. Install the camera vendor SDK.
2. Install basalt and confirm that `which basalt_calibrate` prints a path. Otherwise build it from `https://gitlab.com/VladyslavUsenko/basalt.git`.
3. Set your board dimensions in `set_aprilgrid.py`, which produces the aprilgrid JSON file.
4. Record: `python3 capture_mindvision_sdk.py --out ~/calib_data/mindvision_raw.bag --exposure 3 --cols 10 --rows 6 --grid 60`. For Hikvision use `capture_hikvision.py`.
5. Pick frames: `python3 extract_calib_frames.py --in ~/calib_data/mindvision_raw.bag --out ~/calib_data/mindvision_calib.bag --cols 10 --rows 6 --grid 60`
6. Run `source ~/.basalt/env`, then `basalt_calibrate` with `--dataset-path` (picked bag), `--dataset-type bag`, `--aprilgrid` (JSON), `--result-path`, `--cam-types ds --no-gui`. The README has the full command.
7. Check range against a tape measure: `python3 verify_pnp_distance.py --distances 1.0 1.5 2.0 3.0`, clicking the 4 plate corners by hand.
8. Only if `libapriltag2.so` does not load: `mkdir build && cd build`, then `cmake .. && make -j$(nproc)`, and copy the new library to the repository root.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/main/README.md) | Overview, dependencies, commands and board dimensions (Chinese) |
| [`set_aprilgrid.py`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/main/set_aprilgrid.py) | Calibration board dimensions; the one place to edit for a different board |
| [`calib_common.py`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/main/calib_common.py) | Shared code: AprilTag overlay, message packing, size alignment |
| [`capture_mindvision_sdk.py`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/main/capture_mindvision_sdk.py) | MindVision recording to a bag through the vendor SDK |
| [`capture_mindvision.py`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/main/capture_mindvision.py) | MindVision recording to a bag through UVC |
| [`capture_hikvision.py`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/main/capture_hikvision.py) | Hikvision recording to a bag |
| [`capture_cam_imu.py`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/main/capture_cam_imu.py) | Synchronized camera and C-board IMU recording for joint calibration |
| [`extract_calib_frames.py`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/main/extract_calib_frames.py) | Offline frame picking by image quality and variety of board poses |
| [`verify_pnp_distance.py`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/main/verify_pnp_distance.py) | PnP range check with hand-clicked corners |
| [`armor_pnp_distance_debug.cpp`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/main/armor_pnp_distance_debug.cpp) | PnP range check with automatic plate detection; needs Vision2027 to build |
| [`apriltag2_bridge.cpp`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/main/apriltag2_bridge.cpp) | C interface around the ethz_apriltag2 detector; source of `libapriltag2.so` |
| [`CMakeLists.txt`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/main/CMakeLists.txt) | Builds `libapriltag2.so` |

## Good to know

- `tagSpacing` is the gap divided by the tag side length, not a length in meters. The README warns that a wrong value badly distorts the intrinsics.
- `armor_pnp_distance_debug.cpp` cannot be built here. It needs `tup_vision_core` and `tup_vision_yolox_detector` (YOLOX plate detector and PnP solver) from Vision2027, and the README gives no link to that project.
- The example command calibrates with `--cam-types ds`, basalt's double sphere camera model. If your auto-aim code expects OpenCV pinhole and distortion values, check how to convert; the README does not cover this.
- Rebuilding `libapriltag2.so` needs the ethz_apriltag2 headers from the basalt source as well as OpenCV. The README does not state which platform the prebuilt library targets.
- Joint camera and IMU calibration steps are not in the README. They are in a separate Chinese guide; two more Chinese guides cover camera calibration and the PnP range check.
- The README reports no calibration results, such as reprojection error or range error, and no pass limit for the range check.
- No operating system version is stated. The install commands use `apt`, so a Debian or Ubuntu type of Linux is implied.
- No open-source license is given. The README says the tool code is for the project's internal use, and that ethz_apriltag2 stays under its original license. Ask the author before reusing code.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
