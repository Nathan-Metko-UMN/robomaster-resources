# RDK: ROS 2 red and blue armor detection, tracking and PnP on RDK S100 (team not stated)

<!-- source: https://github.com/zhuge-Tom/RDK -->
<!-- section: vision/armor-detection -->
<!-- about: ROS 2 C++ red and blue armor detection, tracking and PnP for an RDK S100 with a Hikrobot USB3 camera, with a browser view and static range tests from 1 to 2.5 m. -->

First version of a vision pipeline that finds red or blue armor plates with a Hikrobot USB3 camera on an RDK S100, then tracks, ranges and predicts them. By GitHub user zhuge-Tom; no robot type is named. Static ranging has been tried; dynamic tracking and prediction are untested. It sends no control output.

[Repository](https://github.com/zhuge-Tom/RDK) · C++ · license: MIT · last change 2026-11-22

## What you need

- RDK S100 with Ubuntu 22.04 ARM64
- ROS 2 Humble
- GCC 11 and CMake 3.22 or newer
- Hikrobot MV-CS016-10UC USB3 camera, BayerBG8 pixel format
- Hikrobot MVS Linux aarch64 SDK in `/opt/MVS` (tested library: 4.7.0.3)
- C++ OpenCV 4.5.4, Python OpenCV and NumPy
- Ubuntu PC with Git, OpenSSH client, curl and a browser (no ROS 2 or MVS needed)
- Wired Ethernet between PC and RDK
- Printed checkerboard for calibration (example command uses 9 x 6, 19 mm squares)

## Build and run

1. On the RDK, install ROS 2 Humble, the apt packages listed in README section 4, and the aarch64 MVS SDK. Check that `/opt/MVS/lib/aarch64/libMvCameraControl.so` exists.
2. Wire the PC to the RDK. Defaults: PC `192.168.1.100/24`, RDK `sunrise@192.168.1.50`. For other values, export `RDK_HOST` and `RDK_DIR` before deploying and starting.
3. On the PC: `git clone --branch main https://github.com/zhuge-Tom/RDK.git "$HOME/RDK"`, then `cd "$HOME/RDK"`.
4. Run `bash scripts/deploy-blue-vision.sh`. It uploads the source, then builds, installs and runs CTest on the RDK.
5. Start blue detection with `bash scripts/run-blue-vision-browser.sh`, or red with `bash scripts/run-red-vision-browser.sh`. For both colors, put `ARMOR_COLOR=both` before the blue command.
6. Open `http://127.0.0.1:8876/`, or `http://127.0.0.1:8876/#debug` for diagnostics. Keep the terminal open; Ctrl+C stops the camera and browser service.
7. For PnP, take checkerboard photos, then on the RDK run `scripts/review_calibration.py` and `scripts/calibrate_camera.py`. Copy the result to `config/pose_camera.yml` and add light bar spacing and length in meters.
8. Keep `calibration_verified: 0`, add `allow_unverified_pnp: 1`, end the old session, then run `POSE_CALIBRATION=config/pose_camera.yml bash scripts/run-blue-vision-browser.sh` on the PC.

## Where things are

| Path | What is there |
|---|---|
| `src/armor_detector.hpp` | Light bar filtering, pairing and 2D corner points |
| `src/image_tracking.hpp` | 2D pixel tracking and prediction |
| `src/pose_tracking.hpp` | Calibration loading, IPPE PnP, 3D tracking and prediction |
| `src/mvs_camera.hpp` | MVS USB camera wrapper; change this for another camera |
| `src/ros_nodes.cpp` | The four C++ ROS 2 nodes |
| `config/blue_vision_ros.yaml` | Camera settings and detection thresholds, read at startup |
| `config/pose_camera.example.yml` | Disabled template for your own PnP calibration |
| [`msg/`](https://github.com/zhuge-Tom/RDK/tree/main/msg) | Typed armor, pose and track messages |
| [`scripts/`](https://github.com/zhuge-Tom/RDK/tree/main/scripts) | Deploy, start, browser, calibration and static sampling scripts |
| [`CALIBRATION.md`](https://github.com/zhuge-Tom/RDK/blob/main/CALIBRATION.md) | Checkerboard, photo screening and light bar measurement steps |
| [`ROS2.md`](https://github.com/zhuge-Tom/RDK/blob/main/ROS2.md) | Messages, topics and diagnostic commands |
| `docs/measurements/2026-11-static/` | Raw static range data and armor photos |

## Good to know

- Static range means at 1.00, 1.50, 2.00 and 2.50 m were about 1.002, 1.480, 1.993 and 2.479 m (10 s, 50 samples each). A test near 3 m was set aside because the tape reached the armor's side.
- The author still calls range accuracy unverified. The 16-photo calibration fit has about 0.189 px RMS, which is not a range error. PnP used a light bar spacing of about 0.13 m and a length of 0.059 m.
- Armor rotated about 90 degrees is not supported. Exact angle and close-range limits were not measured.
- Only 2D detection and prediction run by default; PnP needs a calibration file. The included `config/pose_camera.rdk-hikrobot-debug.yml` fits only the author's camera and fixed lens state.
- Detection uses color thresholds and light bar geometry tuned for this setup. Defaults are 3500 us exposure, gain 2, 30 FPS requested, 960 px processing width and 100 ms prediction.
- The camera wrapper opens the first USB camera it finds. Other models, GigE cameras or pixel formats need code changes in `src/mvs_camera.hpp`.
- Range and speed are relative to the camera. There is no IMU or odometry compensation, whole-robot rotation model or control output, so aiming and firing must be added.
- The author reports all seven CTest groups passing on the RDK and about 30 FPS in a live red test. When upgrading, rebuild all messages and nodes, since `Armors` and `VisionResult` gained a `diagnostics_json` field.
- MIT license. The `pc-direct-hikrobot` branch covers a camera plugged straight into the PC. The README is in Chinese; change the network interface name, addresses and paths in its commands to match your setup.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
