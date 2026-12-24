# BNGU vision group recruiting tryout: one recruit's OpenCV and solvePnP exercises

<!-- source: https://github.com/qwertyuiopghy/- -->
<!-- section: vision/tutorials -->
<!-- about: One recruit's Python and OpenCV tryout exercises for the BNGU vision group: HSV segmentation, light-bar pairing on video, chessboard calibration and solvePnP pose of a paper rectangle. -->

Python and OpenCV scripts one student wrote for the BNGU (Beijing campus) RoboMaster vision group tryout: color segmentation, contour boxing, armor plate light-bar pairing on video, camera calibration and solvePnP pose. These are finished learning exercises, not robot code: there is no gimbal control or link to an embedded controller.

[Repository](https://github.com/qwertyuiopghy/-) · Python · license: MIT · last change 2026-05-31

## What you need

- Windows or Ubuntu 22.04 with a graphical desktop (scripts open OpenCV windows)
- Python 3.x (minor version not given)
- `opencv-python` (version not given)
- `numpy` (version not given)
- A camera that OpenCV can open, for calibration and live pose (model not given)
- Printed chessboard with 9 x 6 inner corners and 25 mm squares
- Flat paper rectangle, 100 mm x 70 mm, as the pose target

## Build and run

1. Install the libraries: `pip install opencv-python numpy`. A virtual environment is optional.
2. Change into each experiment's folder before running its script, because images and videos are read by relative path.
3. Color segmentation: in `color_segmentation/`, run the only Python script. It reads `text.png` and writes `img_out.png`.
4. Contours: in `contour_polygon/`, run the Python script there. The results are `1_Contours_Pro.png` and `2_FinalBox_Pro.png`.
5. Armor plate video: in the subfolder of `contour_polygon/`, run `python 2.py`. Space pauses so you can move the sliders, `q` quits, and the output is `Result_Output.mp4`.
6. Calibration: in `solvepnp_pose/`, run the image capture script, then the intrinsics script. The second one writes `camera_params.npz`. Both have Chinese file names.
7. Pose: in `solvepnp_pose/`, run the third script. It loads `camera_params.npz`, opens the camera, finds the rectangle, draws its 3D axes and translation in mm, and saves a result video.
8. If the camera does not open, change the `0` in `cv2.VideoCapture(0)` to another camera index.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/qwertyuiopghy/-/blob/main/README.md) | Full write-up in Chinese: process steps, thresholds, key code and problems found for each experiment |
| Environment test folder (Chinese name) | `text.py` opens one image in a window to confirm that OpenCV works |
| [`color_segmentation/`](https://github.com/qwertyuiopghy/-/tree/main/color_segmentation) | HSV color segmentation script, input `text.png`, output `img_out.png` and a screen recording |
| [`contour_polygon/`](https://github.com/qwertyuiopghy/-/tree/main/contour_polygon) | Contour, bounding box and polygon fitting script with input `test3.png` and two result images; its subfolder holds the armor plate video test |
| contour_polygon/ (subfolder with a Chinese name) | `2.py` for light-bar detection and pairing, the source video and `Result_Output.mp4` |
| [`solvepnp_pose/`](https://github.com/qwertyuiopghy/-/tree/main/solvepnp_pose) | Three scripts (capture, calibration, live pose), a chessboard picture and demo videos, including `solvepnp_result.mp4` |
| `solvepnp_pose/camera_params.npz` | Saved camera matrix and distortion coefficients for the author's own camera |
| `solvepnp_pose/calibration_images/` | The author's chessboard photos, `img_0.jpg` onward |
| [`LICENSE`](https://github.com/qwertyuiopghy/-/blob/main/LICENSE) | MIT license |

## Good to know

- Light-bar detection is rule-based: HSV mask for blue, morphological closing, area and aspect ratio filters, then pairing by center distance, tilt angle and length difference. The described mask covers blue only, so red plates need a new color range.
- `2.py` has sliders for halo brightness, halo saturation, minimum area, minimum and maximum aspect ratio, and maximum armor width. It also rotates each frame to correct the source video, so check that step before using your own footage.
- The segmentation example uses fixed HSV limits: H 150 to 179, S 40 to 255, V 50 to 255. The author says they must be retuned by hand for other images or lighting.
- The author reports a mean calibration reprojection error of about 0.0391 px. No detection rate, frame rate or pose accuracy is given.
- `camera_params.npz` is valid only for the author's camera. Recalibrate for yours, and keep the same resolution for calibration and pose.
- For another target, measure it and change `RECT_W` and `RECT_H` (mm). Image corners must run top left, top right, bottom right, bottom left to match the 3D points.
- Pose uses `cv2.SOLVEPNP_IPPE` for the flat target and falls back to `cv2.SOLVEPNP_ITERATIVE` if OpenCV lacks it. It runs on a paper rectangle and is not connected to the armor plate detector.
- Stray light can pass as a light bar, brightness changes upset the HSV thresholds, and pose axes jitter. There is no tracking or filtering. The GitHub description mentions tag recognition, but the README lists ArUco and AprilTag only as future work.
- MIT license. The author states that generative AI helped with learning, debugging and the README, and that all code was run locally.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
