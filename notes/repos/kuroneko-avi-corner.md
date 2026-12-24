# corner: armor plate corner bias correction for more accurate PnP in auto-aim

<!-- source: https://github.com/Kuroneko-avi/corner -->
<!-- section: vision/armor-detection -->
<!-- about: Python experiment with ready-to-load coefficients that corrects light-bar endpoint pixel bias on small armor plates before a second PnP solve; simulated data only. -->

A Python experiment that predicts the pixel error of the four light-bar endpoints on a small armor plate from a first PnP pose, subtracts it, and solves PnP again. Fitted coefficients are included for use in auto-aim code. Tested on simulated geometry only; the team is not stated.

[Repository](https://github.com/Kuroneko-avi/corner) · Python · license: MIT · last change 2026-10-23

## What you need

- Python 3, with the packages in `requirements.txt` (not listed in the README)
- `g++` to rerun the experiment
- `nlohmann/json` if the coefficients are loaded from C++
- Undistorted pinhole pixel coordinates and matching camera intrinsics
- An existing detector and PnP solver that supply the four raw endpoints and first pose

## Build and run

1. Install the packages in `requirements.txt` and make sure `g++` is available.
2. From the repository root, run `python3 run_experiment.py all` to redo the whole experiment, or `python3 run_experiment.py fit` to refit from existing data.
3. Check a single pose with `python3 run_experiment.py pose --yaw 35 --xyz 0.6 -0.25 2.5`.
4. After editing `experiment.json`, pass `--output` with a separate results folder.
5. To use it in C++, load `outputs_arena/bias_models.json` once at startup and pick one model, `occluded_top` or `visible_solid`. Never apply both.
6. Online: solve PnP on the raw points, compute yaw and position, predict the 8 pixel errors, subtract them from the raw points, then solve PnP again.
7. In Python, call `correction_using_pnp(model, raw_uv, object_points_mm, camera, settings, iterations=1)` from `armorlab/bias_fit.py`. It returns corrected points, an applied flag and a rejection reason.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Kuroneko-avi/corner/blob/main/README.md) | Endpoint definition, correction formulas, limits and commands (Chinese) |
| [`run_experiment.py`](https://github.com/Kuroneko-avi/corner/blob/main/run_experiment.py) | Command-line entry point: `all`, `fit`, `pose` |
| `armorlab/bias_fit.py` | Python correction function `correction_using_pnp` |
| [`experiment.json`](https://github.com/Kuroneko-avi/corner/blob/main/experiment.json) | Experiment settings |
| `outputs_arena/bias_models.json` | Fitted coefficients for both models |
| `outputs_arena/model_geometry.json` | Four 3D endpoints, point order and CAD hash |
| `outputs_arena/config_used.json` | Intrinsics, pose conditions and out-of-range rejection settings used in training |
| `outputs_arena/report.md` | Full results |
| `outputs_arena/compensation_before_after.png` | Error curves before and after correction |
| [`requirements.txt`](https://github.com/Kuroneko-avi/corner/blob/main/requirements.txt) | Python packages for the experiment |

## Good to know

- Reported 2D RMSE using only the first PnP pose: 0.3965 to 0.0890 px for `occluded_top`, 1.4368 to 0.1754 px for `visible_solid`. Of 240 test poses per method, 221 had all four points.
- The study covers geometric outlines only and assumes the true light-bar axis direction is known. Direction errors, glow, exposure and neural network errors are not covered, and improvement on every frame is not guaranteed.
- Camera intrinsics are assumed values, not a real calibration. The fit also assumes a level camera, a plate tilted up 15 degrees and zero roll. Refit and check with real images for any other setup.
- Endpoints are the top and bottom of the light bar's frontmost flat outline, on an axis at width ratio 0.2057 (left bar) or 0.7943 (right bar) from the left edge, not the midline. For box midlines, YOLO keypoints or other definitions, revalidate or refit first.
- Point order is top left, bottom left, top right, bottom right, in mm, spanning about 133.9 by 53.7 mm. The first PnP must use these 3D points. Pose is object to camera, with X right, Y down, Z forward; angles are in radians.
- `occluded_top` is 4th order with 70 terms. `visible_solid` is 3rd order with 35 terms and includes side faces; it may count mounting parts that do not emit light, so use it only if your segmentation covers the same area.
- When porting: error is observed minus true, so subtract it. Keep the feature standardization, and use 1000/Z with Z in mm. Check results against `compensation_points_test.csv`; `fit_predictions_test.csv` uses true poses and is not a reference.
- Correct only once and keep the raw points. Skip correction for missing points, invalid PnP, negative depth or out-of-range poses. The range check allows 15% beyond the fitted span. If the second PnP fails, keep the first pose.
- MIT license. The README gives no processing time and no real-robot test. The included STEP model is a small armor plate; no large plate model is mentioned.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
