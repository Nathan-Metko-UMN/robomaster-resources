# SWJTU Helios 2022 vision code: auto-aim and power rune for sentry, hero and infantry

<!-- source: https://github.com/mhw-Parker/autoaim-rm2022-SWJTU -->
<!-- section: vision/auto-aim -->
<!-- about: SWJTU Helios 2022 C++ vision code for sentry, hero and infantry: classical armor plate detection, MLP digit recognition, Kalman prediction and power rune fitting with Ceres. -->

C++ vision code from team Helios (Southwest Jiaotong University) for sentry, hero and infantry. It covers armor plate detection, digit recognition, motion prediction and power rune aiming. It builds on the team's 2021 code; the README explains the methods but shows no result images.

[Repository](https://github.com/mhw-Parker/autoaim-rm2022-SWJTU) · C++ · Helios (Southwest Jiaotong University) · 2022 · license: not stated · last change 2022-12-05

## What you need

- Computer: NVIDIA Xavier NX or Intel NUC i5
- Cameras: MV-SUA133GC-T and MV-SUA134GC-T (MindVision), the main cameras in 2022
- Camera: Intel RealSense D435
- Camera: KS1A522
- Camera: Dahua A5131CU210 (named in the driver section, not in the hardware list)
- OpenCV with OpenCV Contrib >= 4.5.4
- Eigen >= 3.3.9
- Ceres Solver
- glog

## Build and run

1. Install the listed libraries. The project has a top-level `CMakeLists.txt`, but the README gives no build commands.
2. Start the program with a robot type: `-hero`, `-infantry`, `-sentry` or `-UAV`. Use `-video` to run on a video file instead.
3. Add the target color: `-blue` or `-red`.
4. Set the camera number with `-cameraIndex =` or the video file with `-path =`.
5. Add debug options such as `-origin`, `-boxes` or `-lamp` as needed.
6. Run with `-help` to see all parameters.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/mhw-Parker/autoaim-rm2022-SWJTU/blob/develop/README.md) | Hardware list, libraries, run options and the reasoning behind each algorithm (Chinese) |
| [`main.cpp`](https://github.com/mhw-Parker/autoaim-rm2022-SWJTU/blob/develop/main.cpp) | Top-level C++ source file |
| `Detector/Armor` | Armor plate detection. The README describes two usable versions: ArmorDetector.cpp (older) and armor_detector.cpp (newer rewrite) |
| `Detector/Energy` | Power rune detection |
| `Predictor/Predictor.cpp` | Target prediction |
| `Predictor/EnergyPredictor.cpp` | Power rune prediction: speed fitting and handling of blade switches |
| `Predictor/Predictor.yaml` | Predictor configuration file |
| `Math/SolveAngle` | Coordinate transforms and trajectory model; see the iteratePitch function |
| `Math/RMKF` | Kalman filter code, cited by the README for noise covariance tuning |
| [`Drivers/`](https://github.com/mhw-Parker/autoaim-rm2022-SWJTU/tree/develop/Drivers) | Camera drivers behind one interface, Driver.h: MindVision, RealSense, DAHUA, V4L2KAS, video file |
| [`Serials/`](https://github.com/mhw-Parker/autoaim-rm2022-SWJTU/tree/develop/Serials) | Serial port code |
| [`Thread/`](https://github.com/mhw-Parker/autoaim-rm2022-SWJTU/tree/develop/Thread) | Threads and the thread-safe queue |

## Good to know

- Armor plate detection is classical vision: threshold a grayscale image, fit ellipses to light bars, filter by size, tilt and aspect ratio, check color by red minus blue, then score pairs. It handles several targets per image in about 3 ms on a NUC i5.
- The team states two detection limits: it is not very robust in complex surroundings, and it needs a low camera exposure.
- Digits are read after perspective correction. The team first used an SVM, then an MLP based on work from South China Normal University, and reports that the MLP works better. Both are in NumberClassifier.cpp.
- Aiming uses 4-point PnP and a Kalman filter with an acceleration model. In lab tests the hit rate was best at about 3 m, and close to 70% on moving targets.
- The trajectory model includes only horizontal second-order air drag. It ignores drag on the projectile's vertical drop.
- Power rune detection is adapted from North China University of Science and Technology's 2020 open-source code. Its tuning values are in a .yaml file, so changing them needs no rebuild.
- Power rune speed is filtered, then fitted with Ceres for angular speed, amplitude and phase. The initial phase comes from one detected peak or valley. Fitting takes about 1.5 to 2 s.
- For another robot, set the coordinate translation values from the mechanical drawings, then correct them slightly by testing. The final frame must sit at the gimbal's rotation center and not turn with the chassis.
- Not documented: build commands, operating system, serial protocol and camera calibration. No license is stated. The last change was in December 2022.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
