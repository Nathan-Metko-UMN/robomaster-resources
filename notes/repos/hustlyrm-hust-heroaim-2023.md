# HUST_HeroAim_2023: hero auto-aim program, Langya team (HUST), season 2023

<!-- source: https://github.com/HUSTLYRM/HUST_HeroAim_2023 -->
<!-- section: vision/auto-aim -->
<!-- about: C++ hero auto-aim from HUST's Langya team (2023) with OpenVINO detection, PnP, an extended Kalman filter and timed shots at the rotating outpost; no build guide. -->

C++ auto-aim program for the hero robot, written by the Langya team of Huazhong University of Science and Technology for the 2023 season. It covers fixed-point shooting, motion prediction and a timed-shot mode for the rotating outpost. The code is kept simple for reading; build and setup steps are missing.

[Repository](https://github.com/HUSTLYRM/HUST_HeroAim_2023) · C++ · LANGYA (Huazhong University of Science and Technology) · 2023 · license: Technical exchange only; no commercial use without permission · last change 2024-03-04

## What you need

- Daheng industrial camera (model not stated)
- 8 mm lens
- Intel NUC11 onboard computer
- Serial link (protocol not described in the README)
- GCC 11.4.0
- OpenVINO 2021.4 (2023.0 also tested)
- OpenCV 4.7.0, Eigen 3.4.0, Sophus 1.22.10
- Ceres Solver 2.1.0
- Glog and Jsoncpp (versions not stated)

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HUSTLYRM/HUST_HeroAim_2023/blob/main/README.md) | Hardware, library versions, code tree and the outpost method, in Chinese |
| [`AutoAim.cpp`](https://github.com/HUSTLYRM/HUST_HeroAim_2023/blob/main/AutoAim.cpp) | Main auto-aim program; start reading here |
| [`AutoAim.h`](https://github.com/HUSTLYRM/HUST_HeroAim_2023/blob/main/AutoAim.h) | Header for the main program |
| [`CMakeLists.txt`](https://github.com/HUSTLYRM/HUST_HeroAim_2023/blob/main/CMakeLists.txt) | Top-level CMake build file |
| `armor_detector/src/Detector.cpp` | Armor plate detection; the README marks it as holding the key functions |
| `armor_detector/src/Inference.cpp` | Inference source file of the detection module |
| `pose_estimate/src/PoseSolver.cpp` | Pose solver source, in the module that does PnP and prediction |
| `pose_estimate/src/Predictor.cpp` | Predictor source; see also Predictor_main.cpp in the same folder |
| `pose_estimate/src/NormalEKF.cpp` | Extended Kalman filter source; ExtendedKalman.hpp is in pose_estimate/include |
| [`driver/`](https://github.com/HUSTLYRM/HUST_HeroAim_2023/tree/main/driver) | Camera and serial port drivers |
| [`utils/`](https://github.com/HUSTLYRM/HUST_HeroAim_2023/tree/main/utils) | Utility module |

## Good to know

- Outpost position: a region of interest improves detection, then relative 3D plate positions go into a circular array. The nearest ones are mean-filtered to give the aim point. The array is cleared each time outpost mode is entered again.
- Outpost timing: the fire delay is computed from muzzle speed, firing delay and outpost rotation time, so the shot is meant for the next plate to rotate into place, not the one currently seen.
- The array is sized from a rough count of frames in which one plate stays visible, plus some margin. One processing cycle takes about 10 ms, so recheck the size if your computer or camera is slower or faster.
- For normal aiming, xyz coordinates are converted to pitch, yaw and distance, and an extended Kalman filter is applied.
- The README reports 9 of 13, about 70%, with a video recorded before the repechage. It does not state the distance, target or test conditions.
- The README gives no build, calibration, configuration or launch steps. It also does not explain the serial protocol or say where the model file is. Expect to work these out from the code.
- Another robot will likely need its own camera calibration, camera-to-gimbal offsets, muzzle speed, firing delay and serial messages. This is general advice; the README has no porting guide.
- Debug data can be plotted live by sending it over UDP to the VOFA+ tool. Usage is explained in a separate repository, liulog/Debug_udp_VOFA.
- No license is stated, so ask the team before reusing code. The last change was 2024-03-04. A related repository, HUSTLYRM/Nanodet_FP, documents training a four-point NanoDet-Plus model; its authors found inference slower than YOLOX-nano.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
