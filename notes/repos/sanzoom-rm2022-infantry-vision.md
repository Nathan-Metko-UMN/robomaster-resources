# IRobot infantry vision code with power rune, RMUC 2022 season

<!-- source: https://github.com/SanZoom/RM2022-Infantry-Vision -->
<!-- section: vision/auto-aim -->
<!-- about: IRobot's 2022 infantry auto-aim code in C++ for Daheng cameras, with armor detection, Kalman prediction and power rune support; anti-spin is unsolved. -->

C++ auto-aim program for an infantry robot by team IRobot (Xidian University). It detects armor plates and the power rune, solves target position, predicts motion and trajectory, and communicates over CAN. It is the full season code, but the author says match results were not very good.

[Repository](https://github.com/SanZoom/RM2022-Infantry-Vision) · C · IRobot (Xidian University) · 2022 · license: Apache-2.0 · last change 2022-10-08

## What you need

- Ubuntu 18.04 or newer
- OpenCV 4.4.0
- Eigen 3.3 or newer
- CMake 3.5 or newer
- Daheng Galaxy camera driver
- Daheng MER series (mercure) camera
- CAN interface that Linux exposes as `can0`, 1 Mbit/s
- IMU that supplies orientation quaternions
- Ceres, for the included but unused EKF; the README dependency list omits it

## Build and run

1. Install OpenCV 4.4.0, Eigen and the Daheng Galaxy camera driver.
2. Build: `mkdir build`, `cd build`, `cmake ..`, `make` (add `-j8` for a parallel build).
3. Set the CAN bitrate: `sudo ip link set can0 type can bitrate 1000000`.
4. Enable the CAN port: `sudo ifconfig can0 up`.
5. Review the parameters in `Configure/Settings.xml` (includes the Kalman Q and R matrices) and `Configure/RuneParam.xml`.
6. Turn debug functions on or off in `Configure/Debug.xml`.
7. Start the program: `./Autoaim`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SanZoom/RM2022-Infantry-Vision/blob/master/README.md) | Chinese overview: dependencies, file tree, build steps, module descriptions |
| [`docs/`](https://github.com/SanZoom/RM2022-Infantry-Vision/tree/master/docs) | Technical report on power rune detection and prediction |
| [`Configure/`](https://github.com/SanZoom/RM2022-Infantry-Vision/tree/master/Configure) | XML settings for debug, power rune and general parameters, plus a `param` entry |
| `src/main.cpp` | Program entry point |
| `src/ImageProgress/` | Multithreading code |
| `src/Armor/` | Armor plate detection, Eigen digit classifier, spin detector |
| `src/Rune/` | Power rune detection and motion curve fitting |
| `src/Solver/` | PnP solver, Kalman predictor and trajectory calculation, unused EKF |
| `src/Serial/` | CAN communication; the serial port version is deprecated |
| `src/mercure/` | Daheng camera wrapper and the bundled `libgxiapi.so` |
| `include/Const/` | Constants and shared structs |
| `include/Rune/README.md` | Separate notes for the power rune module |

## Good to know

- The author lists two unsolved problems: aiming at spinning robots and unstable distance measurement. A `SpinDetector` file exists, but anti-spin is still listed as future work.
- The author also warns of tightly coupled modules, weak overall design, and uneven comments and naming.
- Digits are classified by a CNN written in Eigen. Input is a 28x28 grayscale crop with gamma brightening. The 11 classes are base, hero, engineer, infantry 3 to 5, sentry, outpost and three error classes.
- Armor prediction uses a constant-velocity Kalman filter. IMU quaternions move the target from the camera frame to an inertial frame. Power rune motion is predicted by curve fitting instead.
- The author tried a constant-acceleration model and saw little benefit for the extra parameters. A Ceres-based EKF is included but was not used in the project.
- The power rune technical report was written in one evening, and the author warns it may contain errors. The README also places it in an `Algorithm` folder, which is not in the top-level listing; look in `docs/`.
- The README does not describe the CAN message format, camera calibration, onboard computer model or CNN training, and gives no frame rate, hit rate or range figures. Another robot will need its own calibration, filter tuning and matching CAN protocol.
- The author suggests deep learning detection and a ROS2 structure as next steps. The last repository change was 2022-10-08.
- License: Apache-2.0.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
