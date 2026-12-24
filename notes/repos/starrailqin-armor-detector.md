# Armor Detector: ROS2 armor plate detection and 3D positioning node by starrailqin

<!-- source: https://github.com/starrailqin/armor-detector -->
<!-- section: vision/armor-detection -->
<!-- about: ROS2 Humble C++ node that detects armor plates with YOLOv8 in ONNX Runtime, refines light-bar corners and publishes the PnP position in the robot frame; model included. -->

A ROS2 Humble node that finds armor plates in a camera image with YOLOv8, refines the light-bar corners with classical vision, and uses PnP to output the target position in the robot frame. By GitHub user starrailqin. It covers detection and positioning; no tracking, trajectory or gimbal control is described.

[Repository](https://github.com/starrailqin/armor-detector) · C++ · license: not stated · last change 2026-09-29

## What you need

- ROS2 Humble
- OpenCV (version not stated)
- ONNX Runtime 1.24.4
- Ultralytics YOLOv8 (version not stated)
- A camera source publishing images on `/sensor_img`

## Build and run

1. Install ROS2 Humble, OpenCV and ONNX Runtime 1.24.4. The README gives no install steps for them.
2. Build from the workspace root: `colcon build`
3. Load the workspace: `source install/setup.bash`
4. Start an image source that publishes on `/sensor_img`.
5. Start the node: `ros2 run armor_detector detector_node`
6. Check the output: view `/armor_debug_image` for the drawn detections and read `/aim_target` for the result.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/starrailqin/armor-detector/blob/master/README.md) | Short Chinese description: features, dependencies, build and run commands, message fields |
| [`best.onnx`](https://github.com/starrailqin/armor-detector/blob/master/best.onnx) | Detection model in ONNX format, included in the repository |
| [`src/`](https://github.com/starrailqin/armor-detector/tree/master/src) | ROS2 source code; its contents were not listed for this note |

## Good to know

- Output is a custom message, `AimInfo`, on `/aim_target`: `int16[] coordinate` is the position in the robot frame in millimeters, and `int16 type` is the armor plate pattern class. A sentry plate gives 7; the other class numbers are not listed.
- When no armor plate is found, the node still publishes a message with `type = -1`, so receiving code must check for that value.
- For another robot, expect to replace the camera calibration used by PnP and the camera-to-robot transform. The README does not say where either is set.
- The README does not explain how the node locates `best.onnx`. Check the model path in the source before the first run.
- The author credits an armor plate dataset collected by GitHub user TAber-W. No training steps or settings are given.
- No accuracy, frame rate, latency or range figures are given, and no camera or computer model is named.
- The author looked at SZURPVision's OpenVINO deployment project as a reference but did not use that approach because it was incompatible with their hardware.
- No license is stated. Ask the author before reusing the code or the model.
- The repository was created 2026-09-27 and last changed 2026-09-29. Team and season are not stated.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
