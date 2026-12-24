# RoboMaster-Armor-Detection: YOLO and OpenCV robot and armor detector in C++ (bret46)

<!-- source: https://github.com/bret46/RoboMaster-Armor-Detection -->
<!-- section: vision/armor-detection -->
<!-- about: Visual Studio C++ demo that detects and tracks RoboMaster robots and armor plates in video, using a YOLO26n ONNX model on CPU plus OpenCV light-bar matching. -->

Windows C++ program by GitHub user bret46 that finds red, blue and dead robots and red or blue armor plates in a recorded video, tracks robots by ID and saves an annotated video. It is a detection demo: it has no pose solving, number recognition or auto-aim.

[Repository](https://github.com/bret46/RoboMaster-Armor-Detection) · C++ · license: not stated · last change 2026-08-19

## What you need

- Windows
- Visual Studio with C++ (project file `CV.slnx`)
- OpenCV 4.8.0 with the DNN module
- CPU only; no NVIDIA CUDA GPU needed
- Ultralytics YOLO, for training and ONNX export
- An input video file

## Build and run

1. Install OpenCV (the author used 4.8.0) and configure it for Visual Studio.
2. Open `CV.slnx` in Visual Studio.
3. In `CV1.cpp`, set `modelPath` to your copy of `model/best.onnx`, `videoPath` to the input video and `outputPath` to the result video.
4. Build and run. The program processes the video frame by frame and writes the result to `outputPath`.
5. Press `ESC` to stop early.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/bret46/RoboMaster-Armor-Detection/blob/main/README.md) | Method, validation results, setup and known problems (Chinese) |
| [`CV1.cpp`](https://github.com/bret46/RoboMaster-Armor-Detection/blob/main/CV1.cpp) | The only C++ source file listed; model and video paths are set here |
| [`CV.slnx`](https://github.com/bret46/RoboMaster-Armor-Detection/blob/main/CV.slnx) | Visual Studio solution to open |
| [`CV.vcxproj`](https://github.com/bret46/RoboMaster-Armor-Detection/blob/main/CV.vcxproj) | Visual Studio project settings |
| [`model/`](https://github.com/bret46/RoboMaster-Armor-Detection/tree/main/model) | Trained network `best.onnx`, 320x320 input |
| [`data.yaml`](https://github.com/bret46/RoboMaster-Armor-Detection/blob/main/data.yaml) | Dataset configuration file for the YOLO training |
| [`demo/`](https://github.com/bret46/RoboMaster-Armor-Detection/tree/main/demo) | Example detection image `example.jpg` |

## Good to know

- Five classes: 0 red_armor, 1 red_robot, 2 blue_robot, 3 dead_robot (lights off), 4 blue_armor. Armor numbers are not read.
- Validation after one training run of YOLO26n at 320x320: precision 0.880, recall 0.861, mAP@0.50 0.930, mAP@0.50:0.95 0.624. Armor is harder to detect than robots because it is small.
- Inside each detected robot box, OpenCV thresholds brightness, filters contours for thin, near-vertical light bars and pairs them into armor candidates. These are merged with the YOLO armor boxes, followed by NMS.
- Robots are matched between frames by class, IoU, center distance and predicted velocity, and held for a few missed frames. Armor gets only a short cache and no long-term ID.
- Known problems: missed armor at some angles, motion blur, overexposed or blocked light bars, small distant armor, and false robot detections on pillars, people or reflective structures.
- Not implemented, listed as future work: Kalman filter, armor number recognition, armor pose, PnP distance and angle, and the auto-aim pipeline.
- The README describes video file input only. It gives no live camera or embedded controller interface and no frame rate or latency figures.
- The training dataset is described only as an open-source RoboMaster set, without a name or link. No training script appears in the file list.
- No license is stated. The README says a full result video is under GitHub Releases.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
