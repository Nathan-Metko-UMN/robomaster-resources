# vision-code (CVRM 2023): C++ auto-aim framework, ACE, Dongguan University of Technology

<!-- source: https://github.com/pcpengchang/vision-code -->
<!-- section: vision/auto-aim -->
<!-- about: C++ auto-aim and power rune framework from ACE (Dongguan University of Technology), 2023 season, with an OpenVINO four-point model and one config-driven code base for all robot types. -->

Auto-aim and power rune program for the onboard computer, by Peng Chang of ACE for the 2023 season. It grew from a rewrite of the infantry code and uses config files so that all robot types share one code base. The README is a long design document; its author says some parts were left for later.

[Repository](https://github.com/pcpengchang/vision-code) · C · ACE (Dongguan University of Technology) · 2023 · license: MIT · last change 2022-10-09

## What you need

- Computer: Intel NUC 10 i7FNK or DJI Manifold 2
- Camera: Daheng MER-139-210U3 or MindVision MV-SUA134GC-T, 6 mm lens, 640x480 at 150 fps
- IMU: team-made gyro board or DJI Type C development board
- USB to TTL serial adapter, 115200 baud
- Ubuntu 18.04 LTS
- Qt Creator 5.12.0, g++ 7.4 recommended (C++11 or later)
- OpenCV 4.4.0 and Ceres Solver 2.1.0, both built from source
- OpenVINO 2021.4 for the four-point model (Intel only, per the README)
- Eigen (`libeigen3-dev`), fmt, and the Linux driver for the camera

## Build and run

1. Install the libraries and the camera driver. If Eigen is not found, run `sudo ln -s /usr/include/eigen3/Eigen /usr/include/Eigen`.
2. Set your own camera intrinsics and distortion, camera-to-IMU transforms, fixed yaw and pitch offsets, and camera-to-barrel x, y, z offsets.
3. Choose the image source: a video file path, a USB camera such as `/dev/video0`, or a Daheng or MindVision industrial camera.
4. Create a `build` folder next to `ACERMVision.pro`, open the `.pro` file in Qt Creator and point the build directory to `build`.
5. Build in Release. Switch to Debug if something fails, for example if the industrial camera does not open.
6. Adjust exposure, gain, gamma and white balance until armor plate digits are readable. Open the aperture fully, focus for about 2 to 6 m, then lock the lens.
7. For autostart, write a `watchDog.sh` from the README sample, fix its paths, process name and password, make it executable, and add it to Ubuntu Startup Applications.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/pcpengchang/vision-code/blob/main/README.md) | Setup, architecture, algorithms and the reasoning behind them (Chinese) |
| [`ACERMVision.pro`](https://github.com/pcpengchang/vision-code/blob/main/ACERMVision.pro) | Qt project file used to build the program |
| [`configs/`](https://github.com/pcpengchang/vision-code/tree/main/configs) | Configuration files; the README describes XML parameters per robot |
| [`main.cpp`](https://github.com/pcpengchang/vision-code/blob/main/main.cpp) | Program entry point |
| [`thread_task.cpp`](https://github.com/pcpengchang/vision-code/blob/main/thread_task.cpp) | By name, the worker threads: serial receive and send, image capture, image processing |
| [`armor_detector.cpp`](https://github.com/pcpengchang/vision-code/blob/main/armor_detector.cpp) | Armor plate detection |
| [`buff_detector.cpp`](https://github.com/pcpengchang/vision-code/blob/main/buff_detector.cpp) | Power rune detection |
| [`coord_solver.cpp`](https://github.com/pcpengchang/vision-code/blob/main/coord_solver.cpp) | By name, coordinate and angle solving |
| [`filter.cpp`](https://github.com/pcpengchang/vision-code/blob/main/filter.cpp) | Filter code; the README describes Kalman and particle filters |
| [`uart_serial.cpp`](https://github.com/pcpengchang/vision-code/blob/main/uart_serial.cpp) | Serial link to the embedded controller |
| [`video_capture.cpp`](https://github.com/pcpengchang/vision-code/blob/main/video_capture.cpp) | Image input |
| Galaxy/ and MindVision/ | By name, files for the Daheng (Galaxy) and MindVision cameras |

## Good to know

- Two armor plate methods are described: classic light bar matching with digit recognition, and a modified YOLOX-Nano that outputs four corner points, class and color at 416x416 input.
- The author finds classic corner points more precise in most cases, and the network more robust to lighting and partial occlusion. Changing the armor plate sticker design breaks the network.
- The logic against spinning robots is a fallback with about 50% hit rate. It averages positions recorded at plate switches, and the operator decides when to fire. The README says there was no time to tune it.
- Large power rune: Ceres fits all four speed curve parameters, then only the phase, with an RMSE check. The first fit lowers the frame rate. Check the ranges against current rules. Small rune speed "10 rad/s" looks like a typo: the README then uses 60 degrees/s (10 rpm).
- Per the README, a new robot type needs only a new XML config, except for decision logic. Calibration and offsets must still be redone for each robot.
- Industrial cameras take about 5 s to start and run hot. Overheating or an unofficial USB cable can take them offline.
- The sample watchdog script is not usable as is: it has `//` comments, which are not valid in shell, a first line without `#`, a hard-coded sudo password and fixed `/home/ace/` paths.
- The README text available for this note was cut in the inertial frame section, and source files were not opened. The serial packet format, model file location and later sections are unchecked.
- MIT license. Last change was 2022-10-09, so it targets old versions of Ubuntu and OpenVINO. For training, the README recommends the separate repository `RangerOnMars/TUP-NN-Train`.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
