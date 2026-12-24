# GUIDED-DART: stereo green-target ranging and yaw aiming for a dart launcher (Combat)

<!-- source: https://github.com/VINCENT-WHO/GUIDED-DART -->
<!-- section: vision/dart-drone-vision -->
<!-- about: Two-camera C++17 program that detects a green dart target, estimates its distance (accuracy unverified), and exchanges yaw angles with a C board over USB. -->

C++17 program by team Combat that finds a green circular target with two Hikrobot cameras, estimates its distance, and sends an absolute yaw angle for the dart launcher to a C board over USB. Detection is tested on real images; distance accuracy is not verified.

[Repository](https://github.com/VINCENT-WHO/GUIDED-DART) · C++ · Team Combat (Nanjing University of Science and Technology, Jiangyin Campus) · license: not stated · last change 2026-11-15

## What you need

- Two color Hikrobot industrial cameras, 3072x2048 frames, software trigger support
- Rigid stereo mount; the authors use a 99.8 mm baseline
- Linux computer; a desktop session is needed for the preview windows
- Hikrobot MVS SDK installed at `/opt/MVS`
- OpenCV 4
- CMake and a C++17 compiler
- C board connected by micro USB, with matching firmware (only for yaw control)
- Checkerboard with 9x6 inner corners and measured square size, for calibration

## Build and run

1. Build: `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release`, then `cmake --build build -j4`.
2. Close the MVS preview, then run `./build/stereo_range --list` to list cameras. Set your own camera serials, intrinsic files and baseline in place of the authors' values.
3. Run `./build/stereo_range`. Click inside the green circle in each image to set HSV limits, adjust the sliders, and press `w` to save them to `hsv_overrides.yaml`.
4. Press `s` to save at least 10 checkerboard image pairs (15 to 25 advised), varying position, distance and tilt.
5. Calibrate: `./build/stereo_calibrate --pairs=captures --cols=9 --rows=6 --square-mm=18 --output=stereo_extrinsics.yaml`, using your measured square size.
6. In `stereo_config.yaml`, set `extrinsics: "stereo_extrinsics.yaml"` and restart the program.
7. Test the USB link without OpenCV or MVS: `cmake -S . -B build-link -DBUILD_CAMERA_APPS=OFF`, `cmake --build build-link -j4`, `./build-link/vision_yaw_probe --port /dev/ttyACM0`.
8. Hand-align the launcher before first enabling it. Set `vision_yaw_sign` (1 or -1) and `vision_aim_yaw_deg`, run `./build/stereo_range --vision-port=/dev/ttyACM0`, then switch the C board from manual to vision yaw.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/VINCENT-WHO/GUIDED-DART/blob/main/README.md) | Setup, tuning, calibration, USB protocol and troubleshooting, in Chinese |
| [`stereo_config.yaml`](https://github.com/VINCENT-WHO/GUIDED-DART/blob/main/stereo_config.yaml) | Runtime settings: thresholds, exposure, extrinsics file, serial port |
| [`stereo_core.hpp`](https://github.com/VINCENT-WHO/GUIDED-DART/blob/main/stereo_core.hpp) | Data structures, coordinate conventions, units; the README says to read this first |
| [`stereo_core.cpp`](https://github.com/VINCENT-WHO/GUIDED-DART/blob/main/stereo_core.cpp) | Green circle detection, undistortion, triangulation, distance and N/A checks |
| [`main.cpp`](https://github.com/VINCENT-WHO/GUIDED-DART/blob/main/main.cpp) | Capture loop, tuning windows, key commands, CSV output |
| [`mvs_camera.cpp`](https://github.com/VINCENT-WHO/GUIDED-DART/blob/main/mvs_camera.cpp) | Hikrobot camera setup, exposure, triggering, BGR conversion |
| [`stereo_calibrate.cpp`](https://github.com/VINCENT-WHO/GUIDED-DART/blob/main/stereo_calibrate.cpp) | Checkerboard tool that solves rotation and translation between the cameras |
| [`dart_vision_protocol.h`](https://github.com/VINCENT-WHO/GUIDED-DART/blob/main/dart_vision_protocol.h) | USB protocol shared with the C board; must be identical on both sides |
| [`vision_link.cpp`](https://github.com/VINCENT-WHO/GUIDED-DART/blob/main/vision_link.cpp) | USB link code, judging by its name |
| [`vision_yaw_probe.cpp`](https://github.com/VINCENT-WHO/GUIDED-DART/blob/main/vision_yaw_probe.cpp) | Tool to monitor encoder yaw or send one yaw target |
| [`calibration2.yaml`](https://github.com/VINCENT-WHO/GUIDED-DART/blob/main/calibration2.yaml) | Intrinsics of the authors' left camera |
| [`calibration(5-50).yaml`](https://github.com/VINCENT-WHO/GUIDED-DART/blob/main/calibration%285-50%29.yaml) | Intrinsics of the authors' right camera |

## Good to know

- By default the code assumes perfectly parallel cameras. With that model, saved images gave about 78 px reprojection error, so calibrate the stereo extrinsics before trusting any distance.
- The 2 px reprojection limit on ranging was removed. `valid=1` in the CSV only means the geometry could be computed, not that the distance is accurate.
- Yaw uses only the left camera and the encoder yaw from the C board. Distance is not used, and close-range parallax, camera roll/pitch error and trajectory error are not corrected.
- USB packets are 8 bytes each way: 2-byte header, little-endian float32 yaw in degrees, CRC-16/CCITT-FALSE. There is no sequence number or timestamp.
- Yaw targets are absolute from the mechanical zero, with a default range of +/-6 degrees. The C board drops a target after 500 ms without an update; 20 to 50 Hz is advised. Vision never triggers firing.
- In a 60-frame test both cameras detected the target every time, but none of those frames passed the old 2 px limit. New single-camera calibration RMS is 0.41 px left and 0.33 px right.
- Cameras are triggered by two consecutive software calls, not in hardware sync, and exposure is 60 ms. Fast motion can cause blur and ranging error.
- Use one main green target. Other green objects can cause false matches, and no yaw is sent if the left camera sees several valid targets. HSV limits depend on lighting and exposure.
- The C board firmware is in a separate control repository that the README does not link. No license is stated. The README also mentions a single-camera calibration tool that is not in the file list.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
