# sp_vision modular port: Tongji SuperPower 2025 auto-aim split into XRobot/libxr modules

<!-- source: https://github.com/llLeo306/sp_vision -->
<!-- section: vision/auto-aim -->
<!-- about: Port of Tongji SuperPower's 2025 auto-aim into separate XRobot/libxr modules linked by topics, with Hikrobot and MindVision camera support and a demo video mode. -->

Port of Tongji University SuperPower's 2025 auto-aim (sp_vision_25), split into modules linked by topics with XRobot and libxr. It detects armor plates, tracks the target robot, and plans gimbal aim and firing. The original needs no ROS; it only reserves a ROS interface for sentry navigation. The porting team is not stated.

[Repository](https://github.com/llLeo306/sp_vision) · C · license: MIT · last change 2026-02-17

## What you need

- Ubuntu 22.04 (original project's environment)
- Onboard computer: NUC12WSKI7 (i7-1260P, 16 GB) in the original setup
- Camera: Hikrobot MV-CS016-10UC with Hikrobot 6 mm lens; MindVision cameras also supported
- Hikrobot MVS SDK or MindVision SDK
- Embedded controller: RoboMaster Development Board Type C (STM32F407), its BMI088 used as IMU
- Link to embedded controller: MicroUSB virtual serial port (newer) or USB2CAN (older)
- OpenVINO and Ceres
- apt libraries: OpenCV, fmt, Eigen3, spdlog, yaml-cpp, libusb-1.0, nlohmann-json3
- Optional: Intel GPU compute runtime 23.09.25812.14 for GPU inference; NoMachine and PlotJuggler for tuning

## Build and run

1. Read `README_zh.md` first. The main README names it as the quick-start guide for this modular version. The steps below come from the main README, which describes the original sp_vision_25 layout.
2. Check `.gitmodules` and fetch any submodules it lists; `libxr` appears at the top level.
3. Install the camera SDK (MindVision or Hikrobot), OpenVINO and Ceres, then the apt packages listed in section 3.2 of `readme.md`.
4. Build: `cmake -B build`, then `make -C build/ -j$(nproc)`.
5. Original demo command: `./build/auto_aim_test`. It runs auto-aim on a recorded video. The program name may differ in this port.
6. Serial access: `sudo usermod -a -G dialout $USER`. Read the port IDs with `udevadm info -a -n /dev/ttyACM0`, then add a rule in `/etc/udev/rules.d/99-usb-serial.rules` with `SYMLINK+="gimbal"`.
7. Reload the rules with `sudo udevadm control --reload-rules` and `sudo udevadm trigger`, then check with `ls -l /dev/gimbal`.
8. For USB2CAN instead, add udev rules that bring up `can0` and `can1` at bitrate 1000000.

## Where things are

| Path | What is there |
|---|---|
| [`README_zh.md`](https://github.com/llLeo306/sp_vision/blob/master/README_zh.md) | Quick-start guide for the modular version (XRobot + topics), in Chinese |
| [`readme.md`](https://github.com/llLeo306/sp_vision/blob/master/readme.md) | Original sp_vision_25 README: setup, data flow, aiming theory, results, in Chinese |
| [`Modules/`](https://github.com/llLeo306/sp_vision/tree/master/Modules) | By its name, the separated modules; the index lists camera, detector, tracker and aimer |
| [`User/`](https://github.com/llLeo306/sp_vision/tree/master/User) | Not described in the main README; probably the application entry code |
| [`libxr`](https://github.com/llLeo306/sp_vision/blob/master/libxr) | The libxr library the port is built on |
| [`CMakeLists.txt`](https://github.com/llLeo306/sp_vision/blob/master/CMakeLists.txt) | Build configuration |
| [`.gitmodules`](https://github.com/llLeo306/sp_vision/blob/master/.gitmodules) | List of git submodules |
| [`AGENTS.md`](https://github.com/llLeo306/sp_vision/blob/master/AGENTS.md) | Not described in the main README; by its name, instructions for AI coding agents |
| [`tool/`](https://github.com/llLeo306/sp_vision/tree/master/tool) | Helper tools; contents not described |
| [`LICENSE`](https://github.com/llLeo306/sp_vision/blob/master/LICENSE) | MIT license text |

## Good to know

- The main README is carried over from sp_vision_25. Its file tree (`tasks/`, `io/`, `configs/`, `calibration/`, `tests/`) does not match this repository's top level, so its paths and program names may not apply here.
- The text of `README_zh.md` was not available for this note, so the port's own build steps, module settings and test status are unknown. The index says it runs on a demo video without a robot and logs aim data to CSV.
- Results are for the original code, not this port: best hit rate 39.6% for infantry 3 and 4 at the 2025 national finals, and at least 30% when performing normally.
- Original kill time against a 300 HP infantry at 2 m: about 8 s with the target spinning at 7 rad/s, about 10 s at 14 rad/s.
- The planner starts slowing the gimbal before the target armor plate switches, keeping within its maximum acceleration. It solves a quadratic program with TinyMPC in under 1 ms and sends speed and acceleration as feedforward.
- Firing is decided by comparing the planned gimbal path with the ideal shooting path at the moment the projectile would leave. This assumes a constant firing delay.
- For another robot, redo camera and hand-eye calibration, find gimbal inertia and maximum acceleration, and tune the delay offset (about 15 ms on theirs). The embedded controller must match the communication protocol.
- Limits of the original: it ignores the robot's own movement, so first shots miss while driving. The planner was used only on infantry at the national finals, not on hero, sentry or drone.
- MIT license. The port was created 2026-02-16 and last changed 2026-02-17, with 2 stars, so expect little support. The original is TongjiSuperPower/sp_vision_25; compare the two before choosing.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
