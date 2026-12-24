# TUP-Vision-2023-Based: ROS 2 auto-aim and power rune code, TUP, season 2023

<!-- source: https://github.com/tup-robomaster/TUP-Vision-2023-Based -->
<!-- section: vision/auto-aim -->
<!-- about: ROS 2 Galactic C++ code from TUP for the 2023 season that detects and predicts armor plates and the power rune, using OpenVINO 2022.1 and Daheng, Hikrobot or USB cameras. -->

Vision code from team TUP (Shenyang Aerospace University) that detects and predicts armor plates and the power rune, then sends gimbal commands over serial. The README mentions use on infantry and hero and has a separate sentry auto-aim diagram. Labelled V3.0.

[Repository](https://github.com/tup-robomaster/TUP-Vision-2023-Based) · C++ · TUP (Shenyang Aerospace University) · 2023 · license: not stated · last change 2024-05-23

## What you need

- ROS 2 Galactic
- OpenVINO 2022.1 (offline installer)
- OpenCV 4.2.0 built together with opencv_contrib 4.x
- Ceres Solver, latest stable release
- Eigen 3.4.0
- yaml-cpp 0.5.3, built as a shared library
- glog 0.5.0
- Daheng, Hikrobot or USB camera, plus the Daheng or Hikrobot SDK
- Intel NUC: 10th gen i5 used on infantry and hero, 7th gen i7 also tested

## Build and run

1. Install the libraries under needs. Build yaml-cpp as a shared library, build Ceres before Eigen, and build OpenCV with opencv_contrib.
2. For auto-aim, edit `src/global_user/config/autoaim.yaml`: set `camera_type` and `camera_name` in both the `armor_detector` and `armor_processor` sections. Use `camera_type` 3 to run from a video.
3. For the power rune, edit `src/global_user/config/buff.yaml` the same way in the `buff_detector` and `buff_processor` sections. For video, also change the camera type in the launch file.
4. When connected to the embedded controller, set `using_imu` to true in the config file and to True in the matching launch file.
5. Build from the workspace root: `colcon build --symlink-install`, then `. install/setup.bash`. If the computer freezes while compiling, add `--parallel-workers` with a low number.
6. Start auto-aim: `ros2 launch global_user autoaim_bringup.launch.py`
7. Start power rune mode: `ros2 launch global_user buff_bringup.launch.py`
8. For serial port access, run `sudo usermod -aG dialout username` with your user name. To start at boot, make your shell script executable and add `gnome-terminal -- your_shell_script_path` to the startup programs.

## Where things are

| Path | What is there |
|---|---|
| `src/global_user/README.md` | Explanation of the auto-aim configuration parameters |
| `src/global_user/config/autoaim.yaml` | Auto-aim parameters: camera, IMU use, motion models |
| `src/global_user/config/buff.yaml` | Power rune parameters, including delay_small and delay_big |
| `src/global_user/launch/autoaim_bringup.launch.py` | Launch file for auto-aim |
| `src/global_user/launch/buff_bringup.launch.py` | Launch file for the power rune |
| `src/vehicle_system/autoaim/docs/Autoaim.jpg` | Flowchart of the auto-aim modules |
| `src/vehicle_system/autoaim/docs/sentry_autoaim.jpg` | Flowchart of the sentry auto-aim |
| `src/vehicle_system/buff/docs/Buff.jpg` | Flowchart of the power rune modules |
| [`WatchDog.sh`](https://github.com/tup-robomaster/TUP-Vision-2023-Based/blob/main/WatchDog.sh) | Shell script at the top level; the README does not describe it |
| [`Camera/`](https://github.com/tup-robomaster/TUP-Vision-2023-Based/tree/main/Camera) | Top-level folder; the README does not describe it |

## Good to know

- Detection and prediction are separate: `armor_detector` and `buff_detector` find targets in camera images, and `armor_processor` and `buff_processor` track and predict them. The log says the two armor nodes were merged into one on 2022-12-01.
- Hit test on 2023-04-06: an infantry shooting at a moving hero hit 50 of 55 shots (README gives 90.1%; the exact figure is 90.9%). Distance, target speed and muzzle speed are not stated.
- Logged timing: total program delay of 6 to 8 ms on 10th gen i5 NUCs in infantry and hero; network inference of about 15 to 30 ms on a 7th gen i7 NUC, with 10 to 15 ms noted beside it.
- For auto-aim, tune `singer_model` and the IMM values `trans_prob_matrix`, `model_prob_vector`, `process_noise` and `measure_noise`. For the power rune, tune `delay_small` and `delay_big`. The log says `rqt_reconfigure` can change simple values live, but not arrays.
- For another robot, change the camera settings, retune the motion models, and match the serial protocol in the `serialport` package to your embedded controller. The README does not document the protocol's byte layout.
- MindVision cameras are not supported: the log says that driver was never added. A network model that separates large and small armor plates was added on 2023-04-24.
- The camera node can record and replay images with ros2bag. The team's log says this must be switched on before matches.
- Known problem: ROS 2 can fail with a multicast warning on the `lo` interface and no free participant index. The README fixes it with a script that runs `ip link set lo multicast on`.
- No license is stated, so ask the team before reusing the code. The README gives no camera calibration steps, network training data or operating system version. Last change: 2024-05-23.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
