# rm_armor: armor plate detection by light-bar matching and by YOLO26-OBB (team not stated)

<!-- source: https://github.com/diyanqi/rm_armor -->
<!-- section: vision/armor-detection -->
<!-- about: Python armor plate detection with PnP pose, using either light-bar matching or a YOLO26-OBB detector you train yourself; no data or weights included. -->

Python experiments that find RoboMaster armor plates in images and video and estimate their pose with PnP. It holds two independent pipelines: classical color segmentation with light-bar pairing, and a YOLO26-OBB rotated-box detector. Data and trained weights are not included. No team or target robot is named.

[Repository](https://github.com/diyanqi/rm_armor) · Python · license: not stated · last change 2026-09-13

## What you need

- Python 3 with pip
- Packages in `traditional_cv/requirements.txt` for the classical pipeline
- Packages in `deep_learning/requirements.txt` for the YOLO26-OBB pipeline
- For training: NVIDIA GPU (CUDA) or Apple GPU (MPS), chosen by `--device auto`; Google Colab is the documented alternative
- Your own images, labeled datasets and test video

## Build and run

1. Classical: `pip install -r traditional_cv/requirements.txt`, then run the synthetic-data check, which needs no dataset: `python3 traditional_cv/apps/selfcheck.py`
2. Detect in one image: `python3 traditional_cv/apps/main.py images/frame_000117.jpg --out out`. Supply the image yourself; a folder such as `images` also works, with `--limit 200`.
3. Detect in video: put `autoaim_all.mp4` in the repository root, then `python3 traditional_cv/apps/main.py autoaim_all.mp4 --out out/annotated.mp4 --stride 5`
4. Deep learning: `pip install -r deep_learning/requirements.txt`. Fill `dataset1/` and `dataset2/`, each with `images/` and `labels/`. Create `dataset2/` yourself; it is not in the repository's file list.
5. Build the training set (merge, label conversion, split, augmentation): `python3 deep_learning/apps/build_dataset.py`
6. Train: `python3 deep_learning/apps/train.py`. If the local machine is too slow, use `deep_learning/colab_train.ipynb` with the steps in `deep_learning/COLAB.md`.
7. Run inference: `python3 deep_learning/apps/infer.py --source dataset2/images --limit 50`
8. Open the viewer: `python3 deep_learning/apps/viewer.py`. For live frame-by-frame video annotation add `--source autoaim_all.mp4 --play`.

## Where things are

| Path | What is there |
|---|---|
| `traditional_cv/README.md` | Full usage of the classical pipeline |
| `traditional_cv/rm_armor/` | Core classical library: camera model, light-bar pairing, PnP |
| `traditional_cv/apps/` | Entry scripts: detection, viewer, evaluation, preview, self-check |
| `deep_learning/README.md` | Details of the YOLO26-OBB pipeline |
| `deep_learning/armor_det/` | Core deep learning library: configuration, offline augmentation, PnP pose |
| `deep_learning/apps/` | Entry scripts: dataset build, training, inference, viewer |
| `deep_learning/COLAB.md` | Steps for training on a Google Colab NVIDIA GPU |
| `deep_learning/colab_train.ipynb` | Colab training notebook |
| [`dataset1/`](https://github.com/diyanqi/rm_armor/tree/main/dataset1) | Empty placeholder for a raw dataset |
| [`images/`](https://github.com/diyanqi/rm_armor/tree/main/images) | Empty placeholder for extracted video frames used by the classical pipeline |

## Good to know

- Datasets, test video, generated output and model weights (`*.pt`) are excluded from the repository, and the README gives no download link. The deep learning pipeline cannot run until you supply labeled data and train a model.
- The author trained on 1790 images merged from two datasets, with 24 classes defined as color times robot type. The README does not list the classes.
- The dataset build keeps near-duplicate images from being spread across splits, then adds noise, occlusion and brightness changes offline to reach about 4 times the original size.
- The two pipelines share no code, so either can be used alone. Both estimate pose with PnP; the deep learning viewer shows distance and orientation.
- The README reports no accuracy, frame rate or pose error, so the two methods cannot be compared from it.
- The README describes only image and video file input. It mentions no live camera driver, target tracking, trajectory compensation or gimbal communication, so do not expect a complete auto-aim system.
- PnP depends on camera intrinsics and armor plate dimensions. The main README does not say where to set them; look in the camera model in `traditional_cv/rm_armor/` and the configuration in `deep_learning/armor_det/`.
- No license is stated. Ask the author before reusing the code.
- The repository was created 2026-09-11 and last changed 2026-09-13. This note is based on the main README and top-level file list; the code and sub-READMEs were not read.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
