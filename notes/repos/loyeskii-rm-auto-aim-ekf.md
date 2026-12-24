# rm-auto-aim-ekf: offline armor auto-aim demo with whole-robot EKF (team not stated)

<!-- source: https://github.com/Loyeskii/rm-auto-aim-ekf -->
<!-- section: vision/prediction-ballistics -->
<!-- about: Offline C++/OpenCV demo that estimates one infantry robot's motion and spin from match video and an IMU log, using YOLOv8-pose, solvePnP and a 9-state EKF. -->

Offline C++ program that estimates one enemy infantry robot's position, velocity, heading, spin rate and plate radius from a recorded match video and IMU log. It draws all four armor plates back onto the video. The README calls it an assignment; no team is named. It describes no live camera, gimbal control or firing.

[Repository](https://github.com/Loyeskii/rm-auto-aim-ekf) · C++ · license: not stated · last change 2026-11-01

## What you need

- OpenCV 4.10 (DNN, calib3d, videoio, imgproc)
- CMake 3.16 or newer
- Visual Studio 2022 x64 (MSVC); the only toolchain documented
- Input video, 1440x1080, 531 frames, 64 MB; not in the repository
- No Eigen, ROS or OpenVINO needed

## Build and run

1. Put the match video `2026-05-20_23-57-31.avi` in `data/original/`. The IMU log and camera calibration file are already in the repository.
2. Configure: `cmake -S . -B build -G "Visual Studio 17 2022" -A x64 -DOpenCV_DIR=C:/opencv/build`
3. Build: `cmake --build build --config Release`. This creates `build/Release/auto_aim.exe`.
4. Run from `build\Release`: `auto_aim.exe --video`. It reads `config/config_video.yaml` by default.
5. To use other files: `auto_aim.exe --video --in <video> --out <output video> --config <config>`
6. Check `data/processed/`: `output.mp4` (plate overlay), `states.png` (9 state curves with 3-sigma bands), `states.csv` (per-frame states, variances, NIS, flags).
7. In `output.mp4`, red is the measured plate, yellow the same plate from the filter, green the other three. Yellow always fits red, so check that green forms a regular rectangle aligned with the robot.
8. To debug measurement gating, run `set RM_TRACK_DEBUG=1` first. It prints phase, facing angle, Mahalanobis distance and update status for each frame.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Loyeskii/rm-auto-aim-ekf/blob/main/README.md) | Chinese README: pipeline, parameters, design notes and known limits |
| `config/config_video.yaml` | All parameters: file paths, armor size, target ID, IMU delay, EKF noise |
| `config/labels.txt` | 9 detector classes: 0 to 5, outpost, guard, base |
| [`src/`](https://github.com/Loyeskii/rm-auto-aim-ekf/tree/main/src) | 11 C++ source files; modules include pose_detector, pnp_solver, imu_reader, ekf, tracker, reprojector |
| [`include/`](https://github.com/Loyeskii/rm-auto-aim-ekf/tree/main/include) | 11 header files |
| `models/Infantry-v8n-fp32.onnx` | YOLOv8-pose model: 4 plate corners plus class, 640x480 input |
| `data/original/IMU.txt` | 531 rows of timestamp and quaternion (w,x,y,z) at 24.09 Hz |
| [`CMakeLists.txt`](https://github.com/Loyeskii/rm-auto-aim-ekf/blob/main/CMakeLists.txt) | Build file; keep the MSVC `/utf-8` flag and the step that copies the OpenCV FFmpeg DLL |

## Good to know

- The input video is missing and the README gives no download link. To use your own recording you also need a matching IMU log and camera calibration.
- It tracks one robot only, set by `tracker.target_id` (default "4"). The README suggests one `Tracker` per robot plus a selection rule for multiple targets.
- The camera-to-IMU rotation is assumed, not measured. Replace the matrix in `ImuReader::cameraToBody()` with your own calibration.
- `armor_size` must be the outer light-bar corner rectangle: 135x55 mm small, 230x55 mm large. Using the 125 mm module height gives false pitch above 60 degrees and distances that are too long.
- Time steps come from IMU timestamps (0.0415 s) because the 24 fps video is labeled 30 fps. Attitude is interpolated 9 ms before each frame. Recheck both values for other hardware.
- On an armor swap, the filter changes a separate phase value and leaves heading alone, so the heading curve has no 90 degree jumps. It anchors on the plate that faces the camera most directly.
- Reported consistency: 10.2% of NIS values exceed the gate, against about 5% expected, so some outliers get through. Camera calibration error is 0.1448 px rms.
- All four plates share one radius and height, though real infantry may differ front to side. Radius is weakly observable (sigma about 0.09 m) and is clamped to 0.12 to 0.40 m.
- No license is stated. The README gives no processing speed. A replacement model must be fp32 ONNX with the same input size and output format; OpenCV DNN could not load the original fp16 weights.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
