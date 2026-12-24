# dx_vision: infantry auto-aim with MPC debug mode, team not named, 2027 season

<!-- source: https://github.com/qingdonglin/dx_vision_backup -->
<!-- section: vision/auto-aim -->
<!-- about: Infantry auto-aim for Ubuntu 22.04 on an Intel NUC with Hikrobot or Daheng cameras, with an MPC debug mode, calibration tools and autostart scripts. -->

Auto-aim program for an infantry robot, run on an Intel NUC with a Hikrobot or Daheng camera and a serial link to the gimbal controller. The readme covers debug runs, hardware tests, calibration, autostart and dependencies. The team is not named, and the section for the standard (non-debug) mode is empty.

[Repository](https://github.com/qingdonglin/dx_vision_backup) · C · 2027 · license: MIT · last change 2026-12-19

## What you need

- Ubuntu 22.04
- Intel NUC (model left blank in the readme)
- Camera: Hikrobot MV-CS016-10UC with Hikrobot 6 mm lens, or Daheng MER-139-210U3C with 6 mm lens
- USB serial link to the gimbal embedded controller
- OpenVINO 2024.6.0 (Intel APT repository)
- Ceres Solver 2.2.0 (archive included), with glog, gflags, ATLAS, Eigen3, optional SuiteSparse
- APT packages: g++, cmake, OpenCV, fmt, spdlog, yaml-cpp, libusb-1.0, nlohmann-json3, can-utils
- screen (for autostart)

## Build and run

1. Install OpenVINO with `sudo apt install openvino-2024.6.0` after adding Intel's APT repository, then install the APT packages listed in the readme.
2. Build Ceres: `tar zxf ceres-solver-2.2.0.tar.gz`, `mkdir ceres-bin`, `cd ceres-bin`, `cmake ../ceres-solver-2.2.0`, `make -j3`, `sudo make install`.
3. Build the project with CMake into `build/`. The readme gives no commands for this; the folder name comes from its run commands.
4. Serial: run `sudo usermod -a -G dialout $USER`, then write `/etc/udev/rules.d/99-usb-serial.rules` with your adapter's IDs so the port appears as `/dev/gimbal`.
5. Test the camera with `./build/camera_test configs/camera.yaml -d` and the serial link with `./build/gimbal_test configs/standard4.yaml`.
6. Set board and camera values in `calibration.yaml`. Run `./build/capture` (S captures, Q quits), then `./build/calibrate_camera`. Copy the results into `calibration.yaml` and run `./build/calibrate_handeye`.
7. Start auto-aim in MPC debug mode: `./build/auto_aim_debug_mpc ./configs/standard3.yaml` for 3V3, or `./configs/standard1.yaml` for 1V1.
8. Autostart: create `~/.config/autostart/dx_vision.desktop` with an absolute path to `autostart.sh`, run `chmod +x autostart.sh`, and after a reboot check for the `dx_vision` session with `screen -ls`.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/qingdonglin/dx_vision_backup/blob/master/readme.md) | Main guide in Chinese: tests, calibration, autostart, dependencies |
| [`sp_readme.md`](https://github.com/qingdonglin/dx_vision_backup/blob/master/sp_readme.md) | Second readme; its content was not available for this note |
| [`configs/`](https://github.com/qingdonglin/dx_vision_backup/tree/master/configs) | YAML files, including the 3V3 and 1V1 robot configs and camera settings |
| [`src/`](https://github.com/qingdonglin/dx_vision_backup/tree/master/src) | Source folder, probably the main programs |
| [`tasks/`](https://github.com/qingdonglin/dx_vision_backup/tree/master/tasks) | Source folder, probably the auto-aim modules |
| [`io/`](https://github.com/qingdonglin/dx_vision_backup/tree/master/io) | Hardware interfaces; holds the Daheng camera library in `io/dahengvision/lib/amd64` |
| [`calibration/`](https://github.com/qingdonglin/dx_vision_backup/tree/master/calibration) | Calibration folder, probably the capture, camera and hand-eye programs |
| [`tests/`](https://github.com/qingdonglin/dx_vision_backup/tree/master/tests) | Test folder, probably the camera and gimbal test programs |
| [`fake_gimbal.py`](https://github.com/qingdonglin/dx_vision_backup/blob/master/fake_gimbal.py) | Python script, by its name a stand-in for the gimbal |
| [`mpc_layout.xml`](https://github.com/qingdonglin/dx_vision_backup/blob/master/mpc_layout.xml) | Layout file for MPC debugging, by its name; `buff_layout.xml` and `debug.xml` sit beside it |
| [`autostart.sh`](https://github.com/qingdonglin/dx_vision_backup/blob/master/autostart.sh) | Run at login; starts the watchdog script |
| [`watchdog.sh`](https://github.com/qingdonglin/dx_vision_backup/blob/master/watchdog.sh) | Watchdog daemon; contains a hard-coded project folder |

## Good to know

- The readme has no build commands for the project itself, only for Ceres. Start from `CMakeLists.txt`.
- The standard mode heading has nothing under it, so the only documented auto-aim start commands are debug programs. The multithreaded one, `mt_auto_aim_debug`, is marked as abandoned.
- No accuracy, frame rate, latency or hit rate figures are given, and the readme does not explain the detector, the tracker or the MPC design.
- Paths assume a user named `rm3` with the project in the desktop folder, whose name is in Chinese. Change them in the `.desktop` file, `watchdog.sh` and the library path.
- If the Daheng camera library is not found, add `io/dahengvision/lib/amd64` to `LD_LIBRARY_PATH`.
- Another robot needs its own camera intrinsics, distortion values, camera-to-gimbal transform and udev IDs. The serial protocol is not described, so read the code in `io/` before writing the embedded side.
- `calibrate_robotworld_handeye` is an alternative hand-eye program that also solves for the calibration board position.
- The repository name ends in "backup", and it was created and last changed on the same day, 2026-12-19. No link to a main repository is given.
- MIT license: reuse and changes are allowed if the copyright and license notice are kept.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
