# Baldr: armor plate and power rune vision code, Evolution (GUET), season 2021

<!-- source: https://github.com/freezing00/Baldr -->
<!-- section: vision/auto-aim -->
<!-- about: C++ vision code from Evolution (GUET) for 2021 robots: armor plate and power rune aiming, anti-spin logic, digit classifier and STM32 serial protocol. -->

C++ auto-aim program by team Evolution of Guilin University of Electronic Technology for its regular 2021 robots. It detects and tracks armor plates, reads their numbers, leads moving and spinning targets, aims at the power rune, and sends yaw and pitch to an STM32. Full source, trained models and config files are included.

[Repository](https://github.com/freezing00/Baldr) · C++ · Evolution (Guilin University of Electronic Technology) · 2021 · license: Non-commercial, credit required · last change 2021-10-01

## What you need

- Dahua industrial camera, 1920x1200 at 150 fps
- 8 mm or 12 mm lens
- Dahua camera driver MV Viewer 2.2.5
- OpenCV 4.5.0 (the code uses its KCF tracker)
- Windows 64-bit with Visual Studio 2019 (used for testing)
- Ubuntu 20.04 with gcc (used on the robot)
- STM32 main controller on a USB serial link that sends gimbal yaw and pitch
- Eigen 3.3.7 (bundled in `include/`)

## Build and run

1. Install OpenCV 4.5.0 and the Dahua driver MV Viewer 2.2.5. The README links to the driver download.
2. On Windows, open `Baldr.sln` in Visual Studio 2019 and select the Release configuration.
3. On Ubuntu, build with gcc. A `CMakeLists.txt` and a `Baldr.pro` are in the top folder, but the README gives no build commands.
4. Set the parameters in `visionData/`: `codeSet.yml` (code settings), `cameraConfigurationData.yml` (camera settings per mode), `installData.yml` (camera mounting).
5. Tune detection in `armorPara.yml` and `buffPara.yml`. Plate dimensions are in `armorData.yml`.
6. Make the STM32 firmware follow the serial frames described in the README: 18 bytes to the computer, 16 bytes back.

## Where things are

| Path | What is there |
|---|---|
| [`Src/main.cpp`](https://github.com/freezing00/Baldr/blob/main/Src/main.cpp) | Entry point: starts the camera stream and creates the threads |
| [`Src/armor/armorDistinguish.cpp`](https://github.com/freezing00/Baldr/blob/main/Src/armor/armorDistinguish.cpp) | Armor plate detection and KCF tracking |
| [`Src/armor/bpPredict/net.cpp`](https://github.com/freezing00/Baldr/blob/main/Src/armor/bpPredict/net.cpp) | Small neural network that classifies the plate number |
| [`Src/buff/buffDistinguish.cpp`](https://github.com/freezing00/Baldr/blob/main/Src/buff/buffDistinguish.cpp) | Power rune detection, method 1 |
| [`Src/buff/buffTest.cpp`](https://github.com/freezing00/Baldr/blob/main/Src/buff/buffTest.cpp) | Power rune detection, method 2 |
| [`Src/angle/angleFactory.cpp`](https://github.com/freezing00/Baldr/blob/main/Src/angle/angleFactory.cpp) | Angle solving service that produces the two gimbal angles |
| [`Src/angle/CoordinateSolver/`](https://github.com/freezing00/Baldr/tree/main/Src/angle/CoordinateSolver) | Separate coordinate solvers for armor plates and the power rune |
| [`Src/angle/KalmanPredict/`](https://github.com/freezing00/Baldr/tree/main/Src/angle/KalmanPredict) | Kalman filter code |
| [`Src/serial/serial.cpp`](https://github.com/freezing00/Baldr/blob/main/Src/serial/serial.cpp) | Serial link to the STM32; CRC code is in `CRC.h` |
| [`Src/camera/`](https://github.com/freezing00/Baldr/tree/main/Src/camera) | Camera streaming, camera settings and calibration |
| [`visionData/`](https://github.com/freezing00/Baldr/tree/main/visionData) | YAML settings, calibration data, saved images and video |
| [`tools/`](https://github.com/freezing00/Baldr/tree/main/tools) | Scripts for auto update, process watchdog and forced stop, plus SVM training code |

## Good to know

- Number classifier: 20x20 input, one hidden layer of 64 nodes, tanh, 7 classes (hero, engineer, two infantry numbers, outpost, base, sentry). It replaced an SVM, which was demanding about training samples and needs several classifiers for multiple classes.
- Armor lead: positions are rotated into a gyro-fixed frame, cleaned of outliers and Kalman filtered. Speed and acceleration come from differences, and projectile flight time is found by iteration.
- The gimbal lags about 100 ms when following a moving target. The code compensates for this, but the aim reacts late when a target suddenly changes direction.
- Anti-spin: repeated plate switches in the same direction turn the mode on. It then aims at the average of the positions recorded before and after switches, roughly the center of the spinning robot.
- Power rune: the small rune gets a fixed lead angle that the operator can adjust. For the large rune, a sine speed curve is estimated (method 1 fits the first 40 frames) and integrated over the delay.
- The SVM check for the rune center worked poorly. Method 2 drops it and uses size limits only, which was enough in matches but needs tuning on site. The authors advise loose limits and careful image thresholds.
- The README conflicts with itself: one line says trajectory and gimbal angles are solved on the STM32, while the protocol table says vision solves the yaw and pitch it sends. The frame header is also given as both 0xD4 and 0xAD. Check `Src/serial/`.
- No license is stated, and the last change was on 2021-10-01. The README gives no accuracy or processing speed figures and does not name the onboard computer; a struct name, `TX2CmdStruct`, hints at a Jetson TX2.
- For another robot, expect to redo the camera calibration, mounting data, thresholds and serial protocol. The camera code relies on the Dahua SDK, so another camera brand needs a new capture layer.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
