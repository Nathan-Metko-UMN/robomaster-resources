# sp_vision_cuda: modified copy of Tongji SuperPower's 2025 auto-aim (team not known)

<!-- source: https://github.com/Boombroke/sp_vision_cuda -->
<!-- section: vision/auto-aim -->
<!-- about: Third-party copy of Tongji SuperPower's 2025 ROS-free C++ auto-aim that adds an inference module and a hero tuning guide; the CUDA changes are undocumented. -->

Third-party copy of Tongji University SuperPower's ROS-free C++ auto-aim for 2025: armor plate tracking, a TinyMPC trajectory planner with fire control, power rune aiming and calibration. It adds an `infer/` folder and a hero tuning guide. The README is still Tongji's and does not describe the changes.

[Repository](https://github.com/Boombroke/sp_vision_cuda) · C · 2025 · license: MIT · last change 2026-05-23

## What you need

- Ubuntu 22.04
- Onboard computer: NUC12WSKI7 (i7-1260P, 16 GB) in the original project
- Camera: Hikrobot MV-CS016-10UC with 6 mm lens
- RoboMaster Development Board Type C (STM32F407), its BMI088 used as IMU
- Link to the board: USB2CAN (old) or MicroUSB virtual serial port (new)
- MindVision SDK or HikRobot SDK
- OpenVINO and Ceres
- OpenCV, fmt, Eigen3, spdlog, yaml-cpp, libusb-1.0, nlohmann-json (apt packages)
- CUDA GPU and library versions: not stated, although the name implies them

## Build and run

1. These steps come from the original Tongji README; it has none for the CUDA changes.
2. Install the MindVision or HikRobot camera SDK, OpenVINO, Ceres and the apt packages listed in `readme.md` section 3.2.
3. Build: `cmake -B build`, then `make -C build/ -j`nproc``.
4. Run the demo: `./build/auto_aim_test` (tests auto-aim on recorded video).
5. Serial link: run `sudo usermod -a -G dialout $USER`, then add a udev rule in `/etc/udev/rules.d/99-usb-serial.rules` that names the port `/dev/gimbal`.
6. USB2CAN link (optional): add udev rules that bring up `can0` and `can1` at bitrate 1000000.
7. Calibrate the camera and the hand-eye transform with the programs in `calibration/`, and set the robot's YAML file in `configs/`.
8. Autostart: install `screen`, run `chmod +x autostart.sh`, and create a `.desktop` file in `~/.config/autostart/` with the absolute path to `autostart.sh`.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/Boombroke/sp_vision_cuda/blob/main/readme.md) | Original Tongji README: setup, data flow, aiming theory, planner |
| [`hero_aimer_tuning.md`](https://github.com/Boombroke/sp_vision_cuda/blob/main/hero_aimer_tuning.md) | Added guide for tuning the hero's aiming with a slow gimbal |
| [`infer/`](https://github.com/Boombroke/sp_vision_cuda/tree/main/infer) | Added inference module; not described in the README |
| [`CMakeLists.txt`](https://github.com/Boombroke/sp_vision_cuda/blob/main/CMakeLists.txt) | Build file; check here for CUDA dependencies |
| [`configs/`](https://github.com/Boombroke/sp_vision_cuda/tree/main/configs) | One YAML configuration file per robot |
| [`src/`](https://github.com/Boombroke/sp_vision_cuda/tree/main/src) | Main programs for the different robots |
| [`tasks/`](https://github.com/Boombroke/sp_vision_cuda/tree/main/tasks) | Auto-aim, power rune and omnidirectional perception algorithms |
| [`io/`](https://github.com/Boombroke/sp_vision_cuda/tree/main/io) | Hardware layer: camera, board and gimbal communication |
| [`calibration/`](https://github.com/Boombroke/sp_vision_cuda/tree/main/calibration) | Camera intrinsic and hand-eye calibration programs |
| [`tests/`](https://github.com/Boombroke/sp_vision_cuda/tree/main/tests) | Separate test programs for camera, detector, gimbal, planner and firing |
| [`tools/`](https://github.com/Boombroke/sp_vision_cuda/tree/main/tools) | Kalman filter, trajectory solver, logger, plotter, recorder, YAML parser |
| [`mpc_layout.xml`](https://github.com/Boombroke/sp_vision_cuda/blob/main/mpc_layout.xml) | Layout file, by its name for viewing planner data; `buff_layout.xml` is the power rune one |

## Good to know

- The CUDA work is undocumented: the README gives no GPU model, CUDA version, build option or speed comparison. Its GPU section covers only Intel graphics drivers for OpenVINO. Read `infer/` and `CMakeLists.txt` first.
- The original is TongjiSuperPower/sp_vision_25. Start there unless you need the CUDA inference or the hero tuning guide.
- The hero guide is for slow gimbals: hold yaw on the target's center and fire as armor plates pass.
- The planner uses TinyMPC to slow the gimbal before the target armor plate switches, within the gimbal's maximum acceleration. Tongji measured solve time under 1 ms.
- Tongji's results, not this copy's: best hit rate 39.6% for infantry 3 and 4 at the 2025 national finals, at least 30% when working normally. Kill time for 300 HP at 2 m: about 8 s at 7 rad/s, about 10 s at 14 rad/s.
- At the national finals only Tongji's infantry used the planner. The README lists hero, sentry and drone as future work.
- Aiming does not account for the robot's own motion, so the first shots miss when firing on the move.
- For another robot, change the YAML configuration, calibration, gimbal maximum acceleration and delay offset (about 15 ms at Tongji). The embedded controller must also match the communication protocol.
- MIT license. 0 stars; created and last changed on 2026-05-23. ROS is needed only for the optional link to sentry navigation.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
