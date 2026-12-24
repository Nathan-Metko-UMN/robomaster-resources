# DT46 Kielas Vision: ROS 2 auto-aim with CNN digit classifier and EKF tracker, 2026

<!-- source: https://github.com/DT46-Vision/DT46-V -->
<!-- section: vision/auto-aim -->
<!-- about: DT46's 2026 ROS 2 Humble auto-aim for sentry and infantry: C++ armor plate detector with CNN digits, Python 9-state EKF tracker, drag-based trajectory solver, three camera types. -->

Auto-aim software by team DT46's vision group for sentry and infantry robots. It covers camera input, armor plate detection, 3D tracking, trajectory solving and serial output to the embedded controller. The README describes a full pipeline but gives no test results.

[Repository](https://github.com/DT46-Vision/DT46-V) · C · District 46 (Huizhou University) · 2026 · license: MIT · last change 2026-12-22

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- Python packages: numpy, numba, pyserial, opencv-python
- C++ libraries: OpenCV, ONNXRuntime (versions not stated)
- Camera: Hikvision industrial, MindVision, or an ordinary USB camera
- DAMIAO (dm_imu) IMU on a USB serial port
- Embedded controller on a second USB serial port, using CRC16-checked packets

## Build and run

1. Install ROS 2 Humble, OpenCV and ONNXRuntime, then run `pip install numpy numba pyserial opencv-python`.
2. In the workspace root run `colcon build --cmake-args -DCMAKE_EXPORT_COMPILE_COMMANDS=ON --symlink-install`, then `source install/setup.bash`.
3. Read each serial device's IDs with `udevadm info -a -n /dev/ttyACM0 | grep -E '{idVendor}|{idProduct}|{serial}'`. Use the first group printed.
4. In `/etc/udev/rules.d/99-fixed-serial.rules`, add rules that link the IMU to `ttyPortIMU` and the embedded controller to `ttyPortMCU`. Replace the README's sample serial numbers with yours.
5. Run `sudo udevadm control --reload-rules` and `sudo udevadm trigger`, then unplug and reconnect both USB serial cables.
6. Start the full system: `ros2 launch rm_vision_bringup hik.launch.py` (sentry default, Hikvision) or `ros2 launch rm_vision_bringup mv.launch.py` (infantry default, MindVision).
7. To test without the embedded controller link, launch `hik_nav.launch.py`, `mv_nav.launch.py` or `usb_nav.launch.py` from `rm_vision_bringup`. These start only the camera, IMU and vision nodes.
8. To tune on recorded data: `ros2 launch rm_vision_bringup bag_record.launch.py bag_file:=/path/to/bag`. Despite its name, this file plays a bag back.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/DT46-Vision/DT46-V/blob/stable/README.md) | Architecture, message types, class numbering, setup and launch commands (Chinese) |
| [`src/`](https://github.com/DT46-Vision/DT46-V/tree/stable/src) | ROS 2 source; the README names packages rm_detector, rm_tracker, rm_serial, dm_imu, rm_interfaces, rm_vision_bringup and three camera drivers |
| [`start.sh`](https://github.com/DT46-Vision/DT46-V/blob/stable/start.sh) | Start script; the README does not explain it |
| [`Kielas_Vision.rviz`](https://github.com/DT46-Vision/DT46-V/blob/stable/Kielas_Vision.rviz) | RViz display configuration |
| [`Kielas_Vision.perspective`](https://github.com/DT46-Vision/DT46-V/blob/stable/Kielas_Vision.perspective) | Saved GUI layout, probably for rqt; not explained in the README |
| [`DT46-vision.svg`](https://github.com/DT46-Vision/DT46-V/blob/stable/DT46-vision.svg) | Project image |
| [`LICENSE`](https://github.com/DT46-Vision/DT46-V/blob/stable/LICENSE) | MIT license text |

## Good to know

- Detection (`rm_detector`, C++) finds light bars with classical vision, classifies digits with a CNN, and gets 3D position from PnP. Tracking, aim lead and the fire decision are in Python (`rm_tracker`).
- The EKF has 9 states: `[xc, v_xc, yc, v_yc, za, v_za, yaw, v_yaw, r]`. It is sped up with Numba JIT and rejects PnP outliers by Mahalanobis distance.
- For spinning targets, a state machine watches angular speed and jumps between armor plates, then uses the plate layout to switch between them smoothly.
- The trajectory solver uses a square-law drag model (F = -kv^2) with Euler integration and a shooting method, plus gimbal-to-muzzle offset compensation.
- The classifier has 12 classes: blue 1 to 5 and sentry (B7) are 0 to 5, red 1 to 5 and sentry (R7) are 6 to 11. No outpost or base class is listed.
- Commands to the gimbal are target pitch, yaw and a `can_fire` flag. The embedded controller must send back referee system data such as target color and muzzle speed.
- The README has no camera calibration steps, parameter guide or serial packet layout. Look in the separate documentation repository: https://github.com/DT46-Vision/RM_Kielas_Vision_doc.git
- CNN training code is in another repository: https://github.com/DT46-Vision/KIELAS_Armor_CNN_Train.git
- No hit rate, latency, frame rate or recommended computer is stated. For another robot, expect to change at least the serial IDs, camera launch file, gimbal-to-muzzle offsets and embedded packet code. License: MIT.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
