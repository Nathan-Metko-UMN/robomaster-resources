# RoboNet: sentry-post camera robot localization, RoboMaster 2020 AI Challenge

<!-- source: https://github.com/NingMingHao/RoboNet -->
<!-- section: autonomy/ai-challenge -->
<!-- about: Locates and tracks red and blue robots from a fixed sentry-post camera for the 2020 AI Challenge, using YOLOv3-tiny, a heading network and Kalman tracking, with weights and a test video. -->

Python program that finds the map position and heading of the red and blue robots from one fixed camera at the sentry post, for the RoboMaster 2020 AI Challenge. It includes trained weights and a test video. The team is not named, and the last change was in August 2020.

[Repository](https://github.com/NingMingHao/RoboNet) · Python · 2020 · license: MIT · last change 2020-08-24

## What you need

- Python 3.7
- TensorFlow 1.15
- numpy, matplotlib
- OpenCV
- sklearn (scikit-learn)
- filterpy
- rospy, optional, for communication with robots
- For real use: a fixed camera with a global view of the field and known intrinsics

## Build and run

1. Install Python 3.7 and the listed libraries. No requirements file is listed, and only TensorFlow has a pinned version (1.15).
2. From the `RoboNet` folder, run `python yolo_test_with_camera.py`. The README does not say whether it opens `test_video.mp4` or a live camera, so check the input source in the script.
3. In the `scene_image` window, double-click 4 field keypoints in the order shown in `pics/keypoints.jpg`. `pics/select_4_keypoints.jpg` shows an example. Backspace clears the last point.
4. Press Enter to confirm the 4 points. Compare the output with `pics/test_result.gif`.

## Where things are

| Path | What is there |
|---|---|
| [`yolo_test_with_camera.py`](https://github.com/NingMingHao/RoboNet/blob/master/yolo_test_with_camera.py) | Main test script for sentry-post camera localization |
| [`yolo_tiny.py`](https://github.com/NingMingHao/RoboNet/blob/master/yolo_tiny.py) | YOLOv3-tiny class functions |
| [`coordinate_transformer.py`](https://github.com/NingMingHao/RoboNet/blob/master/coordinate_transformer.py) | Camera model and pixel-to-map coordinate conversion |
| [`Tracker.py`](https://github.com/NingMingHao/RoboNet/blob/master/Tracker.py) | Kalman tracker for robot position and heading |
| [`Car_info.py`](https://github.com/NingMingHao/RoboNet/blob/master/Car_info.py) | Robot dimension parameters |
| [`model_data/`](https://github.com/NingMingHao/RoboNet/tree/master/model_data) | Three weight files (`RedBlueDetect.h5`, `ROIFeature.h5`, `AngleEstimator.h5`), plus class and anchor lists |
| [`yolo3/`](https://github.com/NingMingHao/RoboNet/tree/master/yolo3) | YOLOv3 model definition and helper functions |
| [`test_video.mp4`](https://github.com/NingMingHao/RoboNet/blob/master/test_video.mp4) | Test video |
| [`pics/`](https://github.com/NingMingHao/RoboNet/tree/master/pics) | Software framework, network structure, loss plots, keypoint order and result animation |
| [`font/`](https://github.com/NingMingHao/RoboNet/tree/master/font) | Font used to draw the detection results |

## Good to know

- Detection has two stages: a 416x416 YOLOv3-tiny finds red and blue robots, then a 288x288 network finds wheels, numbered armor plates and tail lights inside each robot image. The authors split it to keep enough resolution for small features.
- A third network takes a 96x96 grayscale robot image and outputs the cosine and sine of the heading, which avoids the jump between 0 and 360 degrees. Zero is image right and 90 degrees is image down.
- Camera intrinsics come from Zhang's calibration method. Extrinsics come from SolvePnP using at least 4 map-to-image point pairs. A pixel is converted to a map position only if the height of that feature is known.
- Tracking adds the ID probability matrix to an IOU matrix against Kalman predictions, then assigns detections with the Hungarian algorithm. There are only four IDs: red 1, red 2, blue 1, blue 2.
- For another camera or field, expect to redo the intrinsics and keypoints. Robots that look or measure differently would likely need new values in `Car_info.py` and retrained networks.
- The README gives no training steps, and no training script or dataset is visible in the file list.
- The README text gives no position error, heading error or frame rate. It only refers to loss plots and a result animation.
- The README says rospy can be used to communicate with the robots, but gives no node, topic or message details.
- MIT license. The README points to the project wiki for the theory and perception algorithms; the wiki content was not read for this note.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
