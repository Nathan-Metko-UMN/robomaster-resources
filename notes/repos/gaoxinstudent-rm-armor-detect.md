# RM-Armor-Detect: YOLOv8-Pose four-point armor plate model, USTB Reborn, season 2024

<!-- source: https://github.com/gaoxinstudent/RM-Armor-Detect -->
<!-- section: vision/deployment -->
<!-- about: USTB Reborn's 2024 YOLOv8-Pose code to train, test and export an armor plate detector that outputs four light-bar corners; no dataset or OpenVINO inference code. -->

Training, inference and export code for a neural network that finds armor plates and their four light-bar corners for auto-aim. Published by team Reborn (University of Science and Technology Beijing) for season 2024. It covers only the detector; no dataset or OpenVINO inference code is included.

[Repository](https://github.com/gaoxinstudent/RM-Armor-Detect) · Python · Reborn (University of Science and Technology Beijing) · 2024 · license: AGPL-3.0 · last change 2024-05-30 · **[Code tour](../code-tours/gaoxinstudent-rm-armor-detect.md)**

## What you need

- Python 3.9
- PyTorch 2.3.0 with CUDA 12.1 (team training setup)
- `ultralytics` Python package, overwritten with the repository's modified copy
- Training PC used by the team: Windows 11, 13th-gen Intel i9, 2 x NVIDIA 3090
- Inference computer used by the team: 12th-gen Intel NUC, Ubuntu 22.04
- OpenVINO 2023.3 on the inference computer
- Your own labeled armor plate images in YOLOv8-Pose format

## Build and run

1. Create a Python 3.9 environment and run `pip install ultralytics`.
2. Find the installed `ultralytics` folder in the environment's `Lib\site-packages` and replace it with the repository's `ultralytics/` folder.
3. Label images: one `.txt` per image in a `labels` directory, with exactly the same base name as the image.
4. Write each label as: class, box center x, center y, width, height, then x,y of the top-left, bottom-left, bottom-right and top-right corners. All coordinates are normalized.
5. Write a dataset configuration file; the README shows an example only as a picture. `split_dataset.py` appears, by its name, to split the dataset.
6. Train with `python train.py`.
7. Test with `python detect.py`.
8. Export to OpenVINO with `python export.py`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/gaoxinstudent/RM-Armor-Detect/blob/main/README.md) | Setup, label format and commands, in Chinese |
| [`train.py`](https://github.com/gaoxinstudent/RM-Armor-Detect/blob/main/train.py) | Training script |
| [`detect.py`](https://github.com/gaoxinstudent/RM-Armor-Detect/blob/main/detect.py) | Inference script |
| [`export.py`](https://github.com/gaoxinstudent/RM-Armor-Detect/blob/main/export.py) | OpenVINO export script |
| [`split_dataset.py`](https://github.com/gaoxinstudent/RM-Armor-Detect/blob/main/split_dataset.py) | Dataset split script, not explained in the README |
| [`ultralytics/`](https://github.com/gaoxinstudent/RM-Armor-Detect/tree/main/ultralytics) | Modified ultralytics package that replaces the pip version |
| [`yolov8n-pose.pt`](https://github.com/gaoxinstudent/RM-Armor-Detect/blob/main/yolov8n-pose.pt) | Weights file named like the stock YOLOv8n pose model |
| [`yolov8n.pt`](https://github.com/gaoxinstudent/RM-Armor-Detect/blob/main/yolov8n.pt) | Weights file named like the stock YOLOv8n detection model |
| [`docs/`](https://github.com/gaoxinstudent/RM-Armor-Detect/tree/main/docs) | Documentation folder of the ultralytics project, not specific to armor plates |
| [`pyproject.toml`](https://github.com/gaoxinstudent/RM-Armor-Detect/blob/main/pyproject.toml) | Python package configuration |

## Good to know

- The model predicts four corner points as well as a box. The label order is top-left, bottom-left, bottom-right, top-right, so keep that order in your data and in any code that uses the corners.
- The README says a label line has 13 values but numbers the corner fields 5 to 14. One class, four box values and eight corner values add up to 13, so the corners should be fields 5 to 12.
- No dataset is listed, and the README does not say which armor plate classes the class numbers stand for.
- The two `.pt` files at the top level have the names of stock YOLOv8n models. The README does not say that either one is trained on armor plates, so check before relying on them.
- The README does not describe what was changed inside `ultralytics/`. Compare it with the matching upstream version before you upgrade or merge.
- The README marks its OpenVINO inference section as not yet prepared. Plan to work out loading the exported model and decoding the corners yourself.
- The README gives no accuracy, frame rate or latency figures. For results it points only to a video file, the screen recording at the top level.
- The repository was created and last changed on 2024-05-30, so do not expect updates for later seasons.
- The license is AGPL-3.0. Read its source-sharing terms before you include this code in your own project.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
