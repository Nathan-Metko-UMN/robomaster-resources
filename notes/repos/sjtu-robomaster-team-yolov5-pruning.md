# yolov5_pruning: YOLOv5 channel pruning for CPU inference, SJTU RoboMaster Team, 2021

<!-- source: https://github.com/SJTU-RoboMaster-Team/yolov5_pruning -->
<!-- section: vision/deployment -->
<!-- about: YOLOv5 fork from Shanghai Jiao Tong University that prunes feature channels over repeated train and prune rounds for faster CPU inference, with pruned YOLOv5s weights but no reported speedup. -->

A fork of Ultralytics YOLOv5 from the Shanghai Jiao Tong University team that removes low-value feature map channels, with the goal of real-time detection on a CPU without a GPU. It covers training and pruning of the network only, not a full auto-aim system. It includes one pruned YOLOv5s weight file.

[Repository](https://github.com/SJTU-RoboMaster-Team/yolov5_pruning) · Python · Jiaoloong (Shanghai Jiao Tong University) · 2021 · license: GPL-3.0 · last change 2021-03-06

## What you need

- Python 3.8 or later
- PyTorch 1.7 or later (`torch>=1.7`)
- Other packages listed in `requirements.txt`
- A labeled dataset in YOLOv5 format; no RoboMaster dataset is in the file list

## Build and run

1. Install the dependencies: `pip install -r requirements.txt`
2. Train with the scale factors and their regularization active. The README gives no command for this; `train.py`, `data/hyp.sparse.yaml` and `models/yolov5s_rm.yaml` look like the relevant files by name.
3. Prune part of the channels after training. Read `pruning.py` and `pruning.sh` first, because the README does not list their arguments.
4. Repeat train and prune rounds, and check the accuracy metrics after each round.
5. When pruning is finished, turn off the regularization on the scale factors and train a few more epochs.
6. Run a model on images, video or a webcam with the upstream script, for example `python detect.py --source 0 --weights weights/yolov5s_pruning_best.pt` (command adapted from the upstream example, not given by the team).

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SJTU-RoboMaster-Team/yolov5_pruning/blob/master/README.md) | Team's explanation of the pruning method in Chinese, followed by the original English YOLOv5 README |
| [`pruning.py`](https://github.com/SJTU-RoboMaster-Team/yolov5_pruning/blob/master/pruning.py) | Pruning code, including the handling of shortcut and other parallel connections |
| [`pruning.sh`](https://github.com/SJTU-RoboMaster-Team/yolov5_pruning/blob/master/pruning.sh) | Shell script for pruning; not described in the README |
| [`train.py`](https://github.com/SJTU-RoboMaster-Team/yolov5_pruning/blob/master/train.py) | Training script |
| [`data/hyp.sparse.yaml`](https://github.com/SJTU-RoboMaster-Team/yolov5_pruning/blob/master/data/hyp.sparse.yaml) | Hyperparameter file, by its name for sparse training before pruning |
| [`models/yolov5s_rm.yaml`](https://github.com/SJTU-RoboMaster-Team/yolov5_pruning/blob/master/models/yolov5s_rm.yaml) | YOLOv5s model configuration, by its name the RoboMaster variant |
| [`models/yolov5m_rm.yaml`](https://github.com/SJTU-RoboMaster-Team/yolov5_pruning/blob/master/models/yolov5m_rm.yaml) | YOLOv5m model configuration, by its name the RoboMaster variant |
| [`models/common.py`](https://github.com/SJTU-RoboMaster-Team/yolov5_pruning/blob/master/models/common.py) | Network building blocks from YOLOv5 |
| [`weights/yolov5s_pruning_best.pt`](https://github.com/SJTU-RoboMaster-Team/yolov5_pruning/blob/master/weights/yolov5s_pruning_best.pt) | Pruned YOLOv5s weights |
| [`models/export.py`](https://github.com/SJTU-RoboMaster-Team/yolov5_pruning/blob/master/models/export.py) | Model export script from YOLOv5 |
| [`detect.py`](https://github.com/SJTU-RoboMaster-Team/yolov5_pruning/blob/master/detect.py) | Inference on images, video, webcam or streams |
| [`test.py`](https://github.com/SJTU-RoboMaster-Team/yolov5_pruning/blob/master/test.py) | Accuracy and speed evaluation |

## Good to know

- Starting point given by the team: YOLOv5s at 640x384 runs at over 150 fps on a Jetson Xavier AGX with TensorRT, but below 10 fps on a CPU alone. The CPU model is not named.
- No result is reported after pruning: no frame rate, accuracy loss or parameter count. Measure these yourself before relying on it.
- It reduces the number of channels, not the number of layers, because removing layers changes the network structure and makes the pruning code much harder to write.
- A separate scaling layer sits after the activation. The author avoids using BatchNorm weights as the factor, since the BatchNorm bias and some activation functions can leave a nonzero output even when the weight is near zero.
- Only the smaller half of the factors in each layer, by absolute value, is regularized. This widens the gap between channels to keep and channels to remove.
- Shortcut additions need equal channel counts on both inputs, so pruning each layer independently breaks the network. A changed architecture may need changes in `pruning.py`.
- Pruning too far can cause overfitting and similar problems, according to the README.
- The README does not say which classes or dataset the included weights were trained on, and gives no steps for CPU deployment.
- License is GPL-3.0. The last change was on 2021-03-06, and the README's newest listed YOLOv5 release is v4.0 from January 2021, so later YOLOv5 versions are not covered.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
