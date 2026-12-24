# sp_vision_learn: Tongji SuperPower 2025 auto-aim, third-party port from CAN to serial

<!-- source: https://github.com/Arcueid-creater/sp_vision_learn -->
<!-- section: vision/auto-aim -->
<!-- about: Third-party copy of Tongji SuperPower's ROS-free 2025 auto-aim in C++, with the STM32 link changed from CAN to USB serial and migration notes included. -->

Third-party copy of the ROS-free C++ auto-aim that Tongji University's SuperPower team used in 2025. It covers detection, whole-robot tracking, trajectory planning and fire control, plus power rune code. The copy moves the STM32 link from CAN to USB serial. The README is still the original Tongji text.

[Repository](https://github.com/Arcueid-creater/sp_vision_learn) · C · 2025 · license: MIT · last change 2026-04-29

## What you need

- Ubuntu 22.04
- Onboard computer: NUC12WSKI7 (i7-1260P, 16 GB) in the original setup
- Camera: Hikrobot MV-CS016-10UC with Hikrobot 6 mm lens
- Embedded controller: RoboMaster Development Board Type C (STM32F407), built-in BMI088 IMU
- Link to controller: micro-USB virtual serial port (USB2CAN is the older option)
- MindVision SDK or HikRobot SDK (MVS V2.1.2 linked)
- OpenVINO (2024 docs linked) and Ceres
- apt packages: OpenCV, fmt, Eigen3, spdlog, yaml-cpp, libusb-1.0, nlohmann-json3, can-utils, screen
- Optional: Intel GPU compute runtime 23.09.25812.14 for GPU inference

## Build and run

1. Install the camera SDK, OpenVINO, Ceres and the apt packages listed in section 3.2 of `readme.md`.
2. Build: `cmake -B build`, then `make -C build/ -j$(nproc)`. A `CMakeCache.txt` is committed at the top level; if CMake reports a path mismatch, delete it first.
3. Run the recorded-video demo: `./build/auto_aim_test`.
4. Allow serial access: `sudo usermod -a -G dialout $USER`, then log in again.
5. Read the port IDs: `udevadm info -a -n /dev/ttyACM0 | grep -E '({serial}|{idVendor}|{idProduct})'`.
6. Put those IDs in `/etc/udev/rules.d/99-usb-serial.rules` with `SYMLINK+="gimbal"`, reload with `sudo udevadm control --reload-rules` and `sudo udevadm trigger`, then check `/dev/gimbal`.
7. Calibrate the camera and hand-eye transform with the programs in `calibration/`, and set the robot's YAML file in `configs/`.
8. For autostart, create `~/.config/autostart/sp_vision.desktop` with an absolute `Exec` path to `autostart.sh`, and run `chmod +x autostart.sh`.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/Arcueid-creater/sp_vision_learn/blob/main/readme.md) | Original Tongji README: setup, architecture and the trajectory-based aiming theory |
| [`README_MIGRATION.md`](https://github.com/Arcueid-creater/sp_vision_learn/blob/main/README_MIGRATION.md) | Notes on the CAN to serial change; start here for what differs from Tongji's code |
| [`FINAL_PROTOCOL_SUMMARY.md`](https://github.com/Arcueid-creater/sp_vision_learn/blob/main/FINAL_PROTOCOL_SUMMARY.md) | Summary of the final serial protocol |
| [`MIGRATION_CHECKLIST.md`](https://github.com/Arcueid-creater/sp_vision_learn/blob/main/MIGRATION_CHECKLIST.md) | Checklist for the migration |
| [`trans_task.c`](https://github.com/Arcueid-creater/sp_vision_learn/blob/main/trans_task.c) | C source with header `trans_task.h`; by its name, the STM32-side transmit task |
| [`io/`](https://github.com/Arcueid-creater/sp_vision_learn/tree/main/io) | Hardware abstraction layer, including cameras and the controller link |
| [`tasks/`](https://github.com/Arcueid-creater/sp_vision_learn/tree/main/tasks) | Algorithms: `auto_aim`, `auto_buff` (power rune) and `omniperception` |
| [`src/`](https://github.com/Arcueid-creater/sp_vision_learn/tree/main/src) | Application layer: main programs for the different robot types |
| [`configs/`](https://github.com/Arcueid-creater/sp_vision_learn/tree/main/configs) | One YAML configuration file per robot |
| [`calibration/`](https://github.com/Arcueid-creater/sp_vision_learn/tree/main/calibration) | Camera capture, intrinsic calibration and hand-eye calibration |
| [`tests/`](https://github.com/Arcueid-creater/sp_vision_learn/tree/main/tests) | Separate test programs for camera, detector, gimbal link, planner and firing |
| [`tools/`](https://github.com/Arcueid-creater/sp_vision_learn/tree/main/tools) | Shared utilities: CRC, Kalman filter, trajectory solver, logger, plotter, recorder |

## Good to know

- This is not Tongji's own repository. It has 0 stars and was active only on 2026-04-28 and 29. The README reports no test of the serial port on a robot. Compare it with the original, TongjiSuperPower/sp_vision_25.
- The index entry says the serial link uses CRC16 and auto-reconnect and keeps the CAN class interface, so calling code should need few changes. The frame format is in the migration documents, not the README.
- The README lists micro-USB virtual serial as the original project's newer link, so check whether Tongji's own version already meets your need before choosing this port.
- The planner slows the gimbal before the target armor plate switches, keeping acceleration within the gimbal's limit. It solves a quadratic program with TinyMPC in under 1 ms and sends speed and acceleration as feedforward.
- Tongji's results, not this copy's: best hit rate 39.6% on infantry 3 and 4 at the 2025 national finals, and at least 30% when working normally.
- Tongji's kill times against a 300 HP infantry at 2 m: about 8 s at 7 rad/s spin and about 10 s at 14 rad/s. Steady tracking error was under 0.01 rad on a single plate.
- Only infantry used the trajectory planner at the national finals. Hero, sentry and drone were left as future work. The aim does not account for the shooter's own movement, so first shots miss while driving.
- For another robot, redo both calibrations, edit the YAML file, find the gimbal's maximum acceleration (motor torque divided by inertia) and tune the delay offset, about 15 ms on Tongji's robots.
- MIT license. ROS is needed only for the optional navigation interface used by the sentry's chase function.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
