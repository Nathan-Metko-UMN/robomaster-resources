# windmill_detection: YOLOv11n training pipeline for RoboMaster power rune detection

<!-- source: https://github.com/Greysea905/windmill_detection -->
<!-- section: vision/energy-rune -->
<!-- about: Python pipeline to label data, train YOLOv11n and export ONNX for detecting the power rune R mark and lit targets; no trained weights or images included. -->

Python scripts that build a dataset, train a YOLOv11n detector for the RoboMaster power rune, and export it to ONNX. It finds the center R mark and the lit targets. By GitHub user Greysea905, team not stated. Tracking and C++ inference are in a separate project, vision_training.

[Repository](https://github.com/Greysea905/windmill_detection) · Python · license: not stated · last change 2026-09-23

## What you need

- Python 3.10 in a conda environment
- PyTorch and torchvision (README installs the CPU build)
- ultralytics (YOLOv11n); full list in requirements.txt
- LabelImg for annotation
- NVIDIA GPU for full training (author rented an RTX PRO 6000 on AutoDL); CPU works for a quick check
- Your own power rune videos (originals are not in the repository)
- OpenCV with the DNN module on the C++ side to load the ONNX file

## Build and run

1. Create the environment: `conda create -n windmill python=3.10 -y`, then `conda activate windmill`.
2. Install packages: `pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu`, then `pip install -r requirements.txt`. For GPU training, install a CUDA build of PyTorch instead.
3. Put your videos in `resources/` and set video paths, frame step, model parameters and class names in `config/paths.yaml`.
4. Extract frames: `python scripts/extract_frames.py`.
5. Label in YOLO format with classes `R` and `target`: `bash scripts/label.sh task_3`. To save work, label a small set, train a weak model, pre-label the rest with `scripts/auto_label.py`, then correct by hand.
6. Split into training and validation sets by time order: `python scripts/split_dataset.py`.
7. Train: `python scripts/train.py --epochs 50 --imgsz 960` for a CPU check, or `python scripts/train.py --device 0 --epochs 100 --imgsz 1280` for the full GPU run.
8. Copy the exported `best.onnx` to `export/`, then to `vision_training/model/` or your own program that loads it with `cv::dnn::readNetFromONNX`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Greysea905/windmill_detection/blob/main/README.md) | Design reasons, work log, setup and usage steps (Chinese) |
| `config/paths.yaml` | Video paths, frame extraction step, model parameters, class names |
| `config/windmill.yaml` | Ultralytics data configuration: training and validation paths, classes |
| `config/predefined_classes.txt` | Class names for LabelImg |
| `scripts/extract_frames.py` | Extracts frames from the videos |
| `scripts/auto_label.py` | Pre-labels frames with a weak model |
| `scripts/split_dataset.py` | Splits data into training and validation sets by time |
| `scripts/train.py` | Trains the model and exports ONNX |
| `scripts/label.sh` | Starts LabelImg with workarounds for Ubuntu 22.04 display problems |
| `dataset/labels/` | YOLO label files for training and validation; the matching images are not committed |
| [`requirements.txt`](https://github.com/Greysea905/windmill_detection/blob/main/requirements.txt) | Python dependency list |

## Good to know

- Videos, images, training output and `best.onnx` are all excluded from git. You get scripts and label files, not a ready model, so you must supply footage and train.
- Reported final result: mAP50 0.99 and mAP50-95 0.934 after 100 epochs at image size 1280. Validation is the last 20% of 866 frames from the same two videos, so results on other venues or cameras are unknown.
- Data: one small-rune video (796 frames, at most 1 lit target) and one large-rune video (1800 frames, at most 2), both 1440x1080 at 30 fps, with every 3rd frame used.
- The author first tried HSV thresholds with morphology, but tuning did not carry over to other lighting and distances. YOLOv11n (2.6M parameters) was chosen over v12 and later so that OpenCV DNN can parse the ONNX file reliably.
- Training uses full frames, not crops, because the rune moves in the image. Image size 1280 keeps detail on small objects: targets are about 80 px and the R mark about 20 px.
- About 90 frames were labeled by hand to train a weak model, which pre-labeled about 800 more for manual correction. About 16% of the data is empty frames to reduce false detections.
- LabelImg crashed with newer PyQt5, and the author patched 7 places in its source with `int()`. It also needed the X11 backend and a scale factor on Wayland with a 4K display.
- Packages in `~/.local` can leak into the conda environment. The README fix is `conda env config vars set PYTHONNOUSERSITE=1 -n windmill`.
- No license is stated. The README gives no link to vision_training and no inference speed. The file names and task numbers suggest a training exercise, not a competition robot.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
