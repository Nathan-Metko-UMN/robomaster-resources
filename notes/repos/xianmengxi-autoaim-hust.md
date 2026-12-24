# AutoAim_HUST: infantry auto-aim and power rune code, HUST LangYa, season 2022

<!-- source: https://github.com/XianMengxi/AutoAim_HUST -->
<!-- section: vision/auto-aim -->
<!-- about: C++ auto-aim and power rune program for the HUST LangYa 2022 infantry, using classical vision on a Jetson TX2 with a Daheng camera. -->

C++ vision program from the LangYa team (Huazhong University of Science and Technology) for its 2022 infantry robot. It covers armor plate auto-aim, aiming at spinning robots, and the power rune, and sends results to an STM32 over serial. The team says its anti-spin mode was hard to use in matches.

[Repository](https://github.com/XianMengxi/AutoAim_HUST) · C++ · LANGYA (Huazhong University of Science and Technology) · 2022 · license: GPL-3.0 · last change 2022-10-07

## What you need

- NVIDIA Jetson TX2 onboard computer
- Daheng camera with 5 mm lens
- STM32 embedded controller on a USB-to-serial link
- Ubuntu 18.04 LTS, gcc 7.5.0
- OpenCV 4.5.1
- Eigen, Sophus, Ceres
- LCM, Glog, Jsoncpp

## Build and run

1. Install the listed libraries on Ubuntu 18.04. The README gives no install or compile commands; the project has a top-level `CMakeLists.txt`.
2. Set the camera ID, exposure, gain, camera intrinsics and serial device name for your hardware. `src/utils/tools/init.json` is the configuration file.
3. Set the camera-to-barrel translation vector and the `yaw_bias` and `pitch_bias` rotation offsets, then the firing delay and thread delays.
4. Tune the binarization threshold, the light-bar and armor plate geometry limits, the Kalman noise values, the strong tracking filter and the chi-square test value.
5. For start at boot, run `sudo vim /etc/rc.local` and add `sh you_dir/auto_start.sh` before `exit 0`, with `you_dir` replaced by your path.
6. Run `sudo chmod +x /etc/rc.local` so the boot script can execute.

## Where things are

| Path | What is there |
|---|---|
| `src/AutoAim.cpp` | Main program; creates the worker threads |
| `src/armor_detector/` | Armor plate detection: light-bar filtering and matching, region of interest, HOG + SVM digit classifier, target priority |
| `src/pose_estimate/` | Pose solver, predictor, EKF state estimation (based on Shanghai Jiao Tong University's work) and strong tracking filter (`STF.hpp`) |
| `src/buff/` | Power rune detector, SVM classifier, sine curve fitting, predictor and aim compensation |
| `src/driver/` | Daheng camera driver, image capture thread and serial port thread |
| `src/lcm/` | LCM module that sends debug data to another PC; needs a separate Qt program |
| `src/utils/tools/` | `init.json` configuration file and the two SVM models, `svm_numbers.xml` and `buff_model.xml` |
| `src/utils/destroy/` | Retired motion models (CA, CT, Singer) kept for reference, with their own README |
| [`auto_start.sh`](https://github.com/XianMengxi/AutoAim_HUST/blob/main/auto_start.sh) | Script that starts the program at boot |
| [`video/`](https://github.com/XianMengxi/AutoAim_HUST/tree/main/video) | Demonstration of the algorithms |
| Top-level PDF (Chinese file name) | Vision tuning guide |

## Good to know

- The team says switching into and out of anti-spin mode was clumsy, so the mode was hard to use in real matches. For the next season it considered a filter that does not depend on the target's state, or faster switching logic.
- The team says running the Kalman filter on the onboard computer, with vision and embedded work kept separate, stopped the auto-aim from reaching its best performance.
- Detection is classical vision, not deep learning, and depends on ambient light. The team's advice is careful tuning to leave fewer false armor plates, plus a digit classifier that can handle lighting changes.
- Camera and serial threads feed queues. The detector thread takes an image and serial data, then runs detection, pose estimation and state estimation before sending the result to the STM32.
- Several source files are marked as retired: the CT spin model, the constant-velocity Kalman filter (replaced by the EKF), and the power rune EKF and KF angle filters. Skip these on a first read.
- Another robot needs new camera intrinsics, camera-to-barrel offsets, firing delay, serial device name and filter noise values. A different camera brand also needs a new driver in `src/driver/`.
- The README does not give compile steps, the serial message format, frame rate, hit rate or range. The Qt debug viewer is mentioned but does not appear in the file list.
- License is GPL-3.0: if you distribute a program built on this code, its source must be offered under the same license.
- The repository was created on 2022-10-05 and last changed on 2022-10-07. The README does not mention a newer version.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
