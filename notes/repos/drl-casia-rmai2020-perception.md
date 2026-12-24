# RMAI2020-Perception: fixed-camera robot detection, Team Neurons (CASIA), 2020

<!-- source: https://github.com/DRL-CASIA/RMAI2020-Perception -->
<!-- section: autonomy/ai-challenge -->
<!-- about: PyTorch demo that finds robots from two fixed sentry cameras and outputs color, ID, field position and 8-way heading, with weights and test videos; 0.0746 s per pass on a GTX 1050 Ti. -->

PyTorch demo by Team Neurons (Institute of Automation, Chinese Academy of Sciences) for the 2020 AI Challenge. From two fixed sentry cameras it finds robots and armor plates, then outputs each robot's color, ID, field position and heading. Inference code, weights and test videos are included; no training scripts are listed.

[Repository](https://github.com/DRL-CASIA/RMAI2020-Perception) · Neurons (Institute of Automation, Chinese Academy of Sciences) · 2020 · license: MIT · last change 2020-08-27

## What you need

- Python 3.6
- PyTorch 1.6.0
- torchvision 0.2.0
- opencv-python 4.3.0.34
- CUDA 8.0 or later for GPU use
- NVIDIA GPU; the team tested on a GeForce GTX 1050 Ti
- Two fixed industrial cameras for the sentry views (live use; the demo folder has test videos)

## Build and run

1. Install the listed Python packages by hand; there is no `requirements.txt`.
2. Clone this repository: `git clone https://github.com/DRL-CASIA/RMAI2020-Perception.git`. The README's own clone command uses the name `DRL-CASIA/Perception`.
3. Enter the demo folder: `cd RMAI2020-Perception/demo`
4. Start the demo: `python main.py`. The README gives no arguments or input settings, so check `main.py` for the video and weight paths.

## Where things are

| Path | What is there |
|---|---|
| [`demo/main.py`](https://github.com/DRL-CASIA/RMAI2020-Perception/blob/master/demo/main.py) | Entry point of the demo |
| [`demo/yolo_detect_v2.py`](https://github.com/DRL-CASIA/RMAI2020-Perception/blob/master/demo/yolo_detect_v2.py) | YOLO detection of robots and armor plates |
| [`demo/models_nolambda_focallossw.py`](https://github.com/DRL-CASIA/RMAI2020-Perception/blob/master/demo/models_nolambda_focallossw.py) | Builds the YOLOv3 network from a config file and loads weights |
| [`demo/cfg/`](https://github.com/DRL-CASIA/RMAI2020-Perception/tree/master/demo/cfg) | Pruned YOLOv3 configs and weights, class names, and left and right MLP position weights |
| [`demo/armor_classify/`](https://github.com/DRL-CASIA/RMAI2020-Perception/tree/master/demo/armor_classify) | Color and ID classifier that uses the armor plate crop, with weights |
| [`demo/car_classify/`](https://github.com/DRL-CASIA/RMAI2020-Perception/tree/master/demo/car_classify) | Color and ID classifier that uses the whole robot crop, with weights |
| [`demo/angle_classify/`](https://github.com/DRL-CASIA/RMAI2020-Perception/tree/master/demo/angle_classify) | Heading classifier, with left and right camera weights |
| [`demo/armor_detect_withlightbox.py`](https://github.com/DRL-CASIA/RMAI2020-Perception/blob/master/demo/armor_detect_withlightbox.py) | Light bar detection inside an armor plate box |
| [`demo/armor_detect.py`](https://github.com/DRL-CASIA/RMAI2020-Perception/blob/master/demo/armor_detect.py) | Light bar detection inside a robot box |
| [`demo/position_predict.py`](https://github.com/DRL-CASIA/RMAI2020-Perception/blob/master/demo/position_predict.py) | MLP position prediction and fusion with the solved position |
| [`demo/video_footage/`](https://github.com/DRL-CASIA/RMAI2020-Perception/tree/master/demo/video_footage) | Test videos with one or more robots |
| [`images/`](https://github.com/DRL-CASIA/RMAI2020-Perception/tree/master/images) | 68 files, apparently the README figures |

## Good to know

- Classification uses the armor plate crop if YOLO finds a plate, otherwise the whole robot crop. Classes are red 1, red 2, blue 1, blue 2, gray 1 and gray 2.
- Position is computed two ways: SolvePnP on the four corners of the light bar pair, and a three-layer MLP that maps the robot box to field coordinates. The MLP result is used unless it is an outlier; then SolvePnP is used.
- SolvePnP can miss or misdetect because the light bars are small in the image. The MLP fits well overall but gives some outliers.
- The MLP assumes a flat field and a fixed camera height and pitch. A new camera setup needs new intrinsics, extrinsics (the team used field markers and SolvePnP) and a retrained MLP.
- Heading is one of 8 classes, not a continuous angle. It is shown in radians in the field frame, counterclockwise positive. Left and right cameras have separate networks.
- Reported times on a GTX 1050 Ti: 0.0746 s in total, detection 0.04 s, ID from armor crop 0.0007 s, ID from robot crop 0.036 s, SolvePnP 0.003 s, MLP 0.001 s, heading 0.002 s.
- The README describes Kalman fusion of the two sentry cameras with lidar and camera data from two robots, but no file in the list is named for it. Accuracy results appear only as images.
- The training and test dataset is a separate Baidu Netdisk download linked in the README, extraction code `fd4x`. It is not in the repository.
- MIT license. The last change was in August 2020, so the pinned library versions are old.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
