# sp_vision_25 port: Tongji SuperPower 2025 auto-aim adapted to ROS 2 and TensorRT

<!-- source: https://github.com/FantaOcean01/sp_vision_25 -->
<!-- section: vision/auto-aim -->
<!-- about: Port of Tongji SuperPower's 2025 C++ auto-aim to ROS 2 and TensorRT with added timing and fire safety logic; closed-loop aiming and live firing not yet validated. -->

C++ auto-aim program based on Tongji SuperPower's sp_vision_25, adapted by an unnamed team to one robot's ROS 2 communication for an internal team match. It adds a TensorRT detector, timing fixes and fire safety logic. Closed-loop aiming and live firing were not validated at submission.

[Repository](https://github.com/FantaOcean01/sp_vision_25) · C++ · license: MIT · last change 2026-09-05

## What you need

- Ubuntu 22.04 (upstream setup)
- Upstream computer: NUC12WSKI7, i7-1260P, 16 GB
- Upstream camera: Hikrobot MV-CS016-10UC with 6 mm Hikrobot lens
- Upstream embedded controller: RoboMaster Development Board Type C (STM32F407), onboard BMI088 IMU
- MindVision SDK or HikRobot SDK
- OpenVINO and Ceres
- OpenCV, fmt, Eigen3, spdlog, yaml-cpp, libusb-1.0, nlohmann-json (apt packages)
- For this port: ROS 2 and TensorRT, versions not stated
- Upstream link to the controller: USB2CAN (old) or MicroUSB virtual serial port (new)

## Build and run

1. Install the MindVision or HikRobot camera SDK, OpenVINO, Ceres and the apt packages listed in `readme.md`.
2. Build: `cmake -B build`, then ``make -C build/ -j`nproc` ``.
3. Run the upstream demo: `./build/auto_aim_test`.
4. For a serial link, run `sudo usermod -a -G dialout $USER`, then add a udev rule in `/etc/udev/rules.d/99-usb-serial.rules` that gives the port the fixed name `/dev/gimbal`.
5. For USB2CAN (optional), add `/etc/udev/rules.d/99-can-up.rules` to bring up `can0` and `can1` at bitrate 1000000.
6. For start at login, install `screen`, run `chmod +x autostart.sh`, and create `~/.config/autostart/sp_vision.desktop` with an absolute `Exec` path to `autostart.sh`.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/FantaOcean01/sp_vision_25/blob/submission/20260905/readme.md) | Port summary and validation state first, then the upstream Tongji README with setup and theory |
| `docs/SUBMISSION_STATUS.md` | Detailed validation status of this port |
| [`configs/`](https://github.com/FantaOcean01/sp_vision_25/tree/submission/20260905/configs) | One YAML configuration file per robot |
| [`io/`](https://github.com/FantaOcean01/sp_vision_25/tree/submission/20260905/io) | Hardware abstraction layer |
| [`src/`](https://github.com/FantaOcean01/sp_vision_25/tree/submission/20260905/src) | Application layer: the main programs |
| `tasks/auto_aim/` | Auto-aim algorithms |
| `tasks/auto_buff/` | Power rune algorithms |
| `tasks/omniperception/` | Omnidirectional perception algorithms |
| [`calibration/`](https://github.com/FantaOcean01/sp_vision_25/tree/submission/20260905/calibration) | Camera intrinsic and hand-eye calibration programs, plus image capture |
| [`tests/`](https://github.com/FantaOcean01/sp_vision_25/tree/submission/20260905/tests) | Separate test programs for camera, detector, gimbal, planner, firing and ROS topics |
| [`tools/`](https://github.com/FantaOcean01/sp_vision_25/tree/submission/20260905/tools) | Shared code: extended Kalman filter, trajectory solver, logger, recorder, plotter, YAML parser |
| [`assets/`](https://github.com/FantaOcean01/sp_vision_25/tree/submission/20260905/assets) | Demo material and network weights |

## Good to know

- Status at submission: the ROS 2 DDS smoke test passed 10 times in a row and the tracker reached tracking in a real-camera dry run. The full chain had not passed the real `target_lock=49` closed-loop test or a shooting test.
- Output is off by default: `ros_control_enabled: false` and `fire_command` disabled. The safety gate also blocks firing on vision or command timeout and tracks mode changes with a mode epoch.
- The new `RosCBoardAdapter` uses the ROS 2 topics `/Vision_data` and `/Robot_ctrl_data`. Another robot needs matching topics or its own adapter, plus its own calibration and YAML file.
- Timing changes: each asynchronous detector result stays tied to its source frame timestamp, IMU quaternions are slerp-interpolated to that time, and a separate sender issues commands at about 200 Hz.
- The README does not give build steps, versions or a GPU model for the ROS 2 and TensorRT parts. Its build and GPU instructions are the upstream ones, for OpenVINO and Intel GPUs.
- Upstream results, not measured on this port: best hit rate 39.6% for infantry 3 and 4 at the 2025 national finals. Time to destroy a 300 HP infantry at 2 m was about 8 s at 7 rad/s and 10 s at 14 rad/s.
- The upstream planner uses TinyMPC to smooth the aim path within the gimbal's maximum acceleration, solving in under 1 ms. It slows the gimbal before an armor plate switch and checks aim error at the fire delay time.
- Upstream limits: the aim solution ignores the robot's own motion, so shooting while driving is inaccurate. At the national finals only infantry used the planner; hero, sentry and drone were left as future work.
- MIT license. For the original version without the ROS 2 board adapter, see TongjiSuperPower/sp_vision_25.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
