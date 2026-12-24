# RobotVision_Sirius: C++ auto-aim and power rune vision code, 2023 season (team not stated)

<!-- source: https://github.com/CCongCirno/RobotVision_Sirius -->
<!-- section: vision/auto-aim -->
<!-- about: 2023 C++ vision code for MindVision cameras with armor auto-aim, power rune modules and a byte-by-byte serial protocol; no build instructions in the README. -->

C++ vision program for RoboMaster robots with modules for armor plate detection, power rune, angle solving, Kalman filtering and serial output. The README mainly documents the serial protocol to the embedded controller. The log records armor auto-aim V1.0 on 2023-02-09; the team is not named.

[Repository](https://github.com/CCongCirno/RobotVision_Sirius) · C++ · 2023 · license: MIT · last change 2023-10-04

## What you need

- MindVision industrial camera (SDK headers and udev rules are in `3rdparty/mindvision/linux`)
- Linux computer (the bundled camera files are Linux only)
- OpenCV (version not given in the README)
- UART serial link to the embedded controller
- CMake

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/CCongCirno/RobotVision_Sirius/blob/main/README.md) | Serial packet tables, mode list, value scaling, axis diagram, power rune change pictures, change log |
| [`base/RobotVision_Sirius.cpp`](https://github.com/CCongCirno/RobotVision_Sirius/blob/main/base/RobotVision_Sirius.cpp) | Base source file named after the project; likely the place to start reading |
| [`devices/serial/uart_serial.cpp`](https://github.com/CCongCirno/RobotVision_Sirius/blob/main/devices/serial/uart_serial.cpp) | UART serial code; compare with the README packet tables |
| [`devices/camera/mv_video_capture.cpp`](https://github.com/CCongCirno/RobotVision_Sirius/blob/main/devices/camera/mv_video_capture.cpp) | MindVision camera capture |
| [`module/armor/`](https://github.com/CCongCirno/RobotVision_Sirius/tree/main/module/armor) | Armor plate code: `basic_armor` and `fan_armor` |
| [`module/buff/`](https://github.com/CCongCirno/RobotVision_Sirius/tree/main/module/buff) | Power rune code: `basic_buff` and `new_buff` |
| [`module/angle_solve/`](https://github.com/CCongCirno/RobotVision_Sirius/tree/main/module/angle_solve) | PnP and gimbal angle solving |
| [`module/filter/`](https://github.com/CCongCirno/RobotVision_Sirius/tree/main/module/filter) | Kalman filter |
| [`module/ml/`](https://github.com/CCongCirno/RobotVision_Sirius/tree/main/module/ml) | ONNX inference code and the `mnist-8.onnx` model |
| [`configs/`](https://github.com/CCongCirno/RobotVision_Sirius/tree/main/configs) | XML and YAML settings for camera, armor, power rune, angle solving, filter, ROI, serial and recording |
| [`dependencies.txt`](https://github.com/CCongCirno/RobotVision_Sirius/blob/main/dependencies.txt) | Dependency list; its contents were not reviewed for this note |
| [`scripts/`](https://github.com/CCongCirno/RobotVision_Sirius/tree/main/scripts) | `autoconfig.sh`, `autolocalconfig.sh` and a cpplint pre-commit script |

## Good to know

- The README has no build or run steps. `CMakeLists.txt`, `Makefile`, `start.sh`, `dependencies.txt` and `scripts/autoconfig.sh` exist, so start with those files.
- Packet to vision, 14 bytes: 0 'S' (0x53), 1 color (0 all, 1 red, 2 blue), 2 mode, 3 robot ID, 4-5 yaw, 6-7 pitch, 8-9 yaw gyro acceleration, 10-11 pitch gyro acceleration, 12 muzzle speed in m/s, 13 'E' (0x45). No CRC is listed.
- Robot ID values: 0 hero, 1 drone, 2 engineer, 3 infantry, 4 sentry.
- Mode values: 0 default (basic auto-aim), 1 auto-aim, 2 power rune, 3 hitting the sentry, 4 anti-spinning, 5 recording, 6 drone, 7 sentry, 8 radar station, 9 camera calibration.
- Packet from vision, 15 bytes: 0 'S', 1 armor plate count or rune target found, 2 fire (0/1), 3-4 yaw increment, 5-6 pitch increment, 7-8 predicted x, 9-10 predicted y, 11-12 depth, 13 CRC8, 14 'E'.
- Scaling: angles are int16 at value x 100, low byte first, in degrees. Muzzle speed is uint8 at value x 10, so it tops out at 25.5 m/s. Predicted x and y (pixels) and depth are sent as raw 16-bit values; no depth unit is given.
- The README gives no accuracy, frame rate or hit rate results, and does not explain the detection algorithms. The mode table shows what can be requested, not that every mode is finished.
- For another robot, expect to redo camera calibration and the settings in `configs/camera`, `configs/angle_solve` and `configs/serial`, and to match the packet format on the embedded controller.
- MIT license. Last change was 2023-10-04. The README pictures compare the 2021 power rune with the 2022/2023 version, so check the rune code against current rules.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
