# FYT2024 radar station: single-camera YOLOv10 robot locator (Central South University)

<!-- source: https://github.com/baiyeweiguang/FYT2024_radar -->
<!-- section: vision/radar -->
<!-- about: ROS 2 Humble radar station from FYT (2024) that locates robots with one Hikvision camera, two YOLOv10-n models and two-plane perspective transforms. -->

ROS 2 radar station software that team FYT of Central South University made for the 2024 national finals. One camera finds robots and armor plates, and perspective transforms turn detections into map positions. It includes a calibration window, model weights and a referee system link. Development took about 3 days.

[Repository](https://github.com/baiyeweiguang/FYT2024_radar) · C · FYT (Central South University) · 2024 · license: not stated · last change 2024-08-15

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- Hikvision CS60 industrial camera
- Hikvision camera SDK (amd64 libraries are in the repository)
- ultralytics (Python, for the YOLOv10-n models; version not stated)
- USB-to-TTL adapter, CH340 or CH341
- Power management module, for the referee system connection

## Build and run

1. Connect the computer to the power management module through the USB-to-TTL adapter, and bind the device name to `/dev/ttyReferee`.
2. Build the ROS 2 workspace. The README gives no build command, only the next step, which expects an `install/` folder.
3. Run `source install/setup.bash`, then `ros2 launch radar_bringup bringup.launch.py`.
4. INIT stage: drag the four red points until the white outline matches the real field. This outline is for the high-ground plane.
5. Optional: press `C` for fine calibration (CALIBRATING) and move the green reprojected points to their correct places. Skip this if the outline already fits.
6. Press `V` for the height stage (PLANAR_MOVING). Drag the yellow point until the second outline (ground plane) also fits; the ring high ground's upper and lower planes are a good reference. Positioning then works.
7. Press `R` at any time to restart calibration.

## Where things are

| Path | What is there |
|---|---|
| [`radar_bringup/launch/bringup.launch.py`](https://github.com/baiyeweiguang/FYT2024_radar/blob/master/radar_bringup/launch/bringup.launch.py) | Main launch file |
| [`radar_bringup/config/`](https://github.com/baiyeweiguang/FYT2024_radar/tree/master/radar_bringup/config) | YAML settings for camera, video node, detector and launch |
| [`radar_calibrator/src/calibrator_widget.cpp`](https://github.com/baiyeweiguang/FYT2024_radar/blob/master/radar_calibrator/src/calibrator_widget.cpp) | Calibration window code; holds the `key_points` variable |
| [`radar_calibrator/src/map_widget.cpp`](https://github.com/baiyeweiguang/FYT2024_radar/blob/master/radar_calibrator/src/map_widget.cpp) | Map widget source |
| [`radar_detector/radar_detector/detector_node.py`](https://github.com/baiyeweiguang/FYT2024_radar/blob/master/radar_detector/radar_detector/detector_node.py) | Python detector node |
| [`radar_detector/radar_detector/modules/detector.py`](https://github.com/baiyeweiguang/FYT2024_radar/blob/master/radar_detector/radar_detector/modules/detector.py) | Detector module used for the models |
| [`radar_detector/model/`](https://github.com/baiyeweiguang/FYT2024_radar/tree/master/radar_detector/model) | Weights for robots (`car`) and armor plates (`armor`), as .pt and .onnx, plus `armor_new2.pt` |
| [`radar_camera_driver/src/`](https://github.com/baiyeweiguang/FYT2024_radar/tree/master/radar_camera_driver/src) | Hikvision camera node, recorder and video player |
| [`radar_referee_serial/referee/`](https://github.com/baiyeweiguang/FYT2024_radar/tree/master/radar_referee_serial/referee) | Referee system serial node, with its own README |
| [`radar_interfaces/msg/`](https://github.com/baiyeweiguang/FYT2024_radar/tree/master/radar_interfaces/msg) | ROS 2 message definitions, including a `referee` subfolder |

## Good to know

- Detection has two stages, both YOLOv10-n: the first finds robots, then the second looks for armor plates inside each cropped robot image.
- Positions come from two flat planes, high ground and ground level. A mask decides which plane a robot is on, and that plane's transform gives the map coordinates.
- All training data came from the open dataset of South China Agricultural University, because time was short. The README does not link to it.
- The first four entries of `key_points` matter most: choose fixed points that the camera can clearly see. The author says a careful first step makes the green points unnecessary in a match.
- For a different field map, change the `map_contours` and `map_colorful` image files and `key_points`. The values are pixel coordinates in `map_contours.png`; the outline can be made with Canny edge detection.
- The README places `map_contours.png` in `radar_calibrator/resources/`. Check that the map images are there after cloning; this note's file list did not name every file in `radar_calibrator/`.
- The README gives no accuracy, frame rate or computer specification, and no install steps for the dependencies.
- No license is stated. The repository was created and last changed on 2024-08-15.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
