# Code tour: Yolo_RM: YOLO11n-pose armor plate and corner keypoint training pipeline (2026)

<!-- source: https://github.com/alectimison-maker/Yolo_RM -->
<!-- section: vision/datasets -->
<!-- about: Python pipeline that cleans labels, adds brightness copies, trains YOLO11n-pose on 14 armor plate classes with 4 corners, and exports ONNX and OpenVINO models. -->

Python scripts that filter a labeled image set, add brightness copies, train Ultralytics YOLO11n-pose on 14 armor plate classes with 4 corners, and export ONNX and OpenVINO models. Runs on a PC or server with an NVIDIA GPU. The training chain is complete; there is no camera, PnP or robot code.

[Repository](https://github.com/alectimison-maker/Yolo_RM) · 2026 · license: license not stated · commit `5d7c9eb` of 2026-03-15 · [README notes](../repos/alectimison-maker-yolo-rm.md)

## How it runs

1. Start: `run_pipeline.sh` takes `--src-dataset`, `--device` and `--batch`. Per `README.md` it runs prepare, augment, train and export, and skips finished steps. Its source was not available for this tour.
2. Filter: `prepare_dataset.py` pairs `images/*.jpg` with `labels/*.txt`. `filter_label()` keeps only 13-column rows (class, box, 4 corners); images with no such row are dropped.
3. Split: `prepare_dataset.py` shuffles the kept images with seed 42, puts 20% in val and the rest in train, copies them to `--dst`, and logs instance counts per class to `prepare.log`.
4. Augment: `augment()` in `augment_dataset.py` computes `repeats = ceil(target / n)` and spreads brightness scales evenly over 0.4 to 1.6. With 5,637 train images and target 50,000 that is 9 versions each.
5. Write copies: `adjust_v()` in `augment_dataset.py` scales the HSV V channel; `augment()` saves each result as JPEG at quality 95 and copies the labels unchanged. Val images get scale 1.0 only.
6. Configure: `configs/rm_dataset.yaml` tells Ultralytics where the images are, the 14 class names, `kpt_shape: [4, 2]`, and `flip_idx: [1, 0, 3, 2]` for swapping corners on a horizontal flip.
7. Train: `train.py` loads a local `yolo11n-pose.pt` or lets Ultralytics download it, then calls `model.train(**TRAIN_CFG)`: 640 px input, AdamW, `lr0` 0.001, up to 300 epochs, early stop after 50 without gain.
8. Export: `train.py` reloads `runs/<name>/weights/best.pt`, exports ONNX (opset 12, simplified) and OpenVINO at 640 px, then lists the output files. The script writes its own log messages to `run.log`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/alectimison-maker/Yolo_RM/blob/5d7c9ebeed99085a07ba59962f16dc0188f8139a/README.md) | Chinese guide: setup, commands, label format, class table, hyperparameters, export formats |
| [`configs/rm_dataset.yaml`](https://github.com/alectimison-maker/Yolo_RM/blob/5d7c9ebeed99085a07ba59962f16dc0188f8139a/configs/rm_dataset.yaml) | Dataset path, 14 class names, keypoint shape, flip mapping |
| [`prepare_dataset.py`](https://github.com/alectimison-maker/Yolo_RM/blob/5d7c9ebeed99085a07ba59962f16dc0188f8139a/prepare_dataset.py) | Step 1: `filter_label()` keeps 13-column labels, then a seeded 80/20 split |
| [`augment_dataset.py`](https://github.com/alectimison-maker/Yolo_RM/blob/5d7c9ebeed99085a07ba59962f16dc0188f8139a/augment_dataset.py) | Step 2: `adjust_v()` and `augment()` make brightness copies of the train set |
| [`train.py`](https://github.com/alectimison-maker/Yolo_RM/blob/5d7c9ebeed99085a07ba59962f16dc0188f8139a/train.py) | Step 3: `TRAIN_CFG` hyperparameters, training, ONNX and OpenVINO export |
| [`run_pipeline.sh`](https://github.com/alectimison-maker/Yolo_RM/blob/5d7c9ebeed99085a07ba59962f16dc0188f8139a/run_pipeline.sh) | One-command wrapper for all steps (source not reviewed for this tour) |
| [`runs/rm_pose_v1/weights/best_openvino_model/best.xml`](https://github.com/alectimison-maker/Yolo_RM/blob/5d7c9ebeed99085a07ba59962f16dc0188f8139a/runs/rm_pose_v1/weights/best_openvino_model/best.xml) | Network structure of an exported OpenVINO model; it needs the matching `best.bin` weights |

## To run it on your robot

- Environment: `README.md` uses a conda environment with Python 3.10 and `pip install ultralytics opencv-python-headless`. No package versions are pinned there.
- `configs/rm_dataset.yaml`: `path` is a placeholder (`/home/.../rm_yolo/data/dataset_aug`). Set it to the absolute path of your augmented dataset.
- Raw data: supply a folder with `images/` (.jpg only) and `labels/` with the same file stems. Pass it as `--src` to `prepare_dataset.py` or `--src-dataset` to `run_pipeline.sh`.
- Labels: each row needs 13 columns with normalized YOLO values, corners in the order top left, top right, bottom right, bottom left.
- Classes: if yours differ, change `nc` and `names` in `configs/rm_dataset.yaml` and the `names` dict in `prepare_dataset.py`. IDs 0 to 6 are blue 1 to 5, outpost, sentry; 7 to 13 are the same for red.
- GPU: pass `--device` and `--batch` to `train.py`. The authors suggest batch 64 on one GPU and 128 on two. `workers` is fixed at 8 in `TRAIN_CFG`.
- Camera: the 0.4 to 1.6 brightness range in `augment_dataset.py` was chosen for a Hikvision camera with exposure around 5000. Adjust it to the images your camera produces.
- Robot side: write your own inference, output decoding and PnP code with your camera calibration and armor plate sizes. None of that is in the repository.

## Worth reusing

- `filter_label()` and the split in `prepare_dataset.py`: cleans mixed 5-column and 13-column label sets. Python standard library only.
- `adjust_v()` in `augment_dataset.py`: simulates exposure changes without touching labels. Needs OpenCV and NumPy.
- `TRAIN_CFG` in `train.py`: a commented starting set of hyperparameters for a 4-corner armor plate model. Needs `ultralytics`.
- `configs/rm_dataset.yaml`: working example of `kpt_shape` and `flip_idx` for four corners without a visibility value.
- Export block at the end of `train.py`: turns `best.pt` into ONNX and OpenVINO files. Needs `ultralytics` and its export packages.

## Watch out

- `README.md` lists 13,403 train and 3,350 val images, which is 80/20 of all 16,753. But `prepare_dataset.py` splits only images with corners. The 5,637 train images cited in `augment_dataset.py` imply about 1,409 for val.
- In an image with mixed labels, 5-column rows are deleted but the image stays. Those armor plates are then unlabeled, so training treats them as background.
- If `--target` is not above the train image count, `repeats` is 1 and the only scale is 0.4. Every train image is then saved dark, with no normal version.
- Defaults disagree: `augment_dataset.py` uses `--target` 100000 but `README.md` uses 50000. `train.py` writes to `rm_pose_v1` but `README.md` points to `rm_pose_v2`.
- `exist_ok = True` in `train.py` means a second run with the same `--name` writes into the old folder. Use a new name to keep earlier weights.
- Comments in `train.py` and `README.md` describe cosine learning rate decay, but `TRAIN_CFG` never sets `cos_lr`. Check the schedule in the run's `args.yaml`.
- `README.md` warns that class `B3` (blue 3) has very few samples. Check the per-class counts in `prepare.log` before trusting that class.
- No license is stated, and the file list shows neither the dataset nor `yolo11n-pose.pt`. Ask the authors before reusing the code or data.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
