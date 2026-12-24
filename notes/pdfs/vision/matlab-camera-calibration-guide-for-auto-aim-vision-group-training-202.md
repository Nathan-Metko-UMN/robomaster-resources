# MATLAB camera calibration guide for auto-aim, vision group training, 2026 season

<!-- source: https://github.com/flairziv/Visual-Group-Training -->
<!-- section: vision/camera-calibration -->
<!-- about: Beginner guide to calibrating an auto-aim camera with MATLAB, from checkerboard capture to the ROS config files. -->

An 18-page step-by-step training guide (V1.0, September 2025) for new vision group members in the 2026 season. It covers calibrating a robot's industrial camera with MATLAB's Camera Calibrator and putting the result into a ROS auto-aim project. The project folder is named FosuVision.

[Chinese PDF](https://raw.githubusercontent.com/flairziv/Visual-Group-Training/main/MATLAB_Camera_Calibration_Training.pdf) · [Repo](https://github.com/flairziv/Visual-Group-Training) · 18 pages · 2026

## Key points

- Purpose: auto-aim's solvePnP step needs the camera's intrinsic matrix (fx, fy, cx, cy) and distortion coefficients to relate pixels to real-world positions.
- Setup: MATLAB, the camera to be calibrated (MindVision and Hikvision industrial cameras are the examples) and a checkerboard with 15 mm squares. Enter the square size when importing the images.
- Capture 100-150 checkerboard images. Put the board in the center and all four corners of the frame, and vary its rotation and tilt.
- Images are captured on the robot through the auto-aim code: create a save_pic folder under src, run the program, open rqt and set is_save_pic to 1.
- MATLAB steps: Apps > Camera Calibrator > Add Images, delete images where corners were not detected, Calibrate, then Export Camera Parameters as a cameraParams object.
- The target is a reprojection error below 0.1 pixel. If the error is too large, add more images from different angles.
- Results go in two places: camera_info.yaml in rm_vision_bringup/config, and CamLens.json in the uniconfig folder under armor_tracker/data.
- When copying values by hand, swap the order of the two image size numbers from MATLAB. Enter the distortion values in order, without swapping.
- Recalibrate every time the lens is changed, and about once a month otherwise. Keep the camera upright during capture to avoid inverted images.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Purpose, basic theory, equipment |
| 4-5 | Capturing checkerboard images on the robot |
| 5-8 | Opening Camera Calibrator and importing images |
| 9 | Corner detection and removing bad images |
| 10-11 | Running calibration and checking error |
| 12 | Exporting the parameters |
| 13-17 | Copying results into the auto-aim config files |
| 18 | Common problems and recalibration interval |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
