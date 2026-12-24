# Yolo_RM: YOLO11n-pose armor plate and corner keypoint trainer (team not stated, 2026)

<!-- source: https://github.com/alectimison-maker/Yolo_RM -->
<!-- section: vision/datasets -->
<!-- about: YOLO11n-pose training pipeline for armor plates and their four corners, with a 16,753-image raw dataset, listed trained weights and ONNX/OpenVINO export. -->

Python pipeline that trains a YOLO11n-pose model to find armor plates in 14 classes and locate their four corners for PnP pose solving in auto-aim. It covers data preparation, augmentation, training and export. The README also lists trained weights and a 16,753-image raw dataset.

[Repository](https://github.com/alectimison-maker/Yolo_RM) · Python · 2026 · license: license not stated · last change 2026-03-15 · **[Code tour](../code-tours/alectimison-maker-yolo-rm.md)**

## What you need

- Python 3.10 in a conda environment
- `ultralytics` and `opencv-python-headless` from pip (versions not given)
- Pretrained `yolo11n-pose.pt` from Ultralytics, placed in the project root
- NVIDIA GPU for training: batch 64 on one card or 128 on two; the author used 2x Tesla V100 16 GB
- Dataset from GitHub Releases: `dataset_raw.zip` (about 1.2 GB) or `dataset.zip` (about 683 MB)
- Deployment: ONNX Runtime or OpenCV DNN for the ONNX file, or an Intel CPU for the OpenVINO model

## Build and run

1. Create the environment: `conda create -n rm_yolo python=3.10 -y`, `conda activate rm_yolo`, `pip install ultralytics opencv-python-headless`.
2. Fetch the pretrained weights: `python -c "from ultralytics import YOLO; YOLO('yolo11n-pose.pt')"`. On an offline machine, copy the file in by hand.
3. Download `dataset_raw.zip` from Releases, then `unzip dataset_raw.zip -d data/dataset_raw`. The README tree puts images and labels in `data/dataset_raw/XJTLU_2023_Detection_ALL`; use that as the raw dataset path.
4. In `configs/rm_dataset.yaml`, set `path` to the absolute path of `data/dataset_aug`.
5. Run everything on one GPU: `bash run_pipeline.sh --src-dataset /path/to/raw_dataset --device 0 --batch 64`. For two GPUs use `--device 0,1 --batch 128`. Finished stages are skipped.
6. Or prepare data by stage: `python prepare_dataset.py --src /path/to/raw_dataset --dst ./data/dataset`, then `python augment_dataset.py --src ./data/dataset --dst ./data/dataset_aug --target 50000`.
7. Then train by stage: `python train.py --device 0 --batch 64`. ONNX and OpenVINO exports follow automatically.
8. To test the supplied weights without training, load `runs/rm_pose_v2/weights/best.pt` with `YOLO(...)` in Python and call the model on an image.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/alectimison-maker/Yolo_RM/blob/main/README.md) | Setup, label format, class table, hyperparameters and per-class results (Chinese) |
| [`run_pipeline.sh`](https://github.com/alectimison-maker/Yolo_RM/blob/main/run_pipeline.sh) | Runs preparation, augmentation, training and export in order |
| `configs/rm_dataset.yaml` | Dataset path, class names, keypoint shape and left-right flip mapping |
| [`prepare_dataset.py`](https://github.com/alectimison-maker/Yolo_RM/blob/main/prepare_dataset.py) | Keeps images with corner labels and makes a random 80/20 split (seed 42) |
| [`augment_dataset.py`](https://github.com/alectimison-maker/Yolo_RM/blob/main/augment_dataset.py) | Writes brightness-scaled copies of the training images |
| [`train.py`](https://github.com/alectimison-maker/Yolo_RM/blob/main/train.py) | Trains the model, then exports ONNX and OpenVINO |
| `runs/rm_pose_v2/weights/` | Listed location of the best weights: `best.pt`, `best.onnx` and an OpenVINO folder |
| `runs/rm_pose_v2/args.yaml` | Full record of the training parameters |
| `runs/rm_pose_v2/results.csv` | Metrics for every epoch |

## Good to know

- Reported validation results: box mAP50 0.970, box mAP50-95 0.739, pose mAP50 0.925, pose mAP50-95 0.901. Weakest pose mAP50 is blue sentry at 0.850. No inference speed or on-robot test is given.
- Best epoch was 161; early stopping ended the run at 211 of 300. It took about 17.5 hours on two V100 cards. The model has about 2.7 M parameters and 6.6 GFLOPs at 640 px input.
- Classes are robots 1 to 5, outpost and sentry, each in blue and red. There is no base class. Blue 3 has very few samples, so its scores rest on little data.
- Labels have 13 columns: class, box, then four corners in the order top left, top right, bottom right, bottom left. There is no visibility value. The "13-point" wording on GitHub appears to mean these columns, not 13 keypoints.
- Raw labels mix 5-column box-only files with 13-column files. The preparation script drops the box-only images, so far fewer than 16,753 images are used for pose training.
- Image counts in the README do not agree: it lists 13,403 training images, but the augmentation note starts from 5,637 and makes 9 brightness versions of each, about 50,700. Count the files after preparation.
- The split is random by image. If the raw set contains neighboring video frames, validation scores could be optimistic. Test on footage from your own camera before relying on them.
- The repository covers detection only. PnP solving, tracking, trajectory compensation and a full C++ deployment program are not in the file list.
- No license is stated, so ask the author about reuse terms. The raw data folder is named `XJTLU_2023_Detection_ALL`, which suggests a 2023 XJTLU source, but the README does not explain its origin.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
