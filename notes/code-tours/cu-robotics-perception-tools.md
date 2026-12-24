# Code tour: CU Robotics perception-tools: calibration and synthetic armor plate images (2027)

<!-- source: https://github.com/CU-Robotics/perception-tools -->
<!-- section: vision/camera-calibration -->
<!-- about: Docker tools that calibrate a camera rig with mrcal and render armor plate images at known poses in Blender, warped to match the real camera lens. -->

Python tools that run on a PC in the `calibration-tools` Docker container. One calibrates a camera rig with mrcal; the other renders armor plate images at known poses in Blender and warps them to the real lens model. Both pipelines are written end to end, but calibration has a two-camera assumption and the renderer writes no corner labels.

[Repository](https://github.com/CU-Robotics/perception-tools) · CU Robotics (University of Colorado Boulder) · 2027 · license: MIT · commit `c312805` of 2026-10-15

## How it runs

1. Start-up: `compose.yaml` builds the `calibration-tools` service, mounts the repo at `/workspace` and `~/hive-calib` at `/hive-calib`, and sets `PYTHONPATH=/workspace/src`. Add `compose.x11.yaml` for image display and `compose.nvidia.yaml` for a GPU.
2. Calibration input: `src/calibration_tools/calibrate.py` reads the target YAML from `/hive-calib` and picks the batch folder given by `-b`, or the most recently modified one. `make_detector()` in `detection.py` builds the board detector.
3. Detection: `process_dataset_detections()` in `detection.py` treats each batch subfolder as one camera, applies CLAHE and a 3x3 blur, finds board points as (x, y, weight), and caches them in `/tmp/calib-detections-<key>.pkl`.
4. Assembly: `assemble_mrcal_observations()` in `mrcal_helpers.py` joins cameras by image file name without extension, so images taken at the same moment must share a name. Frames with no detection are dropped.
5. Solve: `solve()` in `mrcal_helpers.py` seeds with `mrcal.seed_stereographic`, refines geometry, then focal length and center, then runs a full `LENSMODEL_OPENCV8` solve with outlier rejection. It prints the RMS error in pixels.
6. Calibration output: `calibrate.py` writes one `<camera>.cameramodel` per camera to `/tmp/hive-models/<batch>/`.
7. Synthetic start: run `./scripts/synthesize_dataset --config <manifest>`. The script's contents were not shown; the order of the next three steps follows from the files each one reads and writes.
8. Synthetic poses: `src/synthetic/bake_poses.py` turns each manifest pose into an object-to-camera transform per camera, fits one Blender focal length that covers every lens, and writes `baked_poses.npy` and `bakery.json`.
9. Render: `src/synthetic/render_pose.py` runs inside Blender, moves `robot_camera` around `object_frame`, and saves `renders/<camera>/000000.png` onward plus `blender_intrinsics_core.npy`.
10. Warp: `src/synthetic/postprocess.py` remaps each pinhole render to the real camera model with `mrcal.image_transformation_map` and saves it in `warped/<camera>/`. All run files sit in `.scratch/synthetic/<name>/`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/CU-Robotics/perception-tools/blob/c3128056717a16da898bf62064319db42cf85bee/README.md) | Commands for both tools, their options, and the advice to render larger than the real camera resolution |
| [`compose.yaml`](https://github.com/CU-Robotics/perception-tools/blob/c3128056717a16da898bf62064319db42cf85bee/compose.yaml) | Docker service, mounts and `PYTHONPATH`; `compose.x11.yaml` and `compose.nvidia.yaml` add display and GPU |
| [`src/calibration_tools/calibrate.py`](https://github.com/CU-Robotics/perception-tools/blob/c3128056717a16da898bf62064319db42cf85bee/src/calibration_tools/calibrate.py) | Calibration entry point: arguments, debug viewer, solve, model output |
| [`src/calibration_tools/detection.py`](https://github.com/CU-Robotics/perception-tools/blob/c3128056717a16da898bf62064319db42cf85bee/src/calibration_tools/detection.py) | Target config classes, three board detectors, image preprocessing, detection cache |
| [`src/calibration_tools/mrcal_helpers.py`](https://github.com/CU-Robotics/perception-tools/blob/c3128056717a16da898bf62064319db42cf85bee/src/calibration_tools/mrcal_helpers.py) | Builds the mrcal arrays and runs the staged optimization in `solve()` |
| [`configs/synthetic/default.json`](https://github.com/CU-Robotics/perception-tools/blob/c3128056717a16da898bf62064319db42cf85bee/configs/synthetic/default.json) | Example synthetic dataset manifest (contents not shown in the source read for this tour) |
| [`src/synthetic/common.py`](https://github.com/CU-Robotics/perception-tools/blob/c3128056717a16da898bf62064319db42cf85bee/src/synthetic/common.py) | `Manifest` schema: name, scene, cameras, render size, list of poses; also the run folder path |
| [`src/synthetic/bake_poses.py`](https://github.com/CU-Robotics/perception-tools/blob/c3128056717a16da898bf62064319db42cf85bee/src/synthetic/bake_poses.py) | Pose math, camera extrinsics and `fit_blender_focal()` |
| [`src/synthetic/render_pose.py`](https://github.com/CU-Robotics/perception-tools/blob/c3128056717a16da898bf62064319db42cf85bee/src/synthetic/render_pose.py) | Blender script: OpenCV to Blender axis change, camera settings, render loop |
| [`src/synthetic/postprocess.py`](https://github.com/CU-Robotics/perception-tools/blob/c3128056717a16da898bf62064319db42cf85bee/src/synthetic/postprocess.py) | Warps pinhole renders to the real lens model |
| [`scripts/`](https://github.com/CU-Robotics/perception-tools/tree/c3128056717a16da898bf62064319db42cf85bee/scripts) | `synthesize_dataset` (the README entry point), `push_models` and `xauth_docker`; contents not shown |
| [`assets/`](https://github.com/CU-Robotics/perception-tools/tree/c3128056717a16da898bf62064319db42cf85bee/assets) | `small_armor_plate.blend` scene and a sample model, `basler_kowa_sample.cameramodel` |
| [`src/utilities/`](https://github.com/CU-Robotics/perception-tools/tree/c3128056717a16da898bf62064319db42cf85bee/src/utilities) | `cv.py`: image viewer `gallery()`, `TextBox`, `silence_stderr()`; `paths.py`: repo-relative paths |
| [`python/bindings.cc`](https://github.com/CU-Robotics/perception-tools/blob/c3128056717a16da898bf62064319db42cf85bee/python/bindings.cc) | pybind11 module `ethz_apriltag2_python` exposing the `Checkerboard` and `Aprilgrid` detectors |
| [`libs/ethz_apriltag2/`](https://github.com/CU-Robotics/perception-tools/tree/c3128056717a16da898bf62064319db42cf85bee/libs/ethz_apriltag2) | C++ AprilTag and grid target library behind those bindings; read only if tag detection fails |
| [`src/sandbox/state_estimation_study.ipynb`](https://github.com/CU-Robotics/perception-tools/blob/c3128056717a16da898bf62064319db42cf85bee/src/sandbox/state_estimation_study.ipynb) | State estimation notebook (contents not shown); none of the Python files shown import it |

## To run it on your robot

- Target: put a YAML in `~/hive-calib` and pass its full file name to `-t`. Set `type` to `strong_checkerboard` or `weak_checkerboard` (`rows`, `cols`, `spacing_m`), or `aprilgrid` (`tag_rows`, `tag_cols`, `tag_size_m`, `tag_spacing_m`).
- Images: lay out `~/hive-calib/<batch>/<camera>/<frame>.<ext>` with nothing but images in the camera folders. The README says hive's `pull_batch` tool does this; without hive you must do it yourself.
- Focal length: pass `-f` in pixels for your lens and sensor. The README advises taking it from an existing calibration.
- Camera count: in `solve()` in `mrcal_helpers.py`, replace the 2 in `np.random.random((2, NnewDistortions))` with the number of cameras if you do not have exactly two.
- Lens model: `lensmodel` is set in `solve()` in `mrcal_helpers.py`. A splined stereographic option is there as a commented-out line for lenses that `LENSMODEL_OPENCV8` fits poorly.
- Synthetic cameras: in the manifest, point `cameras` at your own `.cameramodel` files and set `width_px` and `height_px` in `render` above your real resolution.
- Synthetic poses: `translation_m` is in meters in the calibration reference frame (X right, Y down, Z forward), which `calibrate.py` ties to the first camera by name. Yaw, pitch and roll are in degrees, applied in `YXZ` order on a front-facing plate.
- Another plate or object: supply a `.blend` file that contains objects named exactly `robot_camera` and `object_frame`, which `render_pose.py` looks up by name, and set `scene` in the manifest.

## Worth reusing

- `src/synthetic/`: render-then-warp pipeline for any object with known poses. Needs Blender, mrcal, OpenCV, SciPy, pydantic and `utilities/paths.py`.
- `solve()` and `assemble_mrcal_observations()` in `mrcal_helpers.py`: staged mrcal calibration from Python. Needs mrcal, numpy and numpysane, plus the camera count fix.
- `set_camera_pose()` and `CV_TO_BLENDER` in `render_pose.py`: place a Blender camera from an OpenCV-style object-to-camera matrix. Needs only Blender's Python.
- `fit_blender_focal()` in `bake_poses.py`: picks one pinhole focal length that covers a set of distorted cameras, with a 5% margin. Takes the `Manifest` object; needs mrcal and numpy.
- `python/bindings.cc` with `libs/ethz_apriltag2/`: Python access to kalibr-style aprilgrid detection. Needs pybind11, Eigen and OpenCV.
- `gallery()` and `TextBox` in `src/utilities/cv.py`: small keyboard image viewer with text overlay. Needs OpenCV and a display.

## Watch out

- `solve()` in `mrcal_helpers.py` creates distortion seeds for exactly 2 cameras. With one camera, or three or more, the array does not match the intrinsics and the solve should fail.
- `src/utilities/__init__.py` appears empty, yet `calibrate.py` and `detection.py` import `gallery` and `silence_stderr` from `utilities`. If it really is empty, change those imports to `utilities.cv`.
- Models and the detection cache go to `/tmp` in the container, which `compose.yaml` does not mount. Copy the `.cameramodel` files out before removing the container.
- `StrongCheckerboard.detect()` passes only `rows` to mrgingham as `gridn`, then reshapes to `rows` x `cols`, so the recommended target type only works with equal rows and columns.
- In the `-d` viewer, `k` flags an image, but `calibrate.py` ignores the flagged set. Bad images stay in the solve until you delete them. Keys: `j` previous, `l` next, `q` done.
- `gamma_correct()` ignores its `gamma` value and applies CLAHE plus blur instead. The cache key does not cover this step, so delete the `/tmp` cache after editing it.
- The synthetic scripts save images and `baked_poses.npy`, but no corner points, boxes or class labels. They vary only the camera pose, not lighting or background. Training a detector needs extra code.
- `get_intrinsics_core()` puts the image center at width/2, height/2, while comments in `mrcal_helpers.py` give the nominal center as (size - 1)/2. Check for a half-pixel shift before using the images to measure pose accuracy.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
