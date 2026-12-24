# RM-Vision-Final-Test2: ROS 1 armor plate detection and tracking, tryout task (season 2027)

<!-- source: https://github.com/Lafite82official/RM-Vision-Final-Test2 -->
<!-- section: vision/armor-detection -->
<!-- about: Tryout submission for ROS Noetic and OpenCV 4.2 that detects armor plates by color, solves their pose with PnP and tracks one target with an alpha-beta filter; test bags are not included. -->

A C++14 ROS Noetic pipeline that finds red or blue armor plates in camera images, computes their 3D pose, tracks one target and predicts it 0.1 s ahead. It is one candidate's vision tryout submission, team not named. It was checked on recorded bags; no gimbal control or firing is described.

[Repository](https://github.com/Lafite82official/RM-Vision-Final-Test2) · C++ · 2027 · license: not stated · last change 2026-12-06

## What you need

- Ubuntu 20.04
- ROS Noetic (ROS 1) with catkin
- OpenCV 4.2 and `cv_bridge`
- `image_transport` with the compressed plugin
- `tf2`, `tf2_ros`, `dynamic_reconfigure`
- `rviz`, `rqt_image_view`, `rqt_reconfigure`, `rosbag`
- Input: a rosbag with compressed images and `CameraInfo`; tested images are 1440x1080. No live camera driver is described.

## Build and run

1. Install ROS Noetic and the `ros-noetic-*` packages in the `apt install` command of `README.md`, section 2.
2. Put the repository at `~/vision_final_test` (the path the README uses), then run `source /opt/ros/noetic/setup.bash`.
3. Build in that folder with `catkin_make -DCMAKE_EXPORT_COMPILE_COMMANDS=1`, then `source devel/setup.bash`. If an old binary still runs, delete `build/` and `devel/` and rebuild.
4. Start detector, tracker and RViz with `roslaunch ft_bringup demo.launch`.
5. In a second sourced terminal, play your own recording: `rosbag play --clock -l <file.bag>`. It must contain `/hk_camera/image_raw/compressed` and `/hk_camera/camera_info`.
6. In RViz, set Fixed Frame to the frame_id of your camera. The default is `hk_camera_ca`; `demo_camera.rviz` is the alternative for bags that use `camera_optical_frame`.
7. View results with `rosrun rqt_image_view rqt_image_view /ft/debug/image`. Tune color and pairing thresholds live with `rosrun rqt_reconfigure rqt_reconfigure`, node `/ft_detector`.
8. To debug the parts separately, use `roslaunch ft_bringup detector.launch` and `roslaunch ft_bringup tracker.launch`.

## Where things are

| Path | What is there |
|---|---|
| `src/ft_detector/src/armor_detector.cpp` | HSV threshold, contours, light-bar pairing, large/small plate decision, removal of false plates |
| `src/ft_detector/src/pnp_solver.cpp` | IPPE PnP, reprojection check, choice of the pose closest to the last frame |
| `src/ft_detector/src/detector_node.cpp` | ROS node: publishes `/ft/detection` and the debug image |
| `src/ft_detector/cfg/ArmorDetector.cfg` | Parameters that can be changed while running |
| `src/ft_tracker/src/tracker_node.cpp` | Tracker node; publishes the `armor_tracked` transform |
| `src/ft_detection/` | Message definitions `DetectionFrame` and `Detection`, supplied with the tryout task |
| `src/ft_bringup/config/detector.yaml` | Detection settings |
| `src/ft_bringup/config/tracker.yaml` | Tracking settings |
| `src/ft_bringup/launch/demo.launch` | Starts detector, tracker and RViz, with optional bag playback |
| [`docs/`](https://github.com/Lafite82official/RM-Vision-Final-Test2/tree/main/docs) | Data flow, debugging log, parameter notes, acceptance checklist |
| `bonus/badcase_analysis.md` | Analysis of failure cases |
| `bonus/nn_attempt.md` | Log of the unfinished ONNX neural network attempt |

## Good to know

- The test bags and ONNX model are git-ignored and not in the repository, so the README examples cannot be repeated without your own recording. No license is stated.
- Author's results: `/ft/detection` runs at about 20 to 25 Hz on 1440x1080 images and `/ft/track` at about 23 Hz. The computer is not named. ROI cropping and multithreading are suggested but not done.
- Pose check against the reference bags: a small plate gave z = 3.712 m against 3.718 m, a large plate 2.965 m against 3.026 m. These are single examples, not an error study.
- Plate size comes from light-bar spacing divided by bar length, threshold 2.90. It switches only after 5 frames in a row above 3.25 or below 2.55. A large plate seen at an angle can still be taken for a small one.
- Each light bar may belong to only one plate, which removes false plates between two real ones. The cost is possible missed plates when several are close together or partly hidden.
- The tracker is an alpha-beta filter (alpha 0.5, beta 0.1) on position and velocity, with a 0.5 m association gate. A target is dropped after 0.5 s, then gets a new ID. No model of a spinning robot is described.
- PnP assumes light-bar spacing of 235 mm (large) or 120 mm (small) and a bar length of 55 mm. The length was inferred from the supplied data, so measure your plates and update the YAML.
- Detection uses no neural network, and `confidence` is always 1.0. The FP16 ONNX model failed in OpenCV 4.2; it ran in ONNX Runtime for Python but is not connected to the pipeline.
- A rule suppresses light-bar reflections on the floor, but extreme scenes can still give false detections. The README and the listed docs are in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
