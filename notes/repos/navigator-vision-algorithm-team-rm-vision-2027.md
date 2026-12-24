# Navigator RM_Vision_2027: C++ auto-aim rewritten from Tongji's code, BNBU, season 2027

<!-- source: https://github.com/Navigator-Vision-Algorithm-Team/RM_Vision_2027 -->
<!-- section: vision/auto-aim -->
<!-- about: C++ auto-aim for 3v3 sentry, infantry and hero, rewritten from Tongji's code, with x86 and ARM builds and fake or replayed camera and serial data for tests without hardware. -->

C++ auto-aim program for sentry, infantry and hero in 3v3 matches, by team Navigator (BNBU). It is a rewrite of Tongji University's open-source auto-aim. It builds on x86_64 and ARM64 and can run on fake or recorded data without a robot. Work is ongoing; power rune and MPC planner code is in the repository but not built.

[Repository](https://github.com/Navigator-Vision-Algorithm-Team/RM_Vision_2027) · C++ · Navigator (Beijing Normal-Hong Kong Baptist University) · 2027 · license: MIT · last change 2026-12-16

## What you need

- x86_64 or aarch64 onboard computer; the ARM install steps are written for a fresh Ubuntu 26.04 LTS arm64
- HikRobot or MindVision USB camera; amd64 and arm64 SDK libraries are bundled
- HikRobot SDK locked to version 3.2.1.0 (headers and all libraries)
- OpenVINO 2024.6.0, bundled for both architectures
- apt libraries: OpenCV, fmt, Eigen3, spdlog, yaml-cpp, libusb-1.0, nlohmann-json3
- g++ and CMake; the aarch64 cross compiler if building for ARM on x86
- Serial link to an embedded controller that sends gimbal quaternions
- Optional: ROS2 (Humble suggested on ARM), only for the sentry multithreaded targets
- Optional: GPU for inference; falls back to CPU

## Build and run

1. Install packages: `sudo apt install -y git g++ cmake can-utils libopencv-dev libfmt-dev libeigen3-dev libspdlog-dev libyaml-cpp-dev libusb-1.0-0-dev nlohmann-json3-dev`
2. For a HikRobot camera: `sudo cp io/hikrobot/udev/51-mvs.rules /etc/udev/rules.d/`, then `sudo udevadm control --reload-rules && sudo udevadm trigger`, then replug the camera.
3. Build on x86_64 or ARM: `cmake -B build`, then `cmake --build build -j$(nproc)`. `cmake/platform.cmake` picks the matching libraries.
4. To cross-compile for ARM, add `-DCMAKE_TOOLCHAIN_FILE=cmake/aarch64-linux-gnu.cmake -DAARCH64_SYSROOT=/opt/arm64-sysroot`. The sysroot must hold the arm64 versions of the apt libraries.
5. To run from `build/`, add the OpenVINO, TBB and camera library folders to `ldconfig` or `LD_LIBRARY_PATH`. An `install/` deployment needs no library path setup.
6. Test without hardware: `./build/virtual_run configs/virtual_example.yaml --duration=8 --show` (500 Hz quaternions, 30 fps synthetic images, also recorded).
7. Run the application on fake data: `./build/mt_standard configs/mtstandard_virtual.yaml`
8. For a real robot, start from `configs/sentry_example.yaml` (enemy color, serial, camera, decision settings) and set the data source to `real`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Navigator-Vision-Algorithm-Team/RM_Vision_2027/blob/main/README.md) | Build steps, data source modes and conventions (Chinese) |
| [`src/`](https://github.com/Navigator-Vision-Algorithm-Team/RM_Vision_2027/tree/main/src) | Program entry points for sentry, infantry, drone and others; the README says to focus on sentry and infantry |
| [`tasks/`](https://github.com/Navigator-Vision-Algorithm-Team/RM_Vision_2027/tree/main/tasks) | Core code: auto-aim, decision logic, omnidirectional perception, unused power rune code |
| `configs/sentry_example.yaml` | Main parameter file; the README says most other config files are no longer used |
| [`io/`](https://github.com/Navigator-Vision-Algorithm-Team/RM_Vision_2027/tree/main/io) | Camera and serial communication, plus bundled camera SDKs |
| `io/sim/` | Real, fake and replay data sources |
| `sim/virtual_mcu.py` | Python virtual embedded controller on a pseudo serial port, with fault injection and replay |
| `cmake/platform.cmake` | The only file with architecture-specific choices |
| [`calibration/`](https://github.com/Navigator-Vision-Algorithm-Team/RM_Vision_2027/tree/main/calibration) | Scripts for camera parameters and hand-eye calibration |
| `docs/unused_code.md` | What the unbuilt code does, why it is disabled and how to restore it |
| `3rd_part/openvino_2024.6.0/` | Bundled OpenVINO runtimes, with a README on source and checksums |
| [`tests/`](https://github.com/Navigator-Vision-Algorithm-Team/RM_Vision_2027/tree/main/tests) | Test tools; the README warns they may need work to match the current code |

## Good to know

- Only three targets are handled, for 3v3: hero (1), infantry (3) and sentry (0). For 7v7 you must add infantry 4 and 5 to the detection handling.
- Camera and IMU have no hardware sync. Receiver threads stamp both streams with the program's own clock, and data is matched by those stamps.
- Yaw is in [-pi, pi], is zero where the gimbal points at power-on, and decreases when the gimbal turns clockwise. Check this sign convention, and whether a yaw output is a change or an absolute target, on your robot.
- Replace the HikRobot SDK only as a complete set. Mixing control library 4.1.2.2 with transport layer 3.2.1.0 let cameras be listed but failed on open with `MV_E_VERSION (0x80000009)`.
- The HikRobot helper libraries must sit beside `libMvCameraControl.so`. If they are missing, no camera is found and the error is `MV_E_RESOURCE (0x80000006)`.
- Fake sources can inject packet loss, CRC errors, angle jumps, dropped or black frames and delay, with a fixed seed for repeatable runs. They do not cover SDK setup, camera discovery or driver faults.
- The serial protocol uses a 0xA5 header with CRC8 and CRC16, and messages 0x502, 0x503, 0x505 and 0x0001. Your embedded code must match it; the README does not give the field layout.
- The README gives no hit rate, latency or frame rate measured on a robot, and does not describe the detection model or how to train it.
- MIT license. The code derives from Tongji University's auto-aim, so check that project's license and notices too.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
