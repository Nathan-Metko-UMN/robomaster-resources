# sp_jlin: Tongji SuperPower 2025 auto-aim merged with Jilin University power rune code

<!-- source: https://github.com/logwhy/sp_jlin -->
<!-- section: vision/auto-aim -->
<!-- about: Third-party C++ merge of Tongji SuperPower's 2025 auto-aim, which needs no ROS, with Jilin University's power rune code, including calibration tools and module tests. -->

Third-party C++ merge of Tongji SuperPower's 2025 season auto-aim with Jilin University's power rune code. It runs on the robot's onboard computer. The README is Tongji's original and does not describe the merge, so how complete the rune part is remains unknown.

[Repository](https://github.com/logwhy/sp_jlin) · C++ · 2026 · license: MIT · last change 2026-05-06

## What you need

- Ubuntu 22.04
- Onboard computer: NUC12WSKI7 (i7-1260P, 16 GB)
- Camera: Hikrobot MV-CS016-10UC with Hikrobot 6 mm lens
- Embedded controller: RoboMaster Development Board Type C (STM32F407), using its built-in BMI088 IMU
- Link to the board: MicroUSB virtual serial port (newer) or USB2CAN (older)
- Camera SDK: MindVision SDK or HikRobot MVS SDK (link points to V2.1.2)
- OpenVINO (2024 docs linked) and Ceres; Intel GPU driver packages only for optional GPU inference (README section 3.2, step 6)
- apt packages: git, g++, cmake, OpenCV, fmt, Eigen3, spdlog, yaml-cpp, libusb-1.0, nlohmann-json, can-utils, openssh-server, screen
- Optional debug tools: NoMachine (remote desktop), PlotJuggler (plots)

## Build and run

1. Install the MindVision or HikRobot camera SDK, OpenVINO and Ceres, then the apt packages listed in section 3.2 of `readme.md`.
2. Build from the repository root: `cmake -B build`, then `make -C build/ -j$(nproc)`.
3. Run the auto-aim demo on recorded video: `./build/auto_aim_test`.
4. Serial port: run `sudo usermod -a -G dialout $USER`, then read the IDs with `udevadm info -a -n /dev/ttyACM0`.
5. Add a udev rule in `/etc/udev/rules.d/99-usb-serial.rules` with those IDs and `SYMLINK+="gimbal"`. Reload the rules and check `ls -l /dev/gimbal`.
6. If using USB2CAN, add udev rules that bring up `can0` and `can1` at a bitrate of 1000000.
7. Calibrate the camera and its mounting with the programs in `calibration/`, and set up the robot's YAML file in `configs/`.
8. For start at login, run `chmod +x autostart.sh` and create `~/.config/autostart/sp_vision.desktop` with an absolute `Exec` path to that script.

## Where things are

| Path | What is there |
|---|---|
| [`JLU_BUFF_MIGRATION_NOTES.md`](https://github.com/logwhy/sp_jlin/blob/main/JLU_BUFF_MIGRATION_NOTES.md) | Notes on moving the Jilin rune code into this project; read first for what the merge changed |
| [`readme.md`](https://github.com/logwhy/sp_jlin/blob/main/readme.md) | Tongji's original README: setup, architecture and auto-aim theory |
| [`jlu_vision_26-master/`](https://github.com/logwhy/sp_jlin/tree/main/jlu_vision_26-master) | By its name, a copy of Jilin University's 2026 vision project |
| [`src/`](https://github.com/logwhy/sp_jlin/tree/main/src) | Application layer: main programs for the robots |
| `tasks/auto_aim/` | Auto-aim algorithms |
| `tasks/auto_buff/` | Power rune algorithms |
| `tasks/omniperception/` | All-around perception algorithms |
| [`io/`](https://github.com/logwhy/sp_jlin/tree/main/io) | Hardware abstraction layer |
| [`configs/`](https://github.com/logwhy/sp_jlin/tree/main/configs) | One YAML configuration file per robot |
| [`calibration/`](https://github.com/logwhy/sp_jlin/tree/main/calibration) | Image capture, camera intrinsics and hand-eye calibration |
| [`tests/`](https://github.com/logwhy/sp_jlin/tree/main/tests) | Separate test programs for cameras, detector, gimbal, planner, firing and rune video |
| [`tools/`](https://github.com/logwhy/sp_jlin/tree/main/tools) | Shared code: Kalman filter, trajectory solver, logger, recorder, plotter |

## Good to know

- The README never mentions the Jilin code. Read `JLU_BUFF_MIGRATION_NOTES.md` before relying on the rune part; its contents were not available for this note. The subfolder paths and test names here come from the README's file tree, so check them against the merged code.
- Tongji's results, not measured on this merge: best hit rate 39.6% for infantry 3 and 4 at the 2025 national finals, and at least 30% when performing normally.
- Tongji's kill times against a 300 HP infantry at 2 m: about 8 s at 7 rad/s spin and about 10 s at 14 rad/s.
- The planner limits the aim path to the gimbal's maximum acceleration and slows down before an armor plate switch. It solves this with TinyMPC in under 1 ms and sends speed and acceleration feedforward to the embedded controller.
- Fire decisions compare the planned and ideal aim paths at the moment the projectile should leave the barrel. This assumes a constant firing delay.
- For another robot, set the gimbal's maximum acceleration (motor torque divided by inertia) and tune the delay offset, about 15 ms on Tongji's robots. Embedded control code is not included.
- Known limits: the robot's own motion is not compensated, so shooting while driving is inaccurate. At the 2025 national finals only infantry used the planner; the README gives no planner results for hero, sentry or drone.
- ROS is not required. ROS interfaces exist only for talking to navigation, for the sentry's chase function.
- MIT license. The repository has 0 stars, and its creation and last change are both dated 2026-05-06. The Tongji original is TongjiSuperPower/sp_vision_25; compare with it to see the changes.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
