# WildWolf ICRA sentry post: fixed-camera robot detection and field positioning

<!-- source: https://github.com/wildwolf-team/WildWolf_ICRA_SENTRY -->
<!-- section: autonomy/ai-challenge -->
<!-- about: C++ fixed-camera post for the ICRA contest that detects robots with YOLOv5, computes their field positions and broadcasts them over ZeroMQ. -->

C++ code by the WildWolf team for a fixed camera post at the ICRA contest. It detects robots and armor plates with YOLOv5, computes each robot's field position, and broadcasts color, number and position to friendly robots. The README explains the method but gives no setup steps.

[Repository](https://github.com/wildwolf-team/WildWolf_ICRA_SENTRY) · C++ · wild wolf (Guangzhou City University of Technology) · license: not stated · last change 2022-09-26

## What you need

- YOLOv5 v6.0 (used to train the detection model)
- NVIDIA GPU with TensorRT (tested on a 90 W GTX 1660 Ti)
- OpenCV
- ZeroMQ
- A fixed camera overlooking the field (model not stated)

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/wildwolf-team/WildWolf_ICRA_SENTRY/blob/main/README.md) | Method description in Chinese: detection, positioning, height correction, transmission |
| [`v6.0/`](https://github.com/wildwolf-team/WildWolf_ICRA_SENTRY/tree/main/v6.0) | Folder that appears to be named after the YOLOv5 version; its contents were not listed, so check it first for the main code |
| Secondary sentry post folder (Chinese name) | Contents not listed and not explained in the README |
| Three top-level PNG files (Chinese names) | By file name: the formula, a sentry post simulation picture, and a "figure B" |

## Good to know

- TensorRT inference times at 640x640 on a 90 W GTX 1660 Ti: YOLOv5s 4 ms, YOLOv5m 7 ms, YOLOv5l 14 ms. No detection or position accuracy is reported.
- Calibration is manual: you click four chosen field points in the camera image, and they are matched to known map coordinates to get the perspective transform matrix. A moved camera or a different field needs new points.
- The model classes armor plates by color and number, but not robots. A robot gets its identity when a plate's center falls inside the lower part of that robot's box, so a robot with no visible plate has no identity from this step.
- The transform is valid at ground level, so using the center of a robot's box gives an error that grows with distance. The fix shortens the distance from the post's ground point by the ratio of half the robot height to the camera height.
- For another setup, measure the camera height and half the robot height again, since the correction depends on both.
- The post acts as the ZeroMQ server and broadcasts all robot data; robots connect as clients. The README does not give the message format, ports or addresses.
- The README gives no build steps, camera model, or versions for TensorRT, OpenCV and ZeroMQ. It mentions a training dataset (robots, armor plates, numbers) and a trained model but does not say where to get either.
- A second top-level folder with a Chinese name is for the secondary sentry post. The README does not explain how it differs from the main one.
- No license is stated. The last change was on 2022-09-26.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
