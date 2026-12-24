# cool-sentry: single-camera armor plate auto-aim cut down from Tongji sp_vision_25

<!-- source: https://github.com/BoLixxi/cool-sentry -->
<!-- section: vision/auto-aim -->
<!-- about: C++17 armor plate auto-aim for one Hikrobot USB camera and a C board, cut down from Tongji sp_vision_25; live fire and navigation are untested. -->

Auto-aim for 3V3 and 1V1 matches, trimmed from Tongji SuperPower's sp_vision_25 by a team the README does not name. It detects and tracks armor plates with one Hikrobot USB camera, predicts trajectory and sends gimbal and fire commands to a C board over USART. Not yet proven with live fire.

[Repository](https://github.com/BoLixxi/cool-sentry) · C · license: MIT · last change 2026-10-17

## What you need

- One Hikrobot USB camera and its SDK (`/opt/MVS/lib/64` is preferred)
- C board connected by USART
- x86_64 or aarch64 computer; bring-up was done on Ubuntu
- C++17 compiler and CMake
- OpenVINO Runtime
- OpenCV, Eigen3, libusb
- fmt, spdlog, yaml-cpp, nlohmann-json
- Python 3 for the virtual serial test
- Optional: ROS 2 and `sp_msgs` for the navigation library

## Build and run

1. Install the libraries. If the Hikrobot SDK is not in `/opt/MVS/lib/64`, set the CMake option `HIKROBOT_SDK_LIB_DIR`.
2. From the project root, configure: `cmake -S . -B build_clean -DBUILD_DEBUG_TOOLS=ON`. If OpenVINO is not found, add `-DOpenVINO_DIR=<install dir>/runtime/cmake`.
3. Build: `cmake --build build_clean -j2`.
4. Test without hardware: `./build_clean/auto_aim_test --display=false -e=30` for offline replay, and `python3 tests/cboard_serial_test.py ./build_clean/cboard_serial_probe` for the serial link.
5. Edit `configs/standard3.yaml`: `serial_port`, `baudrate`, `enemy_color`, `auto_fire`, and `bullet_speed` (default 23 m/s, replace with your measured value).
6. Check the camera with `./build_clean/camera_test -d`, then detection with `./build_clean/camera_detect_test configs/standard3.yaml`. Neither needs the C board.
7. Check C board attitude data with `./build_clean/cboard_test configs/standard3.yaml`. It sends no gimbal or fire commands.
8. Start the full program from the project root: `./build_clean/standard configs/standard3.yaml`.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/BoLixxi/cool-sentry/blob/main/readme.md) | Build steps, reading order, debug tools, USART frame tables and validation status (Chinese) |
| [`auto-aim/`](https://github.com/BoLixxi/cool-sentry/tree/main/auto-aim) | By its name, the auto-aim code; the README's `src/`, `io/`, `tasks/` and `configs/` are not at the top level |
| [`ele-con/`](https://github.com/BoLixxi/cool-sentry/tree/main/ele-con) | By its name, the embedded control code for the C board |
| [`navigation/`](https://github.com/BoLixxi/cool-sentry/tree/main/navigation) | Its `README.md` covers the dual link (navigation on USB, vision on USART), a Windows bare-board check and small-computer deployment |
| [`interfaces/`](https://github.com/BoLixxi/cool-sentry/tree/main/interfaces) | Contents not described in the README |
| [`docs/`](https://github.com/BoLixxi/cool-sentry/tree/main/docs) | Documentation; contents not listed in the README |
| [`CMakeLists.txt`](https://github.com/BoLixxi/cool-sentry/blob/main/CMakeLists.txt) | Top-level build file |
| [`LICENSE`](https://github.com/BoLixxi/cool-sentry/blob/main/LICENSE) | MIT license, kept from the original authors |

## Good to know

- Status text conflicts: the top says real attitude reception, Hikrobot capture and model inference were verified on Ubuntu; a later section lists live camera and real-board USART as not done. Navigation and live fire are listed as unverified.
- Offline replay ran 31 frames without a window, but the log showed target divergence. Tracking parameters and accuracy still need work.
- Paths in the README do not match the top-level folders, so the text may predate a reorganization. Locate the right project root before running the commands.
- Pipeline: YOLO detection (YOLOv5 by default, three armor plate models included), light-bar refinement and digit classification, PnP, EKF tracking, then trajectory and lead compensation.
- Old USART protocol: receives 19 bytes (`55 AA`, four float32 quaternion values in x, y, z, w order, checksum); sends 16 bytes (`AA 55 01`, control, shoot, yaw and pitch in radians, checksum).
- A newer embedded framework uses SeaSky frames at 921600 baud with `configs/sentry_step1.yaml`, auto-fire off by default. Do not mix it with the `standard3.yaml` protocol.
- The attitude frame carries no muzzle speed, enemy color or mode. The README says the old firmware's command parser is not wired to the gimbal and shooter tasks; add an enable condition and command timeout when connecting it.
- For another robot, redo camera intrinsics, hand-eye calibration, gimbal axis directions and offsets. The authors did not recalibrate during this cleanup.
- Removed from the original: power rune, omnidirectional multi-camera perception, drone and sentry entry points, MPC, multithreaded auto-aim and other camera drivers. ROS 2 navigation is off by default and its two subscribers return empty lists.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
