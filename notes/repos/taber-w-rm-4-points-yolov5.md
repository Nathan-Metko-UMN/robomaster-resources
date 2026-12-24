# RM_4-points_yolov5: four-point armor plate detector based on yolov5-face (2023)

<!-- source: https://github.com/TAber-W/RM_4-points_yolov5 -->
<!-- section: vision/armor-detection -->
<!-- about: Python armor plate detector based on yolov5-face that outputs a box and four corner points, with training, ONNX export and TensorRT inference. -->

A Python neural network that finds armor plates in an image and returns a box plus four corner points, for use in auto-aim. It is TAber-W's modification of yolov5-face; the team is not stated. Training, export and TensorRT inference are included, but the detection script has known bugs.

[Repository](https://github.com/TAber-W/RM_4-points_yolov5) · Python · 2023 · license: AGPL-3.0 · last change 2023-03-26

## What you need

- Author's test system: Windows 10
- GPU: NVIDIA Tesla P100, 16 GB
- CUDA 11.7 with cuDNN
- PyTorch 1.11
- ONNX 1.12.0 and ONNXRuntime 1.13.1
- TensorRT 8.5.1.7 GA for the fast inference path
- Python packages in `requirements.txt`
- A labeled armor plate dataset with four corner points, if you train your own weights

## Build and run

1. Install PyTorch, CUDA and cuDNN, then run `pip install -r requirements.txt`.
2. Get trained weights from the repository's GitHub Releases page.
3. To train, convert labels from the Shanghai Jiao Tong University (SJTU) labeling tool format with `transform_labels.py`, and check the dataset settings in `data/widerface.yaml`.
4. Train with the YOLOv5 backbone: `python train.py --weights yolov5s.pt --cfg models/yolov5s.yaml --data data/widerface.yaml --batch-size 16 --epochs 500`
5. For the MobileNet backbone, use the same command with `--cfg models/mobilenet_small.yaml`.
6. Test on a still image: `python detect.py --weights best.pt --source test.jpg --save-img`. Results are saved under `runs/detect/`.
7. Export to ONNX: `python export.py --weights best.pt --img_size 640 --batch_size 1`
8. For TensorRT, set `img_path` and `trt_path` in `weights/trt_infer.py`, then run `python trt_infer.py` from `weights/`. It needs a TensorRT model file; the README gives no command for making one.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/TAber-W/RM_4-points_yolov5/blob/master/README.md) | Setup, training, export and known bugs, in Chinese |
| [`transform_labels.py`](https://github.com/TAber-W/RM_4-points_yolov5/blob/master/transform_labels.py) | Converts SJTU four-point labels to this model's format |
| [`train.py`](https://github.com/TAber-W/RM_4-points_yolov5/blob/master/train.py) | Training script |
| [`models/`](https://github.com/TAber-W/RM_4-points_yolov5/tree/master/models) | Network definitions, including `yolov5s.yaml` and `mobilenet_small.yaml` |
| [`data/`](https://github.com/TAber-W/RM_4-points_yolov5/tree/master/data) | Dataset configuration, including `widerface.yaml` |
| [`detect.py`](https://github.com/TAber-W/RM_4-points_yolov5/blob/master/detect.py) | Test inference; use still images only |
| [`export.py`](https://github.com/TAber-W/RM_4-points_yolov5/blob/master/export.py) | ONNX export |
| [`weights/`](https://github.com/TAber-W/RM_4-points_yolov5/tree/master/weights) | Holds `trt_infer.py`, the TensorRT inference script with pre- and post-processing |
| [`requirements.txt`](https://github.com/TAber-W/RM_4-points_yolov5/blob/master/requirements.txt) | Python package list |

## Good to know

- Known bugs: `detect.py` crashes on video input and only works at image size 640. The author suggests running inference through TensorRT and drawing the results yourself.
- Speed: the full Python TensorRT pipeline averages about 40 FPS on the author's test platform (Tesla P100). Suggested speedups are fixed 640x640 input without preprocessing, a smaller training input size, or a C++ port.
- Accuracy: the only figure is mAP 0.5 of 0.63 for an older `RM-NET.pt` after 101 epochs at batch size 16. That line is struck out in the README, and no figure is given for the weights in Releases.
- Each label has 13 values: class index, box as xywh, then four corner points as x and y. Class numbering follows the SJTU labeling tool. A sample dataset is linked at https://github.com/TAber-W/RobomasterDataset.
- SJTU labels can have corners outside the image. These trigger warnings and are clamped to the image limit; the author says this does not affect recognition.
- The weights were trained on a four-point dataset from team GKD, which the README places at Southwest University. Test them on your own camera images before relying on them.
- The README describes no camera driver, pose estimation, tracking, trajectory calculation or link to an embedded controller. Expect to add these for a working auto-aim.
- Planned but not marked as finished in the README: a points-only output, changes to the boundary limits, network changes and a MobileViT backbone. The last repository change was in March 2023.
- License is AGPL-3.0, and the README asks users to comply with it. Read its source-sharing terms before combining this code with a private codebase.

## Known problems and fixes

- **export.py fails with 'list assignment index out of range' when converting a trained .pt model to .onnx** The owner's first check is that the input size in the export command matches the training size. The reporter used 640x640 for both and still got the error. The owner offered to test the .pt file; no fix is shown in the thread. ([issue 2](https://github.com/TAber-W/RM_4-points_yolov5/issues/2))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
