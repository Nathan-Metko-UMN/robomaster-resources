# Camera-IMU calibration in Python, RoboWalker (USTC) 2027 recruit task

<!-- source: https://github.com/AAAtrucklrx/robowalker- -->
<!-- section: vision/camera-calibration -->
<!-- about: Python camera-IMU calibration for a Hikrobot USB3 camera and H7 IMU, with simulator and printable boards; not yet proven on valid real data. -->

Calibrates a Hikrobot camera's intrinsics, the camera-IMU time offset and the camera-to-IMU transform, then validates the result. Written for a RoboWalker 2027 algorithm group recruit assignment. A simulator lets you test the pipeline without hardware, but no valid real camera-IMU dataset has been captured yet.

[Repository](https://github.com/AAAtrucklrx/robowalker-) · Python · RoboWalker (University of Science and Technology of China) · 2027 · license: not stated · last change 2026-09-20

## What you need

- Hikrobot MV-CS020-10UC camera, USB3 Vision, used at 1624x1240 Mono8, 10 fps
- Alternative: ordinary UVC webcam through OpenCV, for debugging
- H7_IMU_With_EKF board (STM32), USB serial, VID:PID 0483:6666, 1000 Hz
- Printed target: chessboard, ChArUco or AprilGrid
- Rigid mount holding camera and IMU together; README also asks for a gimbal and extra lighting
- Ubuntu 24.04 with a Python 3 virtual environment
- numpy, scipy, OpenCV (see `requirements.txt`)
- aravis (GenICam stack) for the Hikrobot camera
- Official `apriltag` library for AprilGrid targets

## Build and run

1. Install: `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`
2. Try it without hardware, part 1, generate a simulated session: `.venv/bin/python -m calib.simulate --out /tmp/sim`
3. Part 2, calibrate the simulated session: `.venv/bin/python -m calib.run_calibration --session /tmp/sim`
4. For real hardware, print a target from `boards/` and set target size, camera, IMU and algorithm parameters in `config/calibration.yaml`
5. Check the connected devices: `.venv/bin/python tools/probe_hardware.py`
6. Record a session: `.venv/bin/python tools/capture_h7.py --auto-session data/session_01`
7. Run all calibration steps and write the report: `.venv/bin/python -m calib.run_calibration --session data/session_01`
8. Optional comparison with ROS camera_calibration, no sudo needed: start with `bash tools/setup_ros_bypass.sh`

## Where things are

| Path | What is there |
|---|---|
| [`doc/`](https://github.com/AAAtrucklrx/robowalker-/tree/main/doc) | Chinese docs: detailed guide, H7 IMU protocol, board choice, camera and IMU troubleshooting, ROS 2 notes, report PDF |
| [`config/calibration.yaml`](https://github.com/AAAtrucklrx/robowalker-/blob/main/config/calibration.yaml) | Target, camera, IMU and algorithm parameters |
| [`calib/run_calibration.py`](https://github.com/AAAtrucklrx/robowalker-/blob/main/calib/run_calibration.py) | Main entry point that runs all calibration steps |
| [`calib/camera.py`](https://github.com/AAAtrucklrx/robowalker-/blob/main/calib/camera.py) | Hikrobot USB3 Vision and UVC camera classes behind one interface |
| [`calib/imu_h7.py`](https://github.com/AAAtrucklrx/robowalker-/blob/main/calib/imu_h7.py) | Parser for the IMU's 82-byte serial frames |
| [`calib/intrinsics.py`](https://github.com/AAAtrucklrx/robowalker-/blob/main/calib/intrinsics.py) | Camera matrix and distortion, Zhang's method |
| [`calib/sync.py`](https://github.com/AAAtrucklrx/robowalker-/blob/main/calib/sync.py) | Camera-IMU time offset estimation |
| [`calib/extrinsics.py`](https://github.com/AAAtrucklrx/robowalker-/blob/main/calib/extrinsics.py) | Camera-to-IMU rotation and translation |
| [`calib/validate.py`](https://github.com/AAAtrucklrx/robowalker-/blob/main/calib/validate.py) | Error checks and validation |
| [`calib/simulate.py`](https://github.com/AAAtrucklrx/robowalker-/blob/main/calib/simulate.py) | Simulated session generator for use without hardware |
| [`boards/`](https://github.com/AAAtrucklrx/robowalker-/tree/main/boards) | Five printable PDFs: four ChArUco boards and one 9x6 chessboard with 25 mm squares |
| [`tools/`](https://github.com/AAAtrucklrx/robowalker-/tree/main/tools) | Capture, live view, USB reset, self-test, benchmark and ROS comparison scripts |

## Good to know

- No qualifying real camera-IMU dataset exists yet. Handheld recordings fell short on angular speed, depth range and detection rate, so real-hardware extrinsic accuracy is unproven.
- Transform convention: p_I = R_IC * p_C + t_IC (camera to IMU). Kalibr's T_cam_imu is the opposite direction, so invert one before comparing. Time offset: t_cam = t_imu + tau.
- Time offset is found by matching rotation-angle curves from a B-spline camera trajectory and integrated gyro data. Extrinsic rotation runs four OpenCV hand-eye solvers and clusters their results.
- The method solves each step separately and is sensitive to single-frame pose error. The author says batch optimizers such as Kalibr and Basalt tolerate worse detections.
- The IMU's magnetometer always reads 0, so yaw is unobservable. The code relies only on gyro and accelerometer data.
- The Hikrobot camera cannot be opened with `cv2.VideoCapture`. Fixes included: copy each frame buffer to stop random SIGABRT crashes, and reset USB when the camera hangs with LIBUSB_ERROR_BUSY after repeated opens.
- OpenCV's DICT_APRILTAG_36h11 found no tags on a clean Kalibr AprilGrid image. Switching to the official `apriltag` library raised detection from 0/40 to 32/40 frames.
- A one-sample gyro spike every second broke still-period detection. Median filtering recovered a 6.9 s still segment for bias estimation. A different IMU needs its own parser in place of `calib/imu_h7.py`.
- No license is stated, so ask the author about reuse. README and docs are in Chinese. The README does not give aravis install steps or library versions; check `requirements.txt` and `tools/setup_permissions.sh`.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
