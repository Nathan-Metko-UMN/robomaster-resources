# week5: classical OpenCV armor plate detector with monocular pose (training exercise)

<!-- source: https://github.com/3TDOVE/week5 -->
<!-- section: vision/armor-detection -->
<!-- about: ROS 2 C++ training exercise that detects red and blue armor plates with classical OpenCV and solves monocular pose, with measured thresholds, calibration tools and error tests. -->

ROS 2 C++ training homework that finds red and blue armor plates in camera images with classical OpenCV and solves their pose with PnP. Includes camera calibration and offline replay tools. Not tied to a robot type; author's team and season not stated. No tracking, trajectory or gimbal control is described.

[Repository](https://github.com/3TDOVE/week5) · C++ · license: not stated · last change 2026-12-21

## What you need

- ROS 2 Jazzy (`/opt/ros/jazzy`)
- `ros-jazzy-cv-bridge`, `python3-numpy`
- OpenCV and `rclcpp`
- Hikvision MV-CS016-10UC USB3 camera, 1440x1080 (current); earlier values came from an MV-CA013-21UC
- Separate workspace `ros2_cam_ws` with the `camera_publisher` package
- Printed chessboard: 9x6 inner corners, 25 mm squares, A4 landscape. The README points to a PDF in `docs/`, but the repository's top level shows no `docs/` folder
- Small armor plate sample: 135 mm between light bar centers, 55 mm bar length

## Build and run

1. Install dependencies: `sudo apt install -y ros-jazzy-cv-bridge python3-numpy`
2. Build in `~/armor_ws`: `source /opt/ros/jazzy/setup.bash`, `colcon build --symlink-install`, `source install/setup.bash`. Build `camera_publisher` the same way in `~/ros2_cam_ws`.
3. Test on a still image: `ros2 run armor_detector_core offline_detect <image> src/armor_detector_core/config/offline.params`
4. Start the camera: `ros2 run camera_publisher camera_node --ros-args --params-file ~/cam.yaml` (2000 us exposure, gain 0 for detection)
5. Capture chessboard images (60000 us, 18 dB, fixed focus): `ros2 run camera_calib_tool calibration_capture --ros-args --params-file src/camera_calib_tool/config/calib_capture.yaml -p save_dir:=<dir>`; press `s` to save
6. Calibrate: `ros2 run camera_calib_tool calibrate_camera --images <dir> --holdout <dir> --output ~/armor_ws/config/camera.yml --report ~/armor_ws/config/calibration_report.txt`
7. Start detection: `ros2 run armor_detect_node detect_node --ros-args --params-file ~/d.yaml` (`~/d.yaml` stands for the node's `detect_node.yaml`)
8. Start pose: `ros2 launch armor_pose_node armor_pose.launch.py camera_yml:=~/armor_ws/config/camera.yml armor_width_m:=0.135 armor_height_m:=0.055`, then `ros2 topic echo /armor_pose`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/3TDOVE/week5/blob/master/README.md) | Full write-up in Chinese: thresholds, pipeline, messages, commands, calibration and distance tests |
| `src/armor_detector_core/` | Detection library (`detector.cpp`), `offline_detect` and the `pixel_probe` tuning tool |
| `src/armor_detector_core/config/offline.params` | Thresholds for the 720x432 still image; the README also lists a separate `camera.params` for live use |
| `src/armor_detect_node/` | ROS 2 detection node; publishes `armor_detection` and a result image |
| `src/armor_pose_core/` | PnP library without ROS dependency, plus the `offline_pose` replay tool |
| `src/armor_pose_node/config/pose.yaml` | Pose node settings: plate size, topics, reprojection error filter, save folder |
| `src/camera_calib_tool/` | Chessboard capture node and offline calibration program |
| `src/armor_msgs/` | Message definitions for detections and poses |
| `config/camera.yml` | Calibration result for the author's own camera |
| `config/calibration_report.txt` | Per-image reprojection errors and capture coverage |

## Good to know

- Red uses HSV: H 0-12 or 168-180, S and V at least 90. Blue uses channel differences because overexposed bar cores turn white: B-G at least 80, B-R at least 95, V at least 110.
- After color split and morphology, bars are filtered by area, aspect ratio and tilt, then paired by geometry. A white-digit check rejects false pairs such as cyan fake bars. It outputs no plate number, only color and four corners.
- The live settings turn off both the blue channel and the digit check, because the test scene had no blue plate and the sample had no digit. Re-enable and retune both before using it on real robots.
- At 3000 us exposure, glow merged with the light bars; 2000 us fixed it. Background V fell from about 17 to 4. These readings came from the older camera, so measure again on yours.
- Reported speed: camera about 97 Hz, detection output about 37 Hz, about 27 ms per frame with rare 180 ms peaks, mean end-to-end delay 50 ms. The computer used is not stated.
- Detection is lost at under 10 degrees of roll, because the bar and its glow merge into a blob near the 2.0 aspect ratio limit. Small, distant bars are also dropped by the area filter.
- Calibration: 23 images, RMS 0.89 px; 4 held-out images averaged 0.64 px. Distance errors were 0.2 to 6.9 cm at 0.5 to 1.0 m, from single frames and a loosely held tape read to about 0.1 m.
- Pose uses `SOLVEPNP_IPPE` and keeps the candidate with the lowest reprojection error. All four tests had two candidates, and the tilted plate reached 15.8 px RMS. The error filter is off by default (`max_reproj_rms_px` 0).
- No license is stated. For another setup, recalibrate, set the real plate size and keep `rotate` the same in capture and detection; the author's camera is mounted sideways. The README does not say where to get `camera_publisher`.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
