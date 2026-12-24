# RM_2021: infantry vision code for auto-aim and power rune, Wild Wolf, season 2021

<!-- source: https://github.com/roboxxltd/RM_2021 -->
<!-- section: vision/auto-aim -->
<!-- about: Wild Wolf's 2021 infantry vision code in C++ and OpenCV 4.1.0: armor auto-aim, power rune detection and prediction, fire control and a documented STM32 serial protocol. -->

C++ and OpenCV vision program for an infantry robot by the Wild Wolf team (Guangzhou College of South China University of Technology). It detects armor plates and the power rune, computes gimbal angles and sends aim and fire data to an STM32 over serial. The README explains the rune part in detail but not the armor part.

[Repository](https://github.com/roboxxltd/RM_2021) · C++ · wild wolf (Guangzhou City University of Technology) · 2021 · license: not stated · last change 2021-07-21

## What you need

- Ubuntu 18.04
- OpenCV 4.1.0
- GCC
- VSCode 1.53.0
- Onboard computer: Intel NUC8i5BEK4
- Camera: MindVision MV-SUA134GC-T with driver library `libMVSDK.so`
- USB to TTL serial adapter
- STM32 embedded controller that speaks the team's serial protocol

## Build and run

1. On Ubuntu, open the repository in VSCode.
2. In the `.vscode` folder, correct the paths in the build task file (the README calls it `task.json`): the camera driver `libMVSDK.so` and the output executable `run.o`.
3. In `debug_control.h`, set `CAMERA_OR_VEDIO` to choose camera or video file input, and `CAMERA_CONFIG` to choose the camera settings.
4. Set `CAMERA_PARAM_FILE` to the absolute path of the calibration file `cameraParams_last.xml`.
5. Use `MY_COLOR` and `MY_MODE` to choose manual or serial control of team color and run mode.
6. Build and run from VSCode with GDB.
7. For tuning, turn on `IS_PARAM_ADJUSTMENT` for sliders, `SHOW_OUTPUT_IMG` and `SHOW_BIN_IMG` for images, and `SHOW_SERIAL_INFORMATION` for serial data.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/roboxxltd/RM_2021/blob/master/README.md) | Rune algorithm, serial frame tables, debug switches and known problems (Chinese) |
| [`main.cpp`](https://github.com/roboxxltd/RM_2021/blob/master/main.cpp) | Program source file at the top level; likely the entry point |
| [`.vscode/`](https://github.com/roboxxltd/RM_2021/tree/master/.vscode) | Build and debug settings with paths that must be corrected |
| [`Basis/`](https://github.com/roboxxltd/RM_2021/tree/master/Basis) | Not described in the README; contents not checked |
| [`Model/`](https://github.com/roboxxltd/RM_2021/tree/master/Model) | Not described in the README; by name, possibly the detection modules |
| [`Tools/`](https://github.com/roboxxltd/RM_2021/tree/master/Tools) | Not described in the README; contents not checked |
| [`Image/`](https://github.com/roboxxltd/RM_2021/tree/master/Image) | Not described in the README; by name, images |
| [`bin/`](https://github.com/roboxxltd/RM_2021/tree/master/bin) | Not described in the README; by name, build output |

## Good to know

- The README's folder tree (`armor`, `detect_buff`, `control`, `serial`, `solve_PNP` and others) does not match the top level (`Basis/`, `Model/`, `Tools/`). Search by file name, such as `debug_control.h` or `buff_detect.cpp`.
- Data to the STM32 is 13 bytes: 0x53, target found, fire, yaw sign, yaw low and high byte, pitch sign, pitch low and high byte, depth low and high byte, CRC, 0x45. Angle and depth units and the CRC type are not given.
- Data from the STM32 is 5 bytes: 0x53, color, mode, robot ID, 0x45. Color: 0 own team red, 1 own team blue, 2 both (debug). Mode: 0 auto-aim, 1 small rune, 2 large rune, 3 base. Robot ID: 0 hero, 1 engineer, 2 infantry, 3 drone, 4 sentry.
- Rune detection: red/blue channel difference mask combined with a gray threshold, parent and child contours, ellipse fits, then an angle limit (80-110 degrees in the text, 80-100 in the code shown). Areas beside the armor plate show if a blade is already activated.
- Small rune prediction adds a fixed lead angle. Large rune prediction filters angle and angular speed with a Kalman filter, fits a speed function and corrects its phase for filter delay.
- Rune control sends one of four commands: fire, reset, follow or do not follow. Reset sweeps the gimbal up and down for a set time after the target is lost.
- Known problem: most thresholds depend on light, so strong or natural light forces repeated retuning. Rune prediction also needs the circle center, whose search depends on the armor plate detection.
- Known problems: slow tracking of targets that change speed, single-thread processing, and target loss when the gimbal follows the rune plate to its top position. The team suggests a camera on the chassis.
- No license is stated, and the README gives no frame rate, hit rate or range. Contour size limits are fixed pixel values, so expect to retune them and recalibrate for another camera or lens.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
