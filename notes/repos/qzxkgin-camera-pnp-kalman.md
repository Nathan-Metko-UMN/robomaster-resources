# camera-pnp-kalman: armor plate PnP and Kalman demo in Python, Liesun (Falcon) team, 2027

<!-- source: https://github.com/qzxkgin/camera-pnp-kalman -->
<!-- section: vision/prediction-ballistics -->
<!-- about: Python training demo for a fixed camera: chessboard calibration, YOLO-pose armor plate corners, solvePnP position and a Kalman filter with 0.1 s prediction. -->

Python training exercise, the fifth assignment of the Liesun (Falcon) team's algorithm group. It calibrates a camera, finds armor plates with a YOLO-pose model, solves position with solvePnP, and filters and predicts motion with a Kalman filter. It works with one fixed camera and has no gimbal control or robot link in the README.

[Repository](https://github.com/qzxkgin/camera-pnp-kalman) · Python · 2027 · license: not stated · last change 2026-12-21

## What you need

- Ubuntu; the README assumes a VMware or VirtualBox virtual machine
- Python with a virtual environment; packages in `requirements.txt`, versions not given in the README
- OpenCV with GUI support (`opencv-python`), or run without a window
- Ultralytics with torch (about 2 to 3 GB), or ONNX Runtime only (a few hundred MB)
- USB camera; default capture is 1280x720 at 60 fps
- Printed chessboard, 9x6 inner corners, 25 mm squares by default
- Your own YOLO-pose armor plate weights: `best.pt` or `best.onnx`

## Build and run

1. Clone the repository. If you use a VM shared folder, copy the project to the home directory first, because creating the virtual environment in a shared folder often fails.
2. Run `bash scripts/setup_ubuntu.sh`, or add `--onnx-only` to skip torch, then `source .venv/bin/activate`. For ONNX only, set `detector.backend` to `onnx` in `configs/default.yaml`.
3. Put weights in `weights/` with `bash scripts/prepare_weights.sh /path/best.pt /path/best.onnx`.
4. Check the setup with `python -m src.check_env` and `python tests/test_offline.py`. The offline tests need no camera or weights.
5. Try a video: `python -m src.main --detector onnx --source assets/armor_raw.mp4 --record --allow-default-intrinsics`. Distances are only rough without calibration.
6. Put 15 to 25 chessboard photos in `calib_images/` and run `python -m src.camera_calib --images calib_images`. This writes `configs/camera.yaml`. Aim for RMS below 0.5 px.
7. Set the measured armor plate size in `configs/default.yaml`, then run `python -m src.main --detector onnx --source 0 --width 1280 --height 720`. Press `q` or ESC to quit.
8. Compare raw and filtered data with `python scripts/analyze_log.py results/logs/session.csv`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/qzxkgin/camera-pnp-kalman/blob/main/README.md) | Setup, tuning table, troubleshooting and algorithm notes, in Chinese |
| `configs/default.yaml` | All settings: camera, detector, armor plate size, Kalman filter, output |
| `src/main.py` | Main program: detection, PnP, filtering, display and logging |
| `src/geometry.py` | Corner ordering, choice between the two solvePnP solutions, refinement, drawing |
| `src/kalman.py` | Six-state constant-velocity Kalman filter with outlier gate and prediction |
| `src/detector.py` | Ultralytics and ONNX Runtime detector backends |
| `src/camera_calib.py` | Chessboard calibration from photos or a live camera |
| `tests/test_offline.py` | Numeric checks for calibration, PnP and the filter |
| [`scripts/`](https://github.com/qzxkgin/camera-pnp-kalman/tree/main/scripts) | Ubuntu setup, weight copying, demo run and log analysis |
| [`docs/`](https://github.com/qzxkgin/camera-pnp-kalman/tree/main/docs) | Math derivations and an experiment record, both with Chinese file names |

## Good to know

- Weights are not in git by default and the README gives no download link. The helper script copies them from a neighboring assignment folder, so expect to supply your own four-corner model.
- PnP uses `SOLVEPNP_IPPE` to get both solutions for a flat target, rejects negative depth and back-facing ones, prefers low reprojection error and continuity with the last frame, then refines with `solvePnPRefineLM`.
- The filter rejects outliers with a Mahalanobis gate of 16.27, restarts after 4 rejected frames in a row, and adapts measurement noise from the last 24 measurements. Default prediction is 0.10 s ahead.
- Author's 60-frame test on a 4K phone video: raw jitter 0.227 m, filtered 0.058 m, a 3.91x reduction. It used fallback camera parameters, so absolute distances are not valid.
- Speed in that 4K CPU test rose from 2.9 to 5.7 fps. The README expects over 30 fps at 1280x720, but shows no full measurement for it.
- On 12 synthetic chessboard images with a true fx of 900, calibration returned fx 900.4 with RMS 0.09 px. Do not re-sort the corners OpenCV returns: doing so raised RMS to 31 px.
- Change `armor.default_size` (0.135 x 0.125 m by default) to your measured plate size, or all distances scale wrongly. Large and small plates need separate sizes in `armor.classes`. Calibration resolution must match capture resolution.
- The filter tracks one plate in the camera frame of a fixed camera. The README describes no gimbal angle input, spinning-target model, trajectory drop compensation or serial output, so it is not a full auto-aim system.
- No license is stated. The repository was created and last changed on 2026-12-21 and has 0 stars.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
