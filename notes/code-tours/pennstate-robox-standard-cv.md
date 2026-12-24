# Code tour: standard-cv: Python and OpenCV armor plate auto-aim, Penn State RoboX (season not stated)

<!-- source: https://github.com/PennState-RoboX/standard-cv -->
<!-- section: vision/auto-aim -->
<!-- about: Python and OpenCV auto-aim script that detects armor plates by color, estimates yaw, pitch and depth, and sends gimbal angles to a DJI C board over UART. -->

A single-process Python script that finds armor plates by color, estimates yaw, pitch and depth, and sends gimbal angles over UART to a DJI Development Board C. README target: Ubuntu 20.04 Arm64. The packet has no fire command. The middle of `main.py`, including plate pairing and most of the main loop, was not visible for this tour.

[Repository](https://github.com/PennState-RoboX/standard-cv) · MechNittany (Pennsylvania State University) · license: MIT · commit `1131747` of 2026-04-29

## How it runs

1. `main.py`: parses `--target-color` (required), `--recording-source`, `--recording-dest`, `--debug` and `--show-stream`. It builds `CameraSource` with the `Intel RealSense D435I` entry and retries with `Generic Webcam` if an exception is raised.
2. `camera_source.py`: `CameraSource` tries a RealSense through `pyrealsense2`, then OpenCV cameras at indices 3 to 13, then a Hikvision camera through `hik_init()`. With a recording source it opens the video and a JSON config instead.
3. `camera_source.py`: `get_frames()` returns a color image and a depth image. Depth is aligned to color on RealSense and is `None` for Hikvision, webcam and recordings. It also writes frames if recording is on.
4. `main.py`: `read_morphology()` converts to HSV, thresholds with the `CVParams` limits for red or blue, then applies close, erode and dilate to get a binary image of the light bars.
5. `main.py`: light bars are filtered and paired into plates. `CVParams` holds the limits, such as `bar_aspect_ratio_min` 1.1 and `bar_z_angle_max` 20.0, and `ImageRect` holds the corners. The pairing code itself was not visible.
6. `main.py`: `get_3d_target_location()` undistorts the corners and computes yaw and pitch in degrees. Depth is the mean of the depth image inside the plate (`STEREO`) or comes from `cv2.solvePnP` (`PNP`).
7. `Target.py`: `Target` wraps the result dictionary as `depth`, `yaw`, `pitch` and `imgPoints`, with named corner properties.
8. `kinematic_prediction.py`: `poly_predict()` fits a least-squares polynomial to the samples it is given and evaluates it at a chosen point. `main.py` imports it, but the call, polynomial degree and lead time were not visible.
9. `UART_UTIL.py`: `get_imu()` reads three comma-separated values from the board. `send_data()` writes the packet: `a5 5a 0d`, yaw, pitch, checksum, detect flag `01` or `00`, `ff`.
10. `main.py`: the loop optionally shows the image and prints the average FPS about once per second. An exception inside the loop is logged, then the loop sleeps 0.1 s and continues.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/PennState-RoboX/standard-cv/blob/113174728534690774dd6c737129fd33156c97a8/README.md) | Install steps, run commands for normal, debug and recording modes, camera order, file list |
| [`main.py`](https://github.com/PennState-RoboX/standard-cv/blob/113174728534690774dd6c737129fd33156c97a8/main.py) | Entry point: `CVParams` thresholds, image processing, plate geometry, depth and angle estimate, main loop, arguments |
| [`camera_params.py`](https://github.com/PennState-RoboX/standard-cv/blob/113174728534690774dd6c737129fd33156c97a8/camera_params.py) | `DepthSource` enum and the `camera_params` dictionary: exposure, resolution, intrinsics and distortion per camera |
| [`camera_source.py`](https://github.com/PennState-RoboX/standard-cv/blob/113174728534690774dd6c737129fd33156c97a8/camera_source.py) | `CameraSource`: camera search order, `get_frames()`, recording and playback |
| [`Target.py`](https://github.com/PennState-RoboX/standard-cv/blob/113174728534690774dd6c737129fd33156c97a8/Target.py) | `Target`: small data class for depth, yaw, pitch and the four corners |
| [`kinematic_prediction.py`](https://github.com/PennState-RoboX/standard-cv/blob/113174728534690774dd6c737129fd33156c97a8/kinematic_prediction.py) | `poly_predict()`: plain or weighted polynomial least squares, with a small test at the bottom |
| [`UART_UTIL.py`](https://github.com/PennState-RoboX/standard-cv/blob/113174728534690774dd6c737129fd33156c97a8/UART_UTIL.py) | `send_data()` and `get_imu()`; the first half is a commented-out older copy |
| [`hik_driver.py`](https://github.com/PennState-RoboX/standard-cv/blob/113174728534690774dd6c737129fd33156c97a8/hik_driver.py) | `hik_init()`, `read_hik_frame()`, `hik_close()` for the Hikvision camera |
| [`MVS/Samples/aarch64/Python/MvImport/MvCameraControl_class.py`](https://github.com/PennState-RoboX/standard-cv/blob/113174728534690774dd6c737129fd33156c97a8/MVS/Samples/aarch64/Python/MvImport/MvCameraControl_class.py) | Hikvision `MvCamera` ctypes wrapper, with `load_mvcam_library()` searching for `libMvCameraControl.so` |
| [`MVS/Samples/aarch64/Python/MvImport/MvErrorDefine_const.py`](https://github.com/PennState-RoboX/standard-cv/blob/113174728534690774dd6c737129fd33156c97a8/MVS/Samples/aarch64/Python/MvImport/MvErrorDefine_const.py) | Hikvision error codes with English text; use it to decode the hex values that `hik_driver.py` prints |
| [`MVS/Samples/README-EN.md`](https://github.com/PennState-RoboX/standard-cv/blob/113174728534690774dd6c737129fd33156c97a8/MVS/Samples/README-EN.md) | Hikvision Linux SDK manual in English (contents not shown here) |
| [`requirements.txt`](https://github.com/PennState-RoboX/standard-cv/blob/113174728534690774dd6c737129fd33156c97a8/requirements.txt) | Python packages (contents not shown here) |

## To run it on your robot

- `camera_params.py`: replace `fx`, `fy`, `cx`, `cy`, `k1`, `k2`, `p1`, `p2` and `k3` with your calibration; `camera_matrix` is rebuilt from them. The D435I entry has round values (`fx` 380, `cx` 320, `cy` 240) and zero distortion.
- `main.py`, bottom: `CameraSource` first gets the `Intel RealSense D435I` entry; `Generic Webcam` is used only after an exception. A missing RealSense does not raise one, so pass the matching entry for a webcam or Hikvision camera.
- `camera_source.py`: `working_indices` is 3 to 13. Add 0, 1 or 2 if your USB camera appears there.
- `main.py`, `get_3d_target_location()`: the `PNP` branch has fixed offsets, `offsetY` = 1 degree and `offsetP` = -4 degrees. Measure them again for your camera mount.
- `main.py`, `get_3d_target_location()`: the plate model is fixed at 140 x 125 (half sizes 70 and 62.5, apparently mm). Change it for other plate sizes or corner choices.
- `main.py`, `CVParams`: tune the HSV limits to your lighting and exposure. Red uses hue 4 to 38, saturation from 54, value from 111. Blue uses hue 90 to 120, saturation from 20, value from 128.
- `UART_UTIL.py`: match the packet and the `A5`-separated IMU text in your board firmware, which is not in this repository. The file's test code uses `/dev/ttyUSB0` at 115200 baud; the port opened by `main.py` was not visible.
- `MvCameraControl_class.py`: set `MVCAM_COMMON_RUNENV` or edit `load_mvcam_library()` if the MVS SDK is not under `/opt/MVS/lib/64` or another listed path.

## Worth reusing

- `poly_predict()` in `kinematic_prediction.py`: weighted polynomial prediction for one variable. Needs only NumPy and at least degree + 1 samples.
- `CameraSource` in `camera_source.py`: one interface for RealSense, OpenCV and Hikvision cameras, with recording. Needs `camera_params.py`; `hik_driver.py` is needed only for Hikvision.
- `hik_driver.py`: open, read and close a Hikvision camera from Python. Needs the `MVS` folder and an installed `libMvCameraControl.so`.
- `createTrackbarsForParams()` and `updateParamsFromTrackbars()` in `main.py`: make OpenCV sliders from the numeric fields of a parameter object.
- `spherical_to_cartesian()` and `cartesian_to_spherical()` in `main.py`: yaw, pitch and depth conversion in degrees. Need only NumPy.

## Watch out

- With `STEREO` and no depth image, depth silently stays at 1000.0. This affects playback of D435I recordings, and webcam or Hikvision cameras, which keep the D435I entry by default.
- Playback needs `<video name>.config.json`. Recording to `x.mp4` writes `x.mp4.color.mp4` and `x.mp4.config.json`, so copy the config to `x.mp4.color.mp4.config.json` before replaying.
- `get_imu()` returns `[0, 0, 0]` when no data is waiting, which looks like a real reading. Otherwise it loops until it finds two `A5` markers, so bad serial data can stall the program.
- The packet has no fire command and no distance field. The length byte is `0d` (13), but its comment says 11 bytes.
- `solvePnP` receives corners that are already undistorted plus `dist_coeffs`, so distortion is corrected twice when the coefficients are not zero.
- Check corner order in the `PNP` branch. `Target.py` lists bottom-left, top-left, top-right, bottom-right, but `objPoints` puts the 140 width between the first two points.
- `hik_driver.py` never sets exposure, frame rate or resolution, so the Hikvision values in `camera_params.py` are not applied there. Several failures call `sys.exit()` and end the program.
- The D455 entry has 1280 x 720 intrinsics, but `camera_source.py` always streams RealSense at 640 x 480. Angles will be wrong, and the recording size will not match the frames.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
