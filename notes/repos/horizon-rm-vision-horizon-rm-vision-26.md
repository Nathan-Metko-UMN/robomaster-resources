# Horizon_Rm_Vision_26: C++ auto-aim for all robot types, team Horizon, season 2026

<!-- source: https://github.com/Horizon-Rm-Vision/Horizon_Rm_Vision_26 -->
<!-- section: vision/auto-aim -->
<!-- about: C++ auto-aim and power rune code for all robot types by team Horizon (2026), based on Tongji's sp_vision_25, with OpenVINO and TensorRT 10 inference and optional ROS 2. -->

Vision-side auto-aim and power rune code by team Horizon for infantry, hero, sentry and drone, built on Tongji's sp_vision_25. It covers cameras, calibration, detection, tracking, aim planning, fire decision, serial link and module tests. Gimbal firmware is not in the file list.

[Repository](https://github.com/Horizon-Rm-Vision/Horizon_Rm_Vision_26) · C++ · Horizon (North China University of Science and Technology) · 2026 · license: MIT · last change 2026-07-12

## What you need

- Ubuntu 22.04 (20.04 should work in theory, not tested)
- x86 mini PC (OpenVINO only or full build) or Jetson Orin Nano 8GB (full build only)
- MindVision, Daheng or HikRobot industrial camera with its SDK; USB cameras optional for sentry all-round perception
- OpenVINO 2024 or newer
- Full build only: CUDA 11/12, cuDNN 8/9, TensorRT 10, OpenCV 4 with CUDA
- Ceres 2.2.0, Eigen 3.4.0, fmt 8.1.1, yaml-cpp, spdlog, nlohmann-json3
- CMake 3.16 or newer, g++ 11/12
- USB serial link to the embedded controller (USB2CAN support is due to be removed)
- Optional: ROS 2 for sentry navigation; NoMachine and PlotJuggler for debugging

## Build and run

1. Install the camera SDK, OpenVINO, Ceres and the apt packages listed in `readme.md`. The README points to `install.md` for the detailed build environment setup.
2. Build with `cmake -B build`, then `make -C build/ -j$(nproc)`. The root also has `build_hero.sh`, `build_mec_infantry.sh`, `build_omni_plane.sh` and `build_sentry.sh`; the README does not explain them.
3. Run the recorded-video demo: `./build/auto_aim_test`.
4. Give serial access with `sudo usermod -a -G dialout $USER`. For a fixed port name, add a udev rule in `/etc/udev/rules.d/99-usb-serial.rules` with `SYMLINK+="gimbal"`, then reload the udev rules.
5. Choose or edit the robot's YAML file in `configs/`, then calibrate camera intrinsics and hand-eye with the programs in `calibration/`.
6. On a Jetson without a display, set `ui.web.enabled: true` plus the debug PC's `host` and `port: 9878` in the YAML file.
7. On the debug PC: `cd web_ui_receiver`, `pip install -r requirements.txt`, `python3 receiver.py --host 0.0.0.0 --port 9878`.
8. For start at boot, install `screen`, make the autostart script executable, and add a `.desktop` file in `~/.config/autostart/` whose `Exec` is the absolute script path.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/Horizon-Rm-Vision/Horizon_Rm_Vision_26/blob/main/readme.md) | Setup, architecture and the trajectory-based aiming theory |
| [`install.md`](https://github.com/Horizon-Rm-Vision/Horizon_Rm_Vision_26/blob/main/install.md) | Build environment setup |
| [`configs/`](https://github.com/Horizon-Rm-Vision/Horizon_Rm_Vision_26/tree/main/configs) | One YAML configuration file per robot |
| [`src/`](https://github.com/Horizon-Rm-Vision/Horizon_Rm_Vision_26/tree/main/src) | Main programs, such as `standard_mpc.cpp`, `sentry.cpp`, `uav.cpp`, and debug versions |
| `tasks/auto_aim/` | Auto-aim algorithms |
| `tasks/auto_buff/` | Power rune algorithms |
| `tasks/omniperception/` | All-round perception algorithms |
| [`io/`](https://github.com/Horizon-Rm-Vision/Horizon_Rm_Vision_26/tree/main/io) | Hardware layer: cameras, controller board, CAN and commands |
| [`calibration/`](https://github.com/Horizon-Rm-Vision/Horizon_Rm_Vision_26/tree/main/calibration) | Capture, camera intrinsic and hand-eye calibration programs, with a manual |
| [`tests/`](https://github.com/Horizon-Rm-Vision/Horizon_Rm_Vision_26/tree/main/tests) | Separate test programs for camera, detector, gimbal, planner, firing and ROS |
| [`tools/`](https://github.com/Horizon-Rm-Vision/Horizon_Rm_Vision_26/tree/main/tools) | Kalman filter, trajectory solver, logger, recorder, plotter and UI manager |
| [`sp_msgs/`](https://github.com/Horizon-Rm-Vision/Horizon_Rm_Vision_26/tree/main/sp_msgs) | ROS message package with its own README |

## Good to know

- Horizon's additions to sp_vision_25: TensorRT 10 inference, Daheng cameras, its own message format, hero trajectory code from HUST, debug UI, new outpost recognition, automatic serial port and enemy color, a gimbal simulator, and sentry navigation via the serial node.
- The planner slows the gimbal before the target armor plate switches, keeping acceleration within the gimbal's limit. It uses TinyMPC, with solve time under 1 ms, and sends speed and acceleration as feedforward.
- Reported kill times against a 300 HP infantry at 2 m: about 8 s at 7 rad/s and about 10 s at 14 rad/s. Steady-state tracking error on one plate is under 0.01 rad.
- The README reports a best hit rate of 39.6% for infantry 3 and 4 at the 2025 national finals. These results predate this 2026 repository, and much of the text appears to be carried over from sp_vision_25, so do not read them as 2026 results.
- The README says only infantry used the planner at the 2025 finals; hero, sentry and drone were future work. It does not say whether that changed for 2026.
- The robot's own movement is not compensated, so first shots can miss a still target while driving. Wheel odometry is listed as future work.
- For another robot, match the serial protocol to your firmware, recalibrate the camera, and set the YAML values. Delays other than image processing are one tuned parameter, about 15 ms.
- TensorRT-only builds are not supported on x86. With Intel GPU asynchronous inference, display resolution is limited to 1920x1080 at 24 Hz.
- MIT license. README text is Chinese, and some details lag the code: it lists `SPSREMU_V9.py` while the root has `SPSREMU_V10.py`, and its autostart example still uses an sp_vision_25 path.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
