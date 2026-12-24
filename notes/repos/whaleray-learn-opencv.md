# learn-opencv: Python OpenCV practice from image basics to RoboMaster armor plate pose

<!-- source: https://github.com/Whaleray/learn-opencv -->
<!-- section: vision/tutorials -->
<!-- about: Python OpenCV practice scripts covering image processing, camera calibration, PnP, and red/blue armor plate detection with 0.2 s constant-velocity prediction, partly on synthetic data. -->

Python practice scripts by GitHub user Whaleray in three modules: image processing, camera calibration and PnP, and RoboMaster armor plate detection with pose and motion prediction. It is a learning project tested on sample images and synthetic data, not a robot-ready auto-aim system. No robot type or team is named.

[Repository](https://github.com/Whaleray/learn-opencv) · Python · license: MIT · last change 2026-12-19

## What you need

- Python (version not stated)
- OpenCV and NumPy, installed from `requirements.txt` (versions not given in the README)
- A desktop display for most `image-processing/` scripts, which open `cv2.imshow` windows
- A real camera and your own calibration before any use on hardware

## Build and run

1. Install dependencies from the repository root: `python -m pip install -r requirements.txt`
2. Check the OpenCV and NumPy versions: `python image-processing/test_environment.py`
3. Run multi-view calibration on the synthetic chessboard images, no window needed: `python camera-geometry/camera_calibration.py`
4. Run the PnP pose and 1 px corner error experiment, terminal output only: `python camera-geometry/pnp_pose_demo.py`
5. Run the stage 1 script in `armor-plate-vision/` (Chinese file name, the one for armor plate recognition and pose). It also accepts `--calibrate` as a calibration entry point.
6. Run the stage 2 script in `armor-plate-vision/` (Chinese file name, the one for constant-velocity prediction).
7. In the `image-processing/` scripts that open preview windows, press any key to close them. Scripts find their images and `output/` folders relative to their own location.

## Where things are

| Path | What is there |
|---|---|
| [`armor-plate-vision/`](https://github.com/Whaleray/learn-opencv/tree/main/armor-plate-vision) | Stage 1 script (detection, number matching, pose), stage 2 script (prediction), sample media and a README with media license terms |
| `armor-plate-vision/prototype/lightbar_matcher.py` | Early prototype: blue light bar segmentation, long-axis angle, pairing of two bars, export of four corner points |
| `camera-geometry/camera_calibration.py` | Multi-view calibration, reprojection error, undistortion, saving to YAML |
| `camera-geometry/generate_synthetic_chessboard.py` | Renders 10 chessboard poses from a known camera matrix and 5 distortion coefficients |
| `camera-geometry/pnp_pose_demo.py` | `solvePnP` demo comparing the effect of a 1 px corner error at 30 cm and 120 cm |
| `camera-geometry/pinhole_projection.py` | 3D to 2D projection, and back-projection with depth recovery |
| `camera-geometry/config/camera.yaml` | Camera parameters from synthetic data, not from a real camera |
| `image-processing/hsv_color_segmentation.py` | HSV color thresholds, including merging the two red hue ranges |
| `image-processing/contour_filtering.py` | Contour extraction, filtered by area and aspect ratio |
| `image-processing/morphology_rotated_box.py` | Morphological opening and minimum-area rotated rectangles |
| [`requirements.txt`](https://github.com/Whaleray/learn-opencv/blob/main/requirements.txt) | Python dependencies |

## Good to know

- Detection method: HSV thresholds find light bars, bars are paired by geometry, the number is read by template matching, and `solvePnP` gives position and orientation. It handles red and blue plates on single frames.
- The README reports a stage 1 reprojection error of 0.81 px on a real sample frame. Pose there uses reference camera parameters, so this figure does not prove distance accuracy.
- Stage 2 fits a straight line to the last 10 observed positions to get velocity, then predicts 0.2 s ahead. Mean error is 0.38 mm, against 20.20 mm when the target is assumed not to move.
- The prediction result comes from a synthetic video of straight, constant-velocity motion. The README gives no results for spinning or accelerating targets.
- Calibration on 10 synthetic chessboard views gives an overall reprojection RMS of 0.071 px. Expect a different value with a real camera.
- Before use on a robot, calibrate your own camera and replace the supplied parameters.
- The README does not describe a live camera pipeline, frame rate, trajectory compensation, gimbal control or a link to the embedded controller.
- Code is under the MIT License. The real sample images come from a public test video by RobotPilots of Shenzhen University, under its own MIT License; see `armor-plate-vision/README.md`.
- Both main armor scripts have Chinese file names, so use tab completion or rename them. This note is based on the main README and top-level file list; the code was not read or run.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
