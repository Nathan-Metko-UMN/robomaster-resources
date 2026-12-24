# Armor (Cooryn): armor plate detection, PnP pose and EKF prediction in C++

<!-- source: https://github.com/Cooryn/Armor -->
<!-- section: vision/armor-detection -->
<!-- about: C++17 armor plate detection with PnP pose and one-plate or four-plate EKF prediction on video or camera; serial and gimbal control are unfinished. -->

Vision program that finds armor plates in video or camera images, solves their 3D pose, and predicts motion with a one-plate or four-plate EKF. It saves annotated video and data logs. Published by GitHub user Cooryn, team not stated. Frame conversion, serial link and gimbal control are unfinished.

[Repository](https://github.com/Cooryn/Armor) · C++ · license: not stated · last change 2026-10-14

## What you need

- C++17 compiler
- CMake (version not stated in README)
- OpenCV (version not stated in README)
- Eigen (version not stated in README)
- Python for plots and data analysis; a `requirements.txt` is included
- Windows, for the current camera capture and serial code
- A video file or a camera; no camera model is named
- Camera calibration parameters and armor plate dimensions for PnP

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Cooryn/Armor/blob/main/README.md) | Chinese overview: pipeline, module table, current status and limits |
| [`CMakeLists.txt`](https://github.com/Cooryn/Armor/blob/main/CMakeLists.txt) | Build definition; check here for library versions and target names |
| [`setup.ps1`](https://github.com/Cooryn/Armor/blob/main/setup.ps1) | PowerShell script, not described in the README; read it before running |
| [`requirements.txt`](https://github.com/Cooryn/Armor/blob/main/requirements.txt) | Python package list |
| [`src/`](https://github.com/Cooryn/Armor/tree/main/src) | By the README's layout, sources for the modules and two entry programs: `Armor.cpp` (full pipeline) and `Armor_detect.cpp` (no EKF) |
| [`include/`](https://github.com/Cooryn/Armor/tree/main/include) | By the README's layout, headers declaring the module interfaces, such as `solver`, `predictor_single`, `predictor_armor` |
| [`plot/`](https://github.com/Cooryn/Armor/tree/main/plot) | Likely the Python plotting scripts, judging by the name |
| [`data/`](https://github.com/Cooryn/Armor/tree/main/data) | Not described in the README |
| [`output/`](https://github.com/Cooryn/Armor/tree/main/output) | Not described in the README; the name suggests saved videos and logs |
| [`assets/`](https://github.com/Cooryn/Armor/tree/main/assets) | Not described in the README |

## Good to know

- The README gives no build or run commands, library versions, or configuration steps. Start with `CMakeLists.txt` and `setup.ps1`.
- Detection is classical, not a neural network: color difference and brightness thresholds, light-bar filters on area, aspect ratio, fill and direction, then scored pairing. The README mentions no plate number recognition.
- PnP candidates are filtered by positive depth, reprojection error and short-term orientation continuity before they reach the EKF.
- The one-plate EKF estimates 3-axis position, velocity, orientation and angular rate. The four-plate EKF estimates chassis center motion, rotation and geometry, and fuses several visible plates.
- Video playback, and camera use with no embedded controller, run in the camera frame. With a controller connected, attitude feedback converts poses to the base frame before the EKF.
- Not ready to aim a robot: camera mounting calibration, communication and closed-loop hardware tests are incomplete. The author says offline simulation does not prove hardware control.
- It mainly handles one target robot and has no full identity tracking for several robots. Sudden motion or long detection gaps can make the prediction drift.
- Light, blur and occlusion affect detection. The README reports no accuracy, frame rate or latency figures.
- No license is stated, so reuse terms are unclear; ask the author before copying code. The repository has 0 stars and last changed on 2026-10-14.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
