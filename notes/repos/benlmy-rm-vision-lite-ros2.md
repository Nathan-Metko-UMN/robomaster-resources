# rm_vision_lite_ros2: CPU-only armor plate detection in Python for ROS 2 Jazzy

<!-- source: https://github.com/Benlmy/rm_vision_lite_ros2 -->
<!-- section: vision/armor-detection -->
<!-- about: Two-node Python demo for ROS 2 Jazzy that detects armor plates in recorded video with YOLOv8s on CPU plus light bar matching, and publishes a 2D center at about 30 Hz. -->

Two Python ROS 2 nodes that find armor plates in single-camera video, using YOLOv8s and classic light bar matching, and publish a 2D target center at about 30 Hz. By GitHub user Benlmy, team not stated. It is a demo on recorded video: no camera driver, 3D pose or gimbal control is described.

[Repository](https://github.com/Benlmy/rm_vision_lite_ros2) · Python · license: not stated · last change 2026-03-08

## What you need

- Ubuntu 24.04, native or under WSL
- ROS 2 Jazzy
- Python 3 with `onnxruntime` (runs on CPU, no GPU needed)
- `ultralytics` (YOLOv8 package)
- `opencv-python==4.8.1.78`
- NumPy 1.26.4 (2.x crashes `cv_bridge`)
- `cv_bridge` for ROS 2
- A local video file as image source

## Build and run

1. Install the Python packages: `pip3 install onnxruntime ultralytics opencv-python==4.8.1.78`. Ubuntu 24.04 blocks global pip installs, so the author adds `--break-system-packages`.
2. Pin NumPy to 1.26.4, for example `pip3 install numpy==1.26.4 --break-system-packages`. The README names the version but gives no command.
3. In every terminal, run `source /opt/ros/jazzy/setup.bash`.
4. Terminal 1, from the repository root: `python3 src/video_pub.py` to publish the video frames.
5. Terminal 2, from the repository root: `python3 src/vision_sub.py` to run detection and open the three-panel window.
6. Terminal 3: `ros2 topic echo /armor_target_center` to watch the output coordinates.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Benlmy/rm_vision_lite_ros2/blob/rm_vision_lite_ros2/README.md) | Design summary, dependencies, two install fixes and run commands (Chinese) |
| `src/video_pub.py` | Reads a local video and publishes frames as `sensor_msgs/Image`, standing in for a camera |
| `src/vision_sub.py` | Runs light bar matching and ONNX inference, draws the window, publishes the target center |
| [`models/`](https://github.com/Benlmy/rm_vision_lite_ros2/tree/rm_vision_lite_ros2/models) | Contents not listed; probably the YOLOv8s weights, which the README calls `best.pt` and `best.onnx` |
| [`data/`](https://github.com/Benlmy/rm_vision_lite_ros2/tree/rm_vision_lite_ros2/data) | Contents not listed; possibly the test video |

## Good to know

- Output is a `geometry_msgs/Point` on `/armor_target_center` holding a 2D armor plate center. The README mentions no distance, pose solving, tracking, trajectory compensation or serial link, so it is not a full auto-aim.
- Both detection methods run inside one image callback, so the original, classic and neural network panels always show the same frame. The author chose this over a multi-node C++ pipeline to avoid dropped frames and tearing.
- The classic method subtracts color channels to isolate red or blue light bars. It then pairs bars using a height difference under 40%, aligned vertical centers and an aspect ratio limit, to reject wheel reflections.
- The author reports 99% mAP50 for YOLOv8s trained on an open RoboMaster dataset. The dataset is not named, and no test conditions are given.
- The 30 Hz figure comes without a CPU model, input resolution or latency, so measure it on your own computer.
- NumPy 2.x causes a segmentation fault in the ROS 2 `cv_bridge`. The author's fix is NumPy 1.26.4 with OpenCV 4.8.1.
- To use it on a robot, replace `video_pub.py` with a camera node that publishes `sensor_msgs/Image`. The README does not give the input topic name or explain how to choose the enemy color.
- No license is stated, so ask the author before reusing the code or weights. The repository was created and last changed on 2026-03-08.
- The scripts start directly with `python3`; the README describes no colcon build or launch file. It also does not say how to set the video or model path, so check both scripts first.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
