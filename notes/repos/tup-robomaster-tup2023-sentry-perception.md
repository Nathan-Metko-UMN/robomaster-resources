# TUP2023-Sentry-Perception: all-around armor plate detection for sentry (TUP, 2023)

<!-- source: https://github.com/tup-robomaster/TUP2023-Sentry-Perception -->
<!-- section: vision/armor-detection -->
<!-- about: ROS 2 node by TUP (2023) that detects armor plates around a sentry with three USB cameras and OpenVINO, then merges the results in the robot frame at 20 Hz. -->

ROS 2 package from team TUP (Shenyang Aerospace University) that detects armor plates around a sentry with left, right and rear USB cameras and publishes nearby robots in the robot frame. This is a reduced branch without the OAK depth camera, meant as a base for further development.

[Repository](https://github.com/tup-robomaster/TUP2023-Sentry-Perception) · C++ · TUP (Shenyang Aerospace University) · 2023 · license: not stated · last change 2024-03-18

## What you need

- ROS 2 (distribution not stated)
- OpenVINO for neural network inference (version not stated)
- Three USB cameras: left, right, rear (models not stated)
- usb_cam ROS package (copy included)
- `Detection.msg` and `DetectionArray.msg` (definitions in `perception_detector/msg`)
- TF transforms from each camera frame to `base_link`

## Build and run

1. Make the two message types available: edit the `perception_detector` CMakeLists to build the definitions in `perception_detector/msg`. The code otherwise expects them from a package named `global_interface`.
2. In `usb_cam/config`, create one folder per camera with `camera_info.yaml` (intrinsics) and `params.yaml` (camera settings).
3. In `perception_detector/config/config.yaml`, add an entry per camera with `image_topic`, `frame_id` and `camera_info_path`. Replace the example's absolute path under `/home/tup/ros2_ws` with your own.
4. In `perception_detector/launch/armor_detector.launch.py`, add a node that starts each camera.
5. After building and launching, read results on `/perception_info` and view markers on `/visual_robot`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/tup-robomaster/TUP2023-Sentry-Perception/blob/no_depthai/README.md) | Topics, file tree, algorithm description and setup steps, in Chinese |
| `perception_detector/src/detector_node.cpp` | Main perception node |
| `perception_detector/src/armor_detector/armor_detector.cpp` | Armor plate detection |
| `perception_detector/src/inference/inference_api2.cpp` | Neural network inference code |
| `perception_detector/config/config.yaml` | Per-camera topic, frame and intrinsics path |
| `perception_detector/launch/armor_detector.launch.py` | Launch file; camera nodes are added here |
| `perception_detector/model/` | Folder for the network weights |
| `perception_detector/msg/` | Definitions of the two detection messages |
| [`usb_cam/`](https://github.com/tup-robomaster/TUP2023-Sentry-Perception/tree/no_depthai/usb_cam) | USB camera driver package and its camera configs |
| [`pic/`](https://github.com/tup-robomaster/TUP2023-Sentry-Perception/tree/no_depthai/pic) | Images for the documentation |

## Good to know

- Purpose: the team's industrial cameras have a narrow field of view, so USB cameras extend the area in which enemy robots can be detected.
- Each camera gets its own inference instance. Detections are transformed to `base_link` and buffered; post-processing runs at 20 Hz on detections from a recent time window.
- NMS (duplicate removal) stage 1 merges plates by 3D distance and counts overlapping plates of the same class. Stage 2 sorts by that count and filters by class, to reject false detections and repeated robots.
- The README still lists the OAK input topic `/color/yolov5` and describes the OAK adapter, although it says this branch keeps only OpenVINO inference on USB cameras.
- The README says the related auto-aim code was not yet cleaned up for release, which is why the two message definitions are supplied here separately.
- Image topic names differ inside the README: the table lists `/usb_left`, while the config example uses `/usb_left/image_raw`. Check them against your camera node.
- The README gives no build or launch commands, no ROS 2 or OpenVINO versions, and no computer or camera models.
- No accuracy, detection range or latency figures are given. The 20 Hz value is the post-processing call rate, not a measured inference speed.
- No license is stated in the README or the repository listing. Ask the authors before reusing the code.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
