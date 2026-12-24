# YOLOarmor-2022final: YOLOv5 6.0 armor plate detector with four-corner output, 2022

<!-- source: https://github.com/Spphire/YOLOarmor-2022final -->
<!-- section: vision/armor-detection -->
<!-- about: YOLOv5 6.0 modified to detect armor plates by four corners, with separate color and tag classes and ONNX export for TensorRT and OpenVINO. -->

A modified YOLOv5 6.0 that detects RoboMaster armor plates for auto-aim and outputs the plate's four corners, a color and a tag. It covers training, detection and ONNX export, as revised for the 2022 national finals. The team is not named, and the README links no dataset or trained weights.

[Repository](https://github.com/Spphire/YOLOarmor-2022final) · Python · 2022 · license: GPL-3.0 · last change 2023-02-12

## What you need

- Python 3.6.0 or newer
- PyTorch 1.7 or newer
- Python packages in `requirements.txt`
- Your own labeled armor plate dataset with four corner points per plate
- COCO `unlabeled2017` images as negative samples
- Deployment: Jetson AGX or NX with TensorRT, or OpenVINO
- Jetson NX: power mode 8, which needs flashed version 4.6.2 or later

## Build and run

1. Clone this repository, not the upstream one shown in the lower README, then run `pip install -r requirements.txt`.
2. Write a dataset YAML with `train`, `val`, `nc: 36`, `np: 4`, `colors: 4`, `tags: 9` and the 36 class `names`. The network output size is also set in this file, but the README sample does not show that key.
3. Train: `python3 train.py --weights '' --cfg models/yolov5s.yaml --data <armor.yaml> --hyp data/RM.armor.yaml --epochs 500 --batch-size 16 --img-size 640 --noval --adam --workers 16 --negative-path <COCO folder>`
4. Lower `--batch-size` if GPU memory runs out and set `--workers` to suit your CPU. `--negative-path` accepts several folders separated by spaces.
5. Test: `python3 detect.py --weights runs/train/exp/weights/best.pt --source <images or video> --img-size 640 --view-img`
6. Export: `python3 models/export.py --weights runs/train/exp/weights/best.pt --img-size 384 640`. The file list shows `export.py` at the top level, so check the path first.
7. Use the `*_trt.onnx` output (384 x 640 in this example) for TensorRT and `*_cv.onnx` (640 x 640) for OpenVINO. The authors advise simplifying both with an ONNX simplifier first.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Spphire/YOLOarmor-2022final/blob/master/README.md) | Chinese change notes and commands first, then the stock English YOLOv5 README |
| [`train.py`](https://github.com/Spphire/YOLOarmor-2022final/blob/master/train.py) | Training script, including the `--negative-path` option |
| [`detect.py`](https://github.com/Spphire/YOLOarmor-2022final/blob/master/detect.py) | Runs a trained model on images or video |
| [`export.py`](https://github.com/Spphire/YOLOarmor-2022final/blob/master/export.py) | Writes separate ONNX files for TensorRT and OpenVINO |
| [`models/`](https://github.com/Spphire/YOLOarmor-2022final/tree/master/models) | Network definitions; the `Detect` class in `yolo.py` sets the output size |
| [`data/`](https://github.com/Spphire/YOLOarmor-2022final/tree/master/data) | Configuration files; the training command uses `data/RM.armor.yaml` for hyperparameters |
| [`utils/`](https://github.com/Spphire/YOLOarmor-2022final/tree/master/utils) | Helper code; the README cites `random_perspective` in `augmentations.py` |
| [`cut.py`](https://github.com/Spphire/YOLOarmor-2022final/blob/master/cut.py) | Old class-trimming step, no longer needed |
| [`val.py`](https://github.com/Spphire/YOLOarmor-2022final/blob/master/val.py) | Validation script; not adapted to the four-corner model |
| [`2022-08-03-yolo-application-simpletutorial.md`](https://github.com/Spphire/YOLOarmor-2022final/blob/master/2022-08-03-yolo-application-simpletutorial.md) | Appears from its name to be a short YOLO application tutorial; contents not reviewed |

## Good to know

- Color and tag are predicted as two separate classifications. The sample dataset has 4 color groups (B, R, N, P) and 9 tags (G, 1 to 5, O, Bs, Bb), giving 36 names. The README does not explain the letters.
- Validation does not work with four-corner models, so training must use `--noval`. The README gives no accuracy figures for the armor model; the mAP tables are stock YOLOv5 results on COCO.
- The authors report a steady 100 fps on Jetson AGX and NX with the yolov5s size. They also report 15% less TensorRT time on AGX than a same-size YOLOv5 5.0 model, with better corner accuracy.
- The regional version used yolov5n. The finals version went back to yolov5s for faster convergence and steadier corners across consecutive frames.
- To cut false detections, COCO images serve as negatives and replace the gray fill in augmented images. `edge_clip` removes the background around plates with a set probability from 0.0 to 1.0. Augmentation also adds red dots and large-projectile occlusion.
- If clipping tightly to the four corners works poorly, the authors advise keeping the whole number or pattern visible. Since 2022-08-03 the clip region can be any quadrilateral.
- The corners feed both the box IoU loss and the keypoint loss. The authors say this may hinder convergence on large, sparse targets such as ore or the ore exchange frame with 180 degree rotation, but may improve accuracy once converged.
- Do not deploy in int8: the authors found its accuracy abnormal. They also advise against starting from the official pretrained weights.
- License is GPL-3.0. The repository dates from 2023-02-12 with no later changes. The README describes no tracking, ballistics or robot control code, and no TensorRT or OpenVINO inference program.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
