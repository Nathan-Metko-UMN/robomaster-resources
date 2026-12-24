# Deus-RM-CV: Python auto-aim for Jetson, ZJUT Deus team

<!-- source: https://github.com/afunnyhy/Deus-RM-CV -->
<!-- section: vision/auto-aim -->
<!-- about: Python auto-aim from ZJUT's Deus team for Jetson, with YOLO on TensorRT, PnP, EKF prediction, trajectory compensation and Hikvision or Daheng cameras. -->

Auto-aim program in Python by the Deus team of Zhejiang University of Technology, for infantry, hero and sentry robots. It covers camera capture, armor plate detection, pose solving, target prediction, trajectory compensation and serial output. The README gives no test results or season.

[Repository](https://github.com/afunnyhy/Deus-RM-CV) · Python · DeusEXE (Zhejiang University of Technology) · license: not stated · last change 2026-04-06

## What you need

- NVIDIA Jetson onboard computer (model not stated)
- Hikvision (HikVision) or Daheng industrial camera
- Python (version not stated)
- TensorRT, for `.engine` models
- YOLO model for armor plates (YOLO version not stated)
- OpenCV, for the classical detector
- Control board connected over a serial port

## Build and run

1. In `setting.py`, set `my_TroopType` (your robot type) and `friend_color` (your team color).
2. In the same file, check the camera intrinsics and serial baud rate against your hardware.
3. Put the trained model in `models/`, which is meant for `.engine`, `.onnx` and `.pt` files. `pt2engine.py` is the tool that exports a TensorRT engine.
4. Use `test_camera.py` to test the camera and adjust its parameters.
5. Start the system with `python main_cam.py`.
6. Tune the yaw and pitch smoothing coefficients and the maximum allowed aiming error in `setting.py`.

## Where things are

| Path | What is there |
|---|---|
| [`main_cam.py`](https://github.com/afunnyhy/Deus-RM-CV/blob/main/main_cam.py) | Main program; starts and coordinates the processes |
| [`setting.py`](https://github.com/afunnyhy/Deus-RM-CV/blob/main/setting.py) | Global settings: robot type, camera intrinsics, baud rate, aiming parameters |
| [`detect_armor.py`](https://github.com/afunnyhy/Deus-RM-CV/blob/main/detect_armor.py) | Armor plate detection class, entry point for YOLO inference |
| [`get_armor_points_cv.py`](https://github.com/afunnyhy/Deus-RM-CV/blob/main/get_armor_points_cv.py) | Classical OpenCV armor plate detector |
| [`pnp_solver.py`](https://github.com/afunnyhy/Deus-RM-CV/blob/main/pnp_solver.py) | PnP solver for target position and angle |
| [`coord_converter.py`](https://github.com/afunnyhy/Deus-RM-CV/blob/main/coord_converter.py) | Transforms between camera, gimbal and world coordinates |
| [`pre_armor.py`](https://github.com/afunnyhy/Deus-RM-CV/blob/main/pre_armor.py) | Target tracking and EKF prediction; filter code is in `extended_kalman_filter.py` |
| [`armor_chose.py`](https://github.com/afunnyhy/Deus-RM-CV/blob/main/armor_chose.py) | Target selection and firing strategy |
| [`ballistic_compensation.py`](https://github.com/afunnyhy/Deus-RM-CV/blob/main/ballistic_compensation.py) | Trajectory compensation for air drag and gravity drop |
| [`uart.py`](https://github.com/afunnyhy/Deus-RM-CV/blob/main/uart.py) | Serial link to the control board |
| [`chase_sender.py`](https://github.com/afunnyhy/Deus-RM-CV/blob/main/chase_sender.py) | UDP sender that works with the navigation system |
| [`auto_label.py`](https://github.com/afunnyhy/Deus-RM-CV/blob/main/auto_label.py) | Automatic dataset labeling tool |

## Good to know

- Camera capture and inference run in separate processes. Images pass through shared memory (a lock-free `mp.Array`) to cut the delay of copying frames between processes.
- The README claims very high frame rates on Jetson but gives no frame rate, latency, hit rate or range figures.
- There is no install guide or dependency list: the README does not name versions for Python, CUDA, TensorRT, JetPack or the camera SDKs, and no `requirements.txt` is listed.
- The README does not describe the serial protocol. Read `uart.py` and match it to your embedded control code before connecting a robot.
- The README says upper and lower camera positions are supported and camera intrinsics switch automatically, but not what triggers the switch. Another robot needs its own calibration values in `setting.py`.
- The file list does not show what is inside `models/`, so check whether trained weights are included. TensorRT engines generally need to be rebuilt for the target GPU and TensorRT version.
- No license is stated, so reuse terms are unclear. Ask the team before copying code.
- The repository was created on 2025-05-23 and last changed on 2026-04-06. This note is based on the README and top-level file list, not on the code.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
