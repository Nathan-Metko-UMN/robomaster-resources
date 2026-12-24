# ArmorDatasetConverter: old armor plate photos to YOLO-Pose set, Transistor (Beihang), 2027

<!-- source: https://github.com/BUAA-Transistor-alg/ArmorDatasetConverter -->
<!-- section: vision/datasets -->
<!-- about: Python tool that replaces armor plates in existing photos with new target images and writes a YOLO-Pose dataset, with optional LED screen and moire simulation. -->

Python tool from Transistor (Beihang University) for training auto-aim detectors. It finds armor plates in existing photos, covers them with synthetic background, pastes new target images in the same plane and writes YOLO-Pose labels. The full pipeline, a dataset viewer and two experiments are included.

[Repository](https://github.com/BUAA-Transistor-alg/ArmorDatasetConverter) · Python · Transistor (Beihang University) · 2027 · license: CC BY-NC-SA 4.0 (post) · last change 2026-11-08 · **[Code tour](../code-tours/buaa-transistor-alg-armordatasetconverter.md)**

## What you need

- Python 3 with venv
- Packages in `requirements.txt`, including `opencv-python-headless`
- `opencv-python` instead of the headless build if you want the viewer window
- Experiments: `numpy`, `opencv-python`, `matplotlib`, `pillow`
- Detector `models/0726.onnx` (Infantry-v8n-20260726, from RobotPilots, Shenzhen University)
- Your own photos that contain blue or red armor plates

## Build and run

1. Create the environment: `python3 -m venv .venv`, then `.venv/bin/python -m pip install -r requirements.txt`.
2. Edit `paste_candidates` in `armor/config.yaml`: for each target set image, size in meters, keypoints, class `type`, `gain` and `blur_sigma`.
3. Optional LED screen look: put images in `assets/dot_matrix/input/`, run `.venv/bin/python assets/dot_matrix/dot_matrix.py`, then copy the PNGs from `assets/dot_matrix/output/` to `input/` or use them as paste images.
4. Put the source photos in `input/`.
5. Check the constants at the top of `main.py` (input and output folders, `VAL_RATIO=0.2`, `SEED`). There are no command line arguments.
6. Run `.venv/bin/python main.py`. This first clears the old `output/images/`, `output/labels/` and `output/dataset.yaml`.
7. Check the labels with `.venv/bin/python visualize_dataset.py`. Any key shows the next image, `q` quits. Set `SPLIT` to `"val"` in the script for the validation set.

## Where things are

| Path | What is there |
|---|---|
| [`main.py`](https://github.com/BUAA-Transistor-alg/ArmorDatasetConverter/blob/main/main.py) | Main pipeline: detect, sample, fill, paste, label, split into train and val |
| `armor/config.yaml` | List of target images to paste, with size, keypoints, class, gain and blur |
| `armor/detector.py` | ONNX armor plate detector: preprocessing, decoding, NMS |
| `armor/paste_providers.py` | Picks a random paste candidate for each plate |
| `armor/yolo_pose.py` | Writes images, labels and `dataset.yaml` |
| `models/0726.onnx` | Four-keypoint armor plate detection model |
| `assets/dot_matrix/dot_matrix.py` | Renders images as an RGB LED dot-matrix screen |
| [`visualize_dataset.py`](https://github.com/BUAA-Transistor-alg/ArmorDatasetConverter/blob/main/visualize_dataset.py) | Viewer that draws boxes, keypoints and skeleton |
| `experiments/dot_matrix_moire/` | Moire test script and result images |
| `experiments/rect_homography/` | Homography checks, with derivation in its own README |

## Good to know

- No camera calibration is needed: four detected corners and the known plate size give a homography. This assumes negligible lens distortion. Sizes used: 0.225 x 0.050 m for large plates (labels 1, 8) and 0.133 x 0.050 m for small ones.
- The old plate and light bars are covered with stretched surrounding background in 3 to 6 random patches, plus noise matched to the variance of the darker sampled pixels.
- Label quality depends on corner accuracy. With 1 pixel corner noise, median corner error was 3.25 px at 1.5x side length, 5.95 px at 2x and 15.83 px at 3x (95th percentile 77.35 px at 3x).
- Only plates the model detects as blue or red are processed. Confidence threshold is 0.65 and NMS threshold is 0.45. A plate with fewer than 8 valid sample pixels is skipped.
- The supplied setup has 3 paste candidates (classes 0, 1, 2) with 5 keypoints each: four corners and the center. Two are 0.140 x 0.125 m and one is 0.225 x 0.127 m. Replace them to use your own targets.
- Moire was strongest at a dot pitch of about 2.2 photo pixels (256 dots, 640 px wide photo). It almost vanished with 4x supersampling and area averaging, so undersampling causes it, not the screen itself.
- Keypoint visibility is always written as 2 (visible), so the labels do not mark occluded points.
- The README gives no training results, so it is unknown how well a detector trained on this data works on real targets. It also gives no processing speed.
- No license is stated. The ONNX model comes from another team's release, so check the terms of both before reuse.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
