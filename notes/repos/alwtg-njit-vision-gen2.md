# NJIT_Vision_Gen2: auto-aim code, Nanjing Institute of Technology, Tongji 2025 base

<!-- source: https://github.com/ALwtg/NJIT_Vision_Gen2 -->
<!-- section: vision/auto-aim -->
<!-- about: Nanjing Institute of Technology's C++ auto-aim for infantry, hero and sentry, based on Tongji's sp_vision_25, with a YOLO11-pose armor detector added for the sentry. -->

C++ auto-aim program for infantry, hero and sentry, run on an onboard computer. Nanjing Institute of Technology adapted it from Tongji University's sp_vision_25 and added a YOLO11-pose armor detector for the sentry. It covers detection, tracking, aim planning, fire decision and calibration.

[Repository](https://github.com/ALwtg/NJIT_Vision_Gen2) · C · Nanjing Institute of Technology · license: MIT · last change 2026-12-20

## What you need

- Ubuntu 22.04
- Onboard computer: Tongji used a NUC12WSKI7 (i7-1260P, 16 GB)
- Camera: Hikrobot MV-CS016-10UC with 6 mm lens (Tongji setup)
- MindVision SDK or HikRobot SDK (MVS 2.1.2 linked)
- Embedded controller: RoboMaster Type C board (STM32F407), its BMI088 used as IMU
- Link to the board: USB virtual serial port (newer) or USB2CAN (older)
- OpenVINO (2024 docs linked) and Ceres
- apt packages: OpenCV, fmt, Eigen3, spdlog, yaml-cpp, libusb, nlohmann-json, screen
- Optional: Intel GPU compute runtime 23.09.25812.14 for GPU inference

## Build and run

1. Install the camera SDK, OpenVINO and Ceres, then the apt packages listed in section 3.2 of `readme.md`.
2. Build: `cmake -B build`, then ``make -C build/ -j`nproc` ``.
3. Run the demo: `./build/auto_aim_test`.
4. Serial access: `sudo usermod -a -G dialout $USER`. Read the port IDs with `udevadm info -a -n /dev/ttyACM0`.
5. Create `/etc/udev/rules.d/99-usb-serial.rules` with your IDs and `SYMLINK+="gimbal"`, reload with `sudo udevadm control --reload-rules` and `sudo udevadm trigger`, then check `ls -l /dev/gimbal`.
6. For USB2CAN, add udev rules that bring up `can0` and `can1` at bitrate 1000000.
7. Autostart: `chmod +x autostart.sh hero.sh`, then create `~/.config/autostart/sp_vision.desktop` with `Exec` set to the absolute path of `autostart.sh`.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/ALwtg/NJIT_Vision_Gen2/blob/main/readme.md) | Tongji's README: setup, architecture and aiming theory, with short local notes on autostart and sentry cameras at the end |
| [`configs/`](https://github.com/ALwtg/NJIT_Vision_Gen2/tree/main/configs) | One YAML configuration file per robot |
| [`src/`](https://github.com/ALwtg/NJIT_Vision_Gen2/tree/main/src) | Application layer: main programs for the different robots |
| [`tasks/`](https://github.com/ALwtg/NJIT_Vision_Gen2/tree/main/tasks) | Function layer: auto-aim, power rune and all-round perception |
| [`io/`](https://github.com/ALwtg/NJIT_Vision_Gen2/tree/main/io) | Hardware layer: cameras and embedded controller link |
| [`calibration/`](https://github.com/ALwtg/NJIT_Vision_Gen2/tree/main/calibration) | Camera intrinsic and hand-eye calibration programs, plus image capture |
| [`tests/`](https://github.com/ALwtg/NJIT_Vision_Gen2/tree/main/tests) | Separate test programs for camera, detector, gimbal, planner and firing |
| [`tools/`](https://github.com/ALwtg/NJIT_Vision_Gen2/tree/main/tools) | Shared code: Kalman filter, trajectory solver, logger, recorder, plotter |
| [`train/`](https://github.com/ALwtg/NJIT_Vision_Gen2/tree/main/train) | Not described in the README; the name suggests detector training files |
| [`camera_setting.sh`](https://github.com/ALwtg/NJIT_Vision_Gen2/blob/main/camera_setting.sh) | Camera setup script, not described in the README |
| [`autostart.sh`](https://github.com/ALwtg/NJIT_Vision_Gen2/blob/main/autostart.sh) | Start script; `hero.sh`, `infantry.sh` and `sentry.sh` sit beside it |
| [`mpc_layout.xml`](https://github.com/ALwtg/NJIT_Vision_Gen2/blob/main/mpc_layout.xml) | Not described in the README; probably a plot layout for tuning the planner |

## Good to know

- The README is Tongji's, so its results are not NJIT's. At the 2025 national finals, Tongji's infantry 3 and 4 reached a best hit rate of 39.6%, and at least 30% when performing normally.
- Tongji's kill times against a 300 HP infantry at 2 m: about 8 s at 7 rad/s spin and about 10 s at 14 rad/s. Delays other than image processing are one tuned parameter, about 15 ms.
- The planner uses TinyMPC to slow the gimbal before the target armor plate switches, within the gimbal's maximum acceleration. Solve time is under 1 ms. It also makes the fire decision.
- Tongji used the planner only on infantry at the national finals. Hero, sentry and drone use was still future work in the README.
- Known limit: the robot's own motion is not modeled, so the first shots at a still target are inaccurate when shooting while driving.
- NJIT's changes, per the library index: YOLO11-pose detector for the sentry, pixel-color red/blue check, armor size in YAML and Python camera tuning tools. The README does not cover them; a dated Chinese development log explains fixes.
- The sentry's USB cameras are told apart by sharpness value, set by udev rules per USB port. In the code excerpt 2 is left and 3 is right; the rules also set 4 on a third port without explanation. Rewrite the rules for your own ports.
- For another robot, change the YAML config, calibration, serial IDs and hard-coded paths. The sample systemd unit uses user `lele` and calls `start_all.sh`, which is not in the top-level file list.
- MIT license. ROS is not needed except for an optional interface to sentry navigation. For the unmodified base, see TongjiSuperPower/sp_vision_25.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
