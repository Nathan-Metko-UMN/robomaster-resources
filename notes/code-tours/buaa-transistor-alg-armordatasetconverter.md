# Code tour: ArmorDatasetConverter: armor photos to YOLO-Pose data (BUAA Transistor, season 2027)

<!-- source: https://github.com/BUAA-Transistor-alg/ArmorDatasetConverter -->
<!-- section: vision/datasets -->
<!-- about: Python tool that finds armor plates in photos, erases them, pastes new target art in the same perspective and writes a labeled YOLO-Pose dataset. -->

Offline Python tool for a PC. It finds armor plates in photos with an ONNX model on the CPU, erases them, pastes new target art in the same perspective and writes a YOLO-Pose dataset. The pipeline looks complete, but the configured target art is placeholder images.

[Repository](https://github.com/BUAA-Transistor-alg/ArmorDatasetConverter) · Transistor (Beihang University) · 2027 · license: CC BY-NC-SA 4.0 (post) · commit `26fe1e9` of 2026-11-08 · [README notes](../repos/buaa-transistor-alg-armordatasetconverter.md)

## How it runs

1. Optional: `assets/dot_matrix/dot_matrix.py` shrinks each image in its own `input/` to 64x64 dots, applies the B/G/R cell masks from `masks/` and saves a 2048x2048 PNG that looks like an LED screen.
2. `main.py` lists the images in `input/`, assigns 20% to validation (`VAL_RATIO`), sets all random seeds from `SEED = 0`, and creates `PlateSynth` and `YoloPoseWriter`. The writer deletes the old dataset.
3. `armor/detector.py`: `ArmorDetector.detect()` letterboxes to 640x480, runs `models/0726.onnx`, keeps blue or red plates scoring at least 0.65 and applies NMS at 0.45. Each `Detection` has four corners, a label 0 to 8 and a color.
4. `armor/synth.py`: `_plan()` picks the large plate (labels 1 and 8) or small plate size, gets the plane-to-image matrix `H` from `solve_homography()` in `armor/homography.py`, and sets up the sample, fill and paste rectangles.
5. `armor/paste_providers.py`: `paste_content()`, called by `_plan()`, picks a random entry from `paste_candidates` and returns its size in meters, image, keypoints, class ID, gain and blur.
6. `armor/synth.py`: `_sample()` takes pixels no brighter than the area's mean, keeps the darkest 70% and stores their mean and variance per channel. All plates are sampled before any is changed.
7. `armor/synth.py`: `_fill()` erases the old plate. It splits the fill area into 3 to 6 random regions, drags outside pixels into each along a random direction, and adds Gaussian noise with the sampled variance.
8. `armor/synth.py`: `_paste()` warps the target art into the photo, multiplies brightness by `gain`, blurs by `blur_sigma` (photo pixels) and adds noise. `_make_object()` projects the keypoints and builds the box around them.
9. `armor/yolo_pose.py`: `add()` writes each JPG and its label file. `finish()` scans the labels for class and keypoint counts and writes `output/dataset.yaml`.
10. `visualize_dataset.py` reads `output/dataset.yaml` and draws boxes, keypoints and skeletons. Any key shows the next image and `q` quits.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/BUAA-Transistor-alg/ArmorDatasetConverter/blob/26fe1e9dfbafd5f916a9b6687c0488e80edc69a9/README.md) | Chinese guide to the pipeline, commands, output format and experiment results |
| [`armor/config.yaml`](https://github.com/BUAA-Transistor-alg/ArmorDatasetConverter/blob/26fe1e9dfbafd5f916a9b6687c0488e80edc69a9/armor/config.yaml) | Main settings: plate sizes in meters, sample and fill areas, noise, and the list of target art in `paste_candidates` |
| [`main.py`](https://github.com/BUAA-Transistor-alg/ArmorDatasetConverter/blob/26fe1e9dfbafd5f916a9b6687c0488e80edc69a9/main.py) | Entry point with input and output folders, validation share and seed as constants |
| [`armor/synth.py`](https://github.com/BUAA-Transistor-alg/ArmorDatasetConverter/blob/26fe1e9dfbafd5f916a9b6687c0488e80edc69a9/armor/synth.py) | `PlateSynth`: the core code that samples, fills, pastes and makes the labels |
| [`armor/homography.py`](https://github.com/BUAA-Transistor-alg/ArmorDatasetConverter/blob/26fe1e9dfbafd5f916a9b6687c0488e80edc69a9/armor/homography.py) | Small geometry helpers: `plane_corners()`, `solve_homography()`, `texture_to_plane()` |
| [`armor/detector.py`](https://github.com/BUAA-Transistor-alg/ArmorDatasetConverter/blob/26fe1e9dfbafd5f916a9b6687c0488e80edc69a9/armor/detector.py) | `ArmorDetector`: ONNX inference, decoding and NMS; the file header documents the model's 21 output channels |
| [`armor/paste_providers.py`](https://github.com/BUAA-Transistor-alg/ArmorDatasetConverter/blob/26fe1e9dfbafd5f916a9b6687c0488e80edc69a9/armor/paste_providers.py) | `paste_content()`: loads the target art and picks one at random for each plate |
| [`armor/yolo_pose.py`](https://github.com/BUAA-Transistor-alg/ArmorDatasetConverter/blob/26fe1e9dfbafd5f916a9b6687c0488e80edc69a9/armor/yolo_pose.py) | `YoloPoseWriter`: image files, label files and `dataset.yaml` |
| [`visualize_dataset.py`](https://github.com/BUAA-Transistor-alg/ArmorDatasetConverter/blob/26fe1e9dfbafd5f916a9b6687c0488e80edc69a9/visualize_dataset.py) | Viewer for checking the generated labels; set `SPLIT` to `train` or `val` |
| [`assets/dot_matrix/dot_matrix.py`](https://github.com/BUAA-Transistor-alg/ArmorDatasetConverter/blob/26fe1e9dfbafd5f916a9b6687c0488e80edc69a9/assets/dot_matrix/dot_matrix.py) | Optional batch tool that makes images look like an LED dot-matrix screen, using mask PNG files |
| [`experiments/rect_homography/`](https://github.com/BUAA-Transistor-alg/ArmorDatasetConverter/tree/26fe1e9dfbafd5f916a9b6687c0488e80edc69a9/experiments/rect_homography) | Two demos that check the homography math and texture pasting against a simulated camera |
| [`experiments/dot_matrix_moire/`](https://github.com/BUAA-Transistor-alg/ArmorDatasetConverter/tree/26fe1e9dfbafd5f916a9b6687c0488e80edc69a9/experiments/dot_matrix_moire) | Command-line demo of how screen dot pitch and interpolation create moire patterns |

## To run it on your robot

- Target art: replace the three placeholder images in `paste_candidates` in `armor/config.yaml`. Set `width` and `height` in meters, `type` (class ID), `keypoints` (0 to 1, from top left), `gain` and `blur_sigma` for each.
- Source photos: put your own in `input/`, top level only (.jpg, .jpeg, .png, .bmp). To use other folders, edit `INPUT_DIR` and `DATASET_DIR` in `main.py`; there are no command-line options.
- Plate sizes: check `plate_types` in `armor/config.yaml`. `size` is the rectangle marked by the four detected corners: 0.225 x 0.050 m for large plates and 0.133 x 0.050 m for small ones. No camera calibration is needed.
- Another detector: change `DEFAULT_MODEL` in `armor/synth.py` and the channel layout in `armor/detector.py` (4 colors, 9 classes, 4 keypoints). Corners must be ordered top left, bottom left, bottom right, top right.
- Other class numbering: update the `labels` lists in `armor/config.yaml`. A label found in neither list raises a `ValueError` and stops the run.
- Target choice by robot or color: rewrite `paste_content()` in `armor/paste_providers.py`. It receives `armor_type` and `color` (0 red, 1 blue) but does not use them.
- Different keypoint count: give every candidate the same number, or `finish()` raises an error. Also edit `SKELETON` in `visualize_dataset.py`, which assumes four corners plus a center point.

## Worth reusing

- `armor/homography.py`: four-point homography and texture mapping for any flat rectangle of known size. Needs only NumPy.
- `armor/detector.py`: standalone armor plate detector for Python. Needs NumPy, OpenCV, `onnxruntime` and `models/0726.onnx`.
- `armor/yolo_pose.py`: general YOLO-Pose dataset writer that takes images and normalized objects. Needs OpenCV and PyYAML.
- `_fill()` in `armor/synth.py`: erases a flat object using nearby background. Needs `_noise()`, `_blend()`, `armor/homography.py` and the fill settings.
- `assets/dot_matrix/dot_matrix.py`: LED screen look for any image. Needs NumPy, OpenCV and the PNG files in its `masks/` folder.
- `visualize_dataset.py`: label viewer for YOLO-Pose sets with five keypoints. Needs NumPy, OpenCV with window support and PyYAML.

## Watch out

- Keypoint order differs in `armor/config.yaml`: type 0 goes top left, top right, bottom right, bottom left; types 1 and 2 go top left, bottom left, bottom right, top right. Make them match unless you want this.
- Each run of `main.py` that finds images deletes `output/images/`, `output/labels/` and `output/dataset.yaml` without asking. Copy a dataset elsewhere before running again.
- Plates the detector misses, including any that are neither red nor blue, stay in the photo without a label. Photos with no detections are still saved with an empty label file. Check the results by eye.
- The README gives `GAIN` 4.0 and `SIGMA` 0.15 for `assets/dot_matrix/dot_matrix.py`, but the code has 1.0 and 0.0, so it adds no brightening or blur. Brightness comes from `gain: 6.0` in `armor/config.yaml`.
- Plates are filled and pasted one after another. If two are close, a later fill can cover an earlier target, but its label stays. Every keypoint is marked visible (2), even when clipped to the image edge.
- Targets are picked at random, so a 0.225 m wide target can land on a small plate and a red target on a blue robot.
- `requirements.txt` installs `opencv-python-headless`, so `visualize_dataset.py` opens no windows. Swap in `opencv-python` to see images. `dataset.yaml` also stores an absolute path, so edit it after moving the dataset.
- The library index lists CC BY-NC-SA 4.0, taken from the forum post, and the file list shows no license file. The README credits `models/0726.onnx` to Shenzhen University's RobotPilots, so check that release's terms separately.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
