# RM_AimAuto: armor auto-aim and power rune code, Duxing team, 2023

<!-- source: https://github.com/CaiShee/RM_AimAuto -->
<!-- section: vision/auto-aim -->
<!-- about: Duxing team's 2023 C++ auto-aim and power rune code for Hikrobot cameras, using OpenVINO, PnP and a 23-byte serial packet, with known unfixed faults. -->

C++ vision program for the onboard computer, written by the Duxing team's vision group for 2023. It finds armor plates and the power rune in Hikrobot camera images and exchanges aiming data with the embedded controller over serial. The README lists unfixed faults in the speed function, coordinate transforms and rune prediction.

[Repository](https://github.com/CaiShee/RM_AimAuto) · C++ · 2023 · license: not stated · last change 2023-10-12

## What you need

- Hikrobot camera with the Linux MVS SDK
- Serial link to the embedded controller
- Ubuntu 20 (implied by the OpenVINO package name)
- OpenVINO runtime 2021.4.752
- OpenCV as bundled with OpenVINO
- Ceres Solver, built from source (README says 1.1.4)
- Eigen3 (`libeigen3-dev`)
- glog (`libgoogle-glog-dev`)
- `gstreamer1.0-libav` for video playback

## Build and run

1. Download the Linux MVS package from the Hikrobot site, unpack it and run the `setup.sh` inside that package.
2. Install libraries: `sudo apt-get install libgoogle-glog-dev libgflags-dev libatlas-base-dev libeigen3-dev libsuitesparse-dev gstreamer1.0-libav`.
3. Download Ceres from its GitHub tags page, then build and install it with CMake.
4. Add Intel's OpenVINO 2021 key and apt source, run `sudo apt update`, then `sudo apt install intel-openvino-runtime-ubuntu20-2021.4.752`. If the update fails, recreate the `.list` file by hand.
5. Run the repository's `setup.sh` once on a new computer. It adds the current user to the `dialout` group for serial access.
6. Set the compile-time macros in the top `CMakeLists.txt`, then build with CMake. Enable `DEBUGMODE` to get the on-screen tuning menu.
7. Tune the rune values in the menu, then copy them by hand into `config/WMConfigRed.yaml` or `config/WMConfigBlue.yaml`.
8. Start with `restart.sh`, which finds the serial port, connects, and restarts the program if it exits.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/CaiShee/RM_AimAuto/blob/main/readme.md) | Code structure, serial packet tables, armor function notes, rune tuning guide (Chinese) |
| [`main.cpp`](https://github.com/CaiShee/RM_AimAuto/blob/main/main.cpp) | Main program |
| [`CMakeLists.txt`](https://github.com/CaiShee/RM_AimAuto/blob/main/CMakeLists.txt) | Top build file and compile-time macros such as `DEBUGMODE` |
| `armor/src/AimAuto.cpp` | Target choice, color check and PnP position solving |
| `armor/src/inference.cpp` | Four-point network inference and output decoding, from Shenyang Aerospace |
| `windmill/src/` | Power rune: `WMIdentify.cpp`, `WMPredict.cpp`, `WMFunction.cpp` |
| `serialPort/src/SerialPort.cpp` | Serial port setup, read and write |
| `camera/src/camera.cpp` | Opens the Hikrobot camera and grabs frames through MVS |
| [`params/`](https://github.com/CaiShee/RM_AimAuto/tree/main/params) | Global parameter structures, helper functions, monitor, and tuning menu (`src/UIManager.cpp`) |
| [`config/`](https://github.com/CaiShee/RM_AimAuto/tree/main/config) | Rune settings for red and blue in YAML |
| [`model/`](https://github.com/CaiShee/RM_AimAuto/tree/main/model) | Network model files used for inference |
| [`restart.sh`](https://github.com/CaiShee/RM_AimAuto/blob/main/restart.sh) | Start script with serial port search and automatic restart |

## Good to know

- Known faults listed by the authors: the speed function converges too slowly and coordinate transforms have a problem. Rune strategy, prediction and robustness still need updates, including planned neural network support.
- All serial packets are 23 bytes ending in a 2-byte CRC. The controller sends pitch, yaw (rad), muzzle speed (m/s), a status byte and time (ms); its prediction time field is unused.
- Auto-aim replies carry x, y, z in mm in the camera frame, a status byte, then pitch and yaw in rad. Rune replies carry absolute pitch, delta yaw, muzzle speed, status, current time and prediction time.
- Status byte: 0 to 4 means own team is red, 5 to 9 blue. The value modulo 5 gives the mode: 0 auto-aim, 1 small rune, 3 large rune. 2 and 4 are unused.
- Armor targeting takes the enemy plate whose center is horizontally closest to the image center. The documented armor function only writes camera-frame x, y, z; the README describes no armor motion prediction.
- Each network candidate has 21 floats: 8 corner coordinates, 1 objectness, 4 colors (blue, red, none, purple) and 8 classes. The authors did not know the class order, so test it before use.
- Rune tuning has two steps: set HSV thresholds and erosion (`dialte1`, despite its name) until shapes join or separate correctly, then narrow the contour filters for the R mark and the "hat" on menu pages 3 and 5.
- Tuning keys: R/F change line, Z/C change page, U/J small up/down, I/K large up/down. Keys can be changed in `params/src/UIManager.cpp`.
- No license is stated. The README gives no exact build commands, camera calibration steps, computer model, frame rate or hit rate. The only recorded change date is 2023-10-12.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
