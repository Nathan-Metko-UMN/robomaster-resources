# QYG_SPVision: C++ auto-aim based on Tongji sp_vision_25, with a web debugging page

<!-- source: https://github.com/QYG-Vision/QYG_SPVision -->
<!-- section: vision/auto-aim -->
<!-- about: C++ auto-aim and power rune code built on Tongji's sp_vision_25, with a trajectory planner, calibration tools and a read-only web page for live debugging over a local network. -->

Onboard-computer auto-aim and power rune code from the QYG-Vision group, built on Tongji SuperPower's 2025 sp_vision_25. It covers camera input, armor plate detection, target tracking, aim planning, fire decisions and calibration. The visible addition is a read-only web debugging page. A `QYG_hero` program suggests use on a hero.

[Repository](https://github.com/QYG-Vision/QYG_SPVision) · C++ · license: MIT · last change 2026-09-12

## What you need

- Ubuntu 22.04
- Onboard computer: NUC12WSKI7 (i7-1260P, 16 GB)
- Camera: Hikrobot MV-CS016-10UC with Hikrobot 6 mm lens
- Embedded controller: RoboMaster Development Board Type C (STM32F407), using its BMI088 IMU
- Link to the board: MicroUSB virtual serial port (newer) or USB2CAN (older)
- MindVision SDK or HikRobot SDK (linked version MVS 2.1.2)
- OpenVINO (2024 docs linked) and Ceres
- apt packages: OpenCV, fmt, Eigen3, spdlog, yaml-cpp, libusb-1.0, nlohmann-json3, can-utils, screen, cmake, g++
- Optional: Intel GPU runtime 23.09.25812.14 for GPU inference; NoMachine and PlotJuggler for debugging

## Build and run

1. Install the MindVision or HikRobot camera SDK, OpenVINO and Ceres, then the apt packages listed in section 3.2 of `readme.md`.
2. Build: `cmake -B build`, then `make -C build/ -j$(nproc)`.
3. Run the demo without a robot: `./build/auto_aim_test`.
4. Serial access: `sudo usermod -a -G dialout $USER`. Read the device IDs with `udevadm info -a -n /dev/ttyACM0`.
5. Put a rule with those IDs and `SYMLINK+="gimbal"` in `/etc/udev/rules.d/99-usb-serial.rules`, reload udev, then check `ls -l /dev/gimbal`.
6. For USB2CAN instead, add udev rules that bring up `can0` and `can1` at 1000000 bit/s.
7. Calibrate with the programs in `calibration/` (image capture, camera intrinsics, hand-eye) and set the robot's YAML file in `configs/`.
8. Autostart: make `autostart.sh` executable and call it by absolute path from a `.desktop` file. The README also gives `systemctl` commands for `rm_vision.service`.

## Where things are

| Path | What is there |
|---|---|
| `web/README.md` | Guide to the web debugging page: quick start, offline synthetic data, safety notes |
| [`CODE_OVERVIEW.md`](https://github.com/QYG-Vision/QYG_SPVision/blob/main/CODE_OVERVIEW.md) | Code overview, judging by its name; contents not checked |
| [`configs/`](https://github.com/QYG-Vision/QYG_SPVision/tree/main/configs) | One YAML configuration file per robot |
| [`src/`](https://github.com/QYG-Vision/QYG_SPVision/tree/main/src) | Main programs; each robot type has its own |
| `tasks/auto_aim/` | Auto-aim algorithms |
| `tasks/auto_buff/` | Power rune algorithms |
| `tasks/omniperception/` | Omnidirectional perception algorithms |
| [`io/`](https://github.com/QYG-Vision/QYG_SPVision/tree/main/io) | Hardware layer |
| [`calibration/`](https://github.com/QYG-Vision/QYG_SPVision/tree/main/calibration) | Camera intrinsic and hand-eye calibration programs |
| [`tests/`](https://github.com/QYG-Vision/QYG_SPVision/tree/main/tests) | Separate test programs for camera, detector, gimbal link, planner, firing and ROS messages |
| [`tools/`](https://github.com/QYG-Vision/QYG_SPVision/tree/main/tools) | Shared code: Kalman filter, trajectory solver, logger, plotter, video recorder, YAML reader |
| [`THIRD_PARTY_NOTICES.md`](https://github.com/QYG-Vision/QYG_SPVision/blob/main/THIRD_PARTY_NOTICES.md) | Third-party notices, by file name; read with `LICENSE` before reuse |

## Good to know

- Most of the README is Tongji's original text. Its results and hardware list describe Tongji's robots, and no measurements from QYG are given.
- Tongji's results: best hit rate 39.6% for infantry 3 and 4 at the 2025 national finals. Kill time against a 300 HP infantry at 2 m was about 8 s at 7 rad/s and about 10 s at 14 rad/s.
- The planner slows the gimbal before the target switches armor plates, using TinyMPC (solve time under 1 ms). It sends speed and acceleration feedforward, and fires only if the predicted aim error after the firing delay is small enough.
- For another robot, expect to redo calibration, the YAML settings and the serial rule. The planner depends on the gimbal's maximum acceleration (motor torque divided by inertia). The remaining delay is one tuned value, about 15 ms at Tongji.
- Limits stated by Tongji: the code ignores the robot's own movement, so the first shots can miss while driving. At the national finals only infantry used the planner; use on hero, sentry and drone is listed as future work.
- ROS is not required for the main program. A ROS interface is included for sentry navigation, to support chasing targets.
- The web page shows live video, state and curves to a laptop on the same local network. It is read-only.
- The board firmware is not described. The README says the project covers the vision group's part, so your embedded controller must implement the matching protocol.
- MIT license. The autostart text mixes a `.desktop` file and a systemd service, and its example path is `/home/rm/rm_vision_2025/`, so adjust it to your setup.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
