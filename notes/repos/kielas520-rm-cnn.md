# RM-CNN: armor plate number classifier training pipeline (team not stated, 2026)

<!-- source: https://github.com/Kielas520/RM-CNN -->
<!-- section: vision/deployment -->
<!-- about: PyTorch pipeline that trains an armor plate number classifier on binarized 20x28 crops from your own ROS 2 bags and exports ONNX for C++. -->

PyTorch training framework for a CNN that classifies the number or robot type on RoboMaster armor plates. It covers data extraction from ROS 2 bags, class balancing, training, evaluation and ONNX export for C++. Published by GitHub user Kielas520. The README mentions no supplied dataset or trained weights.

[Repository](https://github.com/Kielas520/RM-CNN) · Python · 2026 · license: MIT · last change 2026-04-16

## What you need

- Python 3.10 (below 3.11)
- PyTorch with CUDA 12.4 support, as the README states it
- `uv` or `pip` for dependencies
- ROS 2 (distribution not stated) to record bags
- A camera node and an existing armor detector node that publishes `/detector/img_armor_processed`
- CIFAR-100, Python version, for negative samples
- TensorBoard for training curves
- Optional `deploy` dependencies for ONNX export

## Build and run

1. Clone the repository, then run `uv pip install -e .` and, for ONNX export, `uv pip install -e ".[deploy]"`.
2. Download the Python version of CIFAR-100, unpack it in the project root, and run `python src/process_cifra100.py` to make binarized 20x28 negatives.
3. Start the camera and armor detector nodes. Move the plate to the maximum range you want and check that the four detected corners are still accurate.
4. Record each class at close, middle and far range while changing pitch and yaw: `ros2 bag record /detector/img_armor_processed -o armor_bag1.1` (then 1.2, 1.3).
5. Extract the images from all bags sharing a base name: `python src/extract_bag_bin.py ./armor_bag1 ./data/raw/1/`. Repeat per class and set the class mapping in `config.yaml`.
6. Run `python src/test_data_viz.py` to resize and balance `data/raw` into `data/processed` and preview the augmentation.
7. Train with `python src/train.py` (see the path note under know). The best weights are saved in `deploy` as `_best.pth`. View curves with `tensorboard --logdir=runs`.
8. Export with `python src/export.py` (same path note). It writes the original `.onnx`, a simplified `_sim.onnx` and an INT8 `_quant.onnx`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Kielas520/RM-CNN/blob/main/README.md) | Setup, data recording, training and export instructions, in Chinese |
| [`config.yaml`](https://github.com/Kielas520/RM-CNN/blob/main/config.yaml) | Learning rate, batch size, input size, augmentation settings and class mapping |
| [`train.py`](https://github.com/Kielas520/RM-CNN/blob/main/train.py) | Training script, listed at the top level |
| [`export.py`](https://github.com/Kielas520/RM-CNN/blob/main/export.py) | ONNX export script, listed at the top level |
| [`src/`](https://github.com/Kielas520/RM-CNN/tree/main/src) | Source folder; the README places the data scripts here |
| `src/process_cifra100.py` | Converts CIFAR-100 to binarized 20x28 negatives (path from README) |
| `src/extract_bag_bin.py` | Extracts binarized armor images from ROS 2 bags (path from README) |
| `src/test_data_viz.py` | Runs preprocessing and previews augmentation (path from README) |
| [`pyproject.toml`](https://github.com/Kielas520/RM-CNN/blob/main/pyproject.toml) | Python package and dependency definition |

## Good to know

- The README gives no accuracy, inference time, model size or dataset size, so performance has to be measured on your own data.
- The README runs `src/train.py` and `src/export.py`, but the file list shows `train.py` and `export.py` at the top level. If the README commands fail, try the top-level files.
- The README clones `RM_CNN_TRAINING`, while this repository is named `RM-CNN`. Check which address works before following the clone command.
- This is only a classifier. It does not find armor plates: you need a detector that already locates the four corners and publishes the binarized plate crop.
- The example has four classes: folder `1` hero (number 1), `2` infantry (number 3), `3` sentry, and `4negative` for anything that is not an armor plate. Other robots need more data and a changed mapping in `config.yaml`.
- Training images come from your own detector's binarized output, so the crop and threshold used on the robot should match those used for recording.
- For C++ deployment the README recommends the simplified `_sim.onnx`. The INT8 `_quant.onnx` is offered for the smallest file size. The README includes no C++ inference example.
- MIT license. The repository was created 2026-04-03 and last changed 2026-04-16.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
