# Code tour: vision_calibration_tools: camera, IMU and PnP range calibration (team not stated, 2027)

<!-- source: https://github.com/Adolf-ZH/vision_calibration_tools -->
<!-- section: vision/camera-calibration -->
<!-- about: Python tools to record camera and C-board IMU data, pick frames for basalt calibration, and check camera intrinsics by PnP range on an armor plate. -->

Python scripts for a Linux PC that record camera and DJI C-board IMU data to ROS1 bags, pick frames for basalt, and check the intrinsics by PnP range on an armor plate. The Python pipeline looks complete; basalt is installed separately, and the C++ range tool builds only inside the main project `Vision2027`.

[Repository](https://github.com/Adolf-ZH/vision_calibration_tools) · 2027 · license: Project-internal use (README) · commit `90ec2fd` of 2026-09-23 · [README notes](../repos/adolf-zh-vision-calibration-tools.md)

## How it runs

1. `set_aprilgrid.py`: edit `TAG_COLS`, `TAG_ROWS`, `TAG_SIZE` (m) and `TAG_SPACING` (gap / tag size), then run it. It writes the same board JSON to `~/calib_data/mindvision_aprilgrid.json` and `hikrobot_aprilgrid.json`.
2. `capture_mindvision_sdk.py`, `capture_hikvision.py` or `capture_mindvision.py` (UVC webcams): opens the camera and wraps `grab()` to return an image plus a `time.time_ns()` timestamp.
3. `calib_common.py`, `run_capture_session()`: converts to gray, resizes to 1280x960, detects tags and draws the board overlay. R starts or stops recording, q or Esc quits. Each recorded frame goes to `/cam0/image_raw` as mono8.
4. `apriltag2_bridge.cpp`, built as `libapriltag2.so`: `ethz_detect()` calls it through ctypes. It runs the 36h11 detector with black border 2 and drops tags with a corner under 4 px from the image edge, to match basalt.
5. `extract_calib_frames.py`, pass 1: `frame_feature()` keeps frames with at least 20 tags and Laplacian variance of at least 20, then computes board position, scale, tilt and rotation.
6. `extract_calib_frames.py`, pass 2: `select_diverse()` picks up to 40 frames by farthest-point sampling, prints a 3x3 coverage report, and copies the chosen messages unchanged into a new bag.
7. `README.md`: run the external `basalt_calibrate` on that bag with the board JSON. The README example uses `--cam-types ds --no-gui`.
8. `capture_cam_imu.py`, after single-camera calibration: `ImuReader` reads the serial port in a thread and back-fills IMU timestamps while the main loop grabs images. Both use `time.monotonic_ns()` and go into one bag for `basalt_calibrate_imu`.
9. `verify_pnp_distance.py`: freeze a frame, click 4 armor plate corners (TL, TR, BR, BL), and `cv2.solvePnP` gives the range. It fits z_rec = k * z_meas + b. k within 3% of 1.00 is reported as correct, 8% or more as a problem.
10. `armor_pnp_distance_debug.cpp`, inside `Vision2027` only: detects armor plates automatically and prints range, reprojection error, and per-region statistics. With `--truth-m` it also prints the ratio and implied focal length.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/90ec2fda06bd2c29982aa29a2ff0041582e94057/README.md) | Overview, dependencies, quick-start commands and board specification (Chinese) |
| [`set_aprilgrid.py`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/90ec2fda06bd2c29982aa29a2ff0041582e94057/set_aprilgrid.py) | Board dimensions; writes the aprilgrid JSON files for basalt |
| [`calib_common.py`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/90ec2fda06bd2c29982aa29a2ff0041582e94057/calib_common.py) | Shared library: bag messages, resize, tag detection, overlay, recording loop, board arguments |
| [`capture_mindvision_sdk.py`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/90ec2fda06bd2c29982aa29a2ff0041582e94057/capture_mindvision_sdk.py) | MindVision recording through `libMVSDK.so` and ctypes; class `MindVisionCam` |
| [`capture_hikvision.py`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/90ec2fda06bd2c29982aa29a2ff0041582e94057/capture_hikvision.py) | Hikvision recording through the MVS SDK Python binding; class `HikVisionCam` |
| [`capture_mindvision.py`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/90ec2fda06bd2c29982aa29a2ff0041582e94057/capture_mindvision.py) | Despite its name, for UVC cameras through OpenCV `VideoCapture`; class `UvcCam` |
| [`extract_calib_frames.py`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/90ec2fda06bd2c29982aa29a2ff0041582e94057/extract_calib_frames.py) | Offline frame filter and pose-diverse selection |
| [`capture_cam_imu.py`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/90ec2fda06bd2c29982aa29a2ff0041582e94057/capture_cam_imu.py) | Camera plus serial IMU recording; `parse_imu_cboard()` and `ImuReader` |
| [`verify_pnp_distance.py`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/90ec2fda06bd2c29982aa29a2ff0041582e94057/verify_pnp_distance.py) | Manual-click PnP range check with a line fit (MindVision only) |
| [`armor_pnp_distance_debug.cpp`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/90ec2fda06bd2c29982aa29a2ff0041582e94057/armor_pnp_distance_debug.cpp) | Automatic range check; needs the detector and PnP solver from `Vision2027` |
| [`apriltag2_bridge.cpp`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/90ec2fda06bd2c29982aa29a2ff0041582e94057/apriltag2_bridge.cpp) | C interface around the ethz_apriltag2 detector used by basalt |
| [`CMakeLists.txt`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/90ec2fda06bd2c29982aa29a2ff0041582e94057/CMakeLists.txt) | Builds `libapriltag2.so` according to the README (contents not shown here) |
| [`tagdiag.cpp`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/90ec2fda06bd2c29982aa29a2ff0041582e94057/tagdiag.cpp) | Diagnostic: prints raw 36h11 and 25h9 detections for one image |
| [`taggen_diag.cpp`](https://github.com/Adolf-ZH/vision_calibration_tools/blob/90ec2fda06bd2c29982aa29a2ff0041582e94057/taggen_diag.cpp) | Diagnostic: draws a synthetic 36h11 tag with ID 0 and tests the detector on it |
| Three Chinese-named .md guides | Camera calibration, joint IMU calibration, and armor plate PnP range check (contents not shown here) |

## To run it on your robot

- Board: measure your own and edit `set_aprilgrid.py` (now 10 x 6 tags, 0.0137 m tag, 0.32 spacing ratio). Pass matching `--cols`, `--rows` and `--grid` to the capture and extraction scripts.
- Image size: `DEFAULT_OUT_SIZE` in `calib_common.py` is 1280x960 and must equal your auto-aim image size. To change it, pass `--out-size` to the recording scripts and `verify_pnp_distance.py`; extraction accepts the option but ignores it.
- MindVision SDK: set the environment variable `MVSDK_LIB` to your `libMVSDK.so`, or install it in `/usr/local/lib` or `/usr/lib`. See `load_sdk()` in `capture_mindvision_sdk.py`.
- Hikvision SDK: `capture_hikvision.py` expects the MVS SDK in `/opt/MVS`, with its `MvImport` Python folder under `Samples/64` or `Samples/2020`. Choose the camera with `--index`.
- IMU link: set `--port`, `--baud` and `--imu-rate` for `capture_cam_imu.py`. Its text mode takes ax,ay,az,gx,gy,gz per line, in m/s^2 and rad/s.
- C-board frame: `parse_imu_cboard()` expects 64 bytes: header A5 00 90, 4 quaternion, 3 gyro and 3 accelerometer floats, 19 zero bytes, CRC16. Match this in your firmware or edit the parser.
- Intrinsics file: `verify_pnp_distance.py` defaults to `../src/config/camera/mindvision.yaml` from the main project. Pass `--yaml` with a file whose `intrinsics` block has `camera_matrix`, `distortion_coefficients`, `width` and `height`.
- Armor plate size: pass measured `--width` and `--height` in meters to `verify_pnp_distance.py`. The C++ tool defaults to 0.135 m (small) or 0.230 m (big) wide and 0.056 m high.

## Worth reusing

- `extract_calib_frames.py`: frame filter and pose-diverse selection for ROS1 bags. Needs `calib_common.py`, `libapriltag2.so`, `rosbags`, OpenCV and numpy.
- `ImuReader` in `capture_cam_imu.py`: serial thread that spreads timestamps over batched IMU samples. Needs `pyserial` and one of the parsers in that file.
- `MindVisionCam` in `capture_mindvision_sdk.py`: small ctypes camera wrapper that returns BGR numpy frames. Needs `libMVSDK.so`.
- `HikVisionCam` in `capture_hikvision.py`: GigE and USB3 camera wrapper with polling. Needs the MVS SDK Python binding.
- `apriltag2_bridge.cpp`: C interface to the detector for Python or other languages. Needs OpenCV and the ethz_apriltag2 source from basalt.
- Slope-fit method in `verify_pnp_distance.py`: k shows focal length error, while a fixed tape offset only moves b. Needs only numpy and OpenCV once the camera class is replaced.

## Watch out

- Board defaults conflict: `calib_common.py` uses 11 x 8 tags and spacing 0.3, but the README and `set_aprilgrid.py` use 10 x 6 and 0.32. The capture and extraction scripts have no spacing option, so they keep 0.3.
- The README says `libapriltag2.so` is prebuilt in the repository, but the file tree here does not list it. Single-camera recording and frame extraction stop without it. Building it needs OpenCV and basalt's ethz_apriltag2 headers.
- The README command for `verify_pnp_distance.py` fails as written: `--width` and `--height` are required. The script also needs PyYAML, which the dependency table leaves out.
- The README calibrates with `--cam-types ds`, but the range check reads a 3x3 camera matrix and k1, k2, p1, p2, k3. No conversion appears in the source shown, so check which camera model you need.
- `capture_cam_imu.py` imports both camera modules at start-up, and each one stops if its SDK is missing. You need both SDKs installed, or must remove one import.
- `parse_imu_cboard()` does not check the CRC16. Also, if `--imu-rate` is set below the real rate, `ImuReader` timestamps run further and further ahead of the images.
- `run_capture_session()` and `extract_calib_frames.py` delete an existing output bag without asking. Use a new file name for each recording.
- No open-source license is given. The README says the tool code is for internal project use and that ethz_apriltag2 keeps its original license. Ask the author before reusing code.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
